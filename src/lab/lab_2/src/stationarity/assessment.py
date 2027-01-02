from inspect import signature
import warnings

import numpy as np
import pandas as pd
from statsmodels.stats.diagnostic import acorr_breusch_godfrey, acorr_ljungbox
from statsmodels.tools.sm_exceptions import InterpolationWarning
from statsmodels.tsa.stattools import acf, kpss

from .adf import _fit_adf
from .differencing import difference_series

_KPSS_RETURN = {"result_object": False} if "result_object" in signature(kpss).parameters else {}
_BG_RETURN = {"result_object": False} if "result_object" in signature(acorr_breusch_godfrey).parameters else {}


def _kpss_summary(series, alpha):
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always", InterpolationWarning)
        statistic, p_value, lags, critical = kpss(series, regression="c", nlags="auto", **_KPSS_RETURN)
    bounded = any(isinstance(item.message, InterpolationWarning) for item in captured)
    relation = ("<" if p_value < 0.05 else ">") if bounded else "="
    return {
        "kpss_statistic": float(statistic),
        "kpss_p_bound": float(p_value),
        "kpss_relation": relation,
        "kpss_lags": int(lags),
        "kpss_critical_5pct": float(critical["5%"]),
        "kpss_reject": None if (relation == "<" and alpha < p_value)
        or (relation == ">" and alpha > p_value) else bool(p_value < alpha or (relation == "<" and p_value == alpha)),
    }


def _diagnose_adf(series, alpha, regression, autolag, maxlag, horizons):
    result, fit = _fit_adf(series, alpha, regression, autolag, maxlag, True)
    residuals = fit.resid
    available = [h for h in horizons if h < len(residuals)]
    eligible_bg = [h for h in available if h + fit.model.exog.shape[1] + 1 < len(residuals)]
    correlations = acf(residuals, nlags=min(max(horizons), len(residuals) - 1), fft=True)
    rows = []
    for horizon in horizons:
        lb = None
        bg_f_p = None
        if horizon in available:
            lb = float(acorr_ljungbox(residuals, lags=[horizon], model_df=0)["lb_pvalue"].iloc[0])
        if horizon in eligible_bg:
            with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
                bg_f_p = float(acorr_breusch_godfrey(fit, nlags=horizon, **_BG_RETURN)[3])
        lb = lb if lb is not None and np.isfinite(lb) else None
        bg_f_p = bg_f_p if bg_f_p is not None and np.isfinite(bg_f_p) else None
        rows.append({
            "horizon": horizon,
            "residual_acf": float(correlations[horizon]) if horizon in available else None,
            "ljung_box_p": lb,
            "bg_f_p": bg_f_p,
        })
    adequate = all(
        row["bg_f_p"] is not None and row["bg_f_p"] >= alpha
        and row["ljung_box_p"] is not None and row["ljung_box_p"] >= alpha
        for row in rows
    )
    return {
        "adf_statistic": result["statistic"],
        "adf_p_value": result["p_value"],
        "adf_reject": result["is_stationary"],
        "adf_n_obs": result["n_obs"],
        "adf_used_lag": result["used_lag"],
        "residual_checks_pass": adequate,
    }, rows, correlations


def _series_metrics(series, horizons):
    correlations = acf(series, nlags=min(max(horizons), len(series) - 1), fft=True)
    return {
        "n_obs": len(series),
        "std": float(series.std()),
        **{f"acf_{h}": float(correlations[h]) if h < len(correlations) else None for h in (1, *horizons)},
    }


def assess_differencing(series, adf_config, seasonal_period=12):
    alpha = float(adf_config["alpha"])
    max_d = int(adf_config["max_d"])
    regression = adf_config["regression"]
    horizons = (seasonal_period, 2 * seasonal_period)
    baseline = (adf_config["autolag"], adf_config["maxlag"])
    specifications = dict.fromkeys((baseline, ("AIC", baseline[1]), ("BIC", baseline[1]),
                                    *((None, h) for h in horizons)))
    series_by_d = {d: difference_series(series, d) for d in range(max_d + 1)}
    shared_index = series_by_d[max_d].index
    evidence, sensitivity, residual_checks, residual_acf, comparison = [], [], [], [], []
    previous = None
    for d, transformed in series_by_d.items():
        metrics = _series_metrics(transformed.loc[shared_index], horizons)
        risk = bool(previous and metrics["std"] > previous["std"]
                    and metrics["acf_1"] <= -0.5 and metrics["acf_1"] < previous["acf_1"])
        comparison.append({"d": d, **metrics, "possible_overdifferencing": risk})
        previous = metrics
        kp = _kpss_summary(transformed, alpha)
        variants = []
        for autolag, maxlag in specifications:
            primary = (autolag, maxlag) == baseline
            spec = {"d": d, "autolag": autolag, "maxlag": maxlag, "baseline": primary}
            deterministic_terms = 0 if regression == "n" else len(regression)
            if not primary and maxlag is not None and maxlag > len(transformed) // 2 - deterministic_terms - 1:
                sensitivity.append({**spec, "status": "insufficient_sample"})
                continue
            fit, checks, correlations = _diagnose_adf(transformed, alpha, regression, autolag, maxlag, horizons)
            sensitivity.append({**spec, **fit, "status": "evaluated"})
            variants.append(fit)
            residual_checks.extend({**spec, **row} for row in checks)
            if primary:
                primary_fit = fit
                residual_acf.extend({"d": d, "lag": lag, "acf": float(value), "n_obs": fit["adf_n_obs"]}
                                    for lag, value in enumerate(correlations))
        credible = [row["adf_reject"] for row in variants if row["residual_checks_pass"]]
        verdict = "inconclusive"
        if credible and all(credible) and kp["kpss_reject"] is False and not risk:
            verdict = "supports_stationarity"
        elif credible and not any(credible) and kp["kpss_reject"] is True:
            verdict = "supports_nonstationarity"
        evidence.append({"d": d, **_series_metrics(transformed, horizons), **primary_fit, **kp,
                         "adequate_adf_specs": len(credible), "possible_overdifferencing": risk,
                         "verdict": verdict})

    seasonal = []
    scales = {"raw": series}
    if (series > 0).all():
        scales["log"] = np.log(series)
    for scale, source in scales.items():
        for D in (0, 1):
            for d in range(min(1, max_d) + 1):
                transformed = difference_series(source, d, seasonal_period, D)
                if len(transformed) < 20:
                    seasonal.append({"scale": scale, "d": d, "D": D, "period": seasonal_period,
                                     "status": "insufficient_sample"})
                    continue
                fit, checks, _ = _diagnose_adf(transformed, alpha, regression, *baseline, horizons)
                seasonal.append({"scale": scale, "d": d, "D": D, "period": seasonal_period,
                                 "status": "evaluated", **_series_metrics(transformed, horizons),
                                 **fit, **_kpss_summary(transformed, alpha),
                                 **{f"bg_f_p_{row['horizon']}": row["bg_f_p"] for row in checks}})
    candidates = [row["d"] for row in evidence if row["verdict"] != "supports_nonstationarity"
                  and (row["kpss_reject"] is False or row["adf_reject"])]
    selected = next((row["d"] for row in evidence if row["verdict"] != "supports_nonstationarity"), None)
    if selected is not None and evidence[selected]["verdict"] != "supports_stationarity":
        selected = None
    return {
        "adf_only_d": next((row["d"] for row in evidence if row["adf_reject"]), None),
        "recommended_d": selected,
        "decision_status": "supported" if selected is not None else "inconclusive",
        "candidate_d": candidates,
        "adf_by_d": pd.DataFrame(evidence),
        "adf_sensitivity": pd.DataFrame(sensitivity),
        "adf_residual_checks": pd.DataFrame(residual_checks),
        "adf_residual_acf": pd.DataFrame(residual_acf),
        "overdifferencing": pd.DataFrame(comparison),
        "seasonal_sensitivity": pd.DataFrame(seasonal),
        "aligned_differences": pd.DataFrame(
            {d: values.loc[shared_index] for d, values in series_by_d.items() if d > 0 or max_d == 0}
        ),
    }
