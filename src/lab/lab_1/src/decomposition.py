from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from statsmodels.tsa.seasonal import STL, DecomposeResult, seasonal_decompose

from white_noise import compute_series_acf, summarize_white_noise_check


def _validate_positive_series(series: pd.Series, context: str) -> pd.Series:
    clean = series.astype(float)
    if clean.empty:
        raise ValueError(f"Series cannot be empty for {context}.")
    if bool((clean <= 0).any()):
        raise ValueError(f"Series must be strictly positive for {context}.")
    return clean


def decompose_stl(
    series: pd.Series,
    period: int,
    robust: bool = True,
    log_transform: bool = False,
) -> DecomposeResult:
    if period < 2:
        raise ValueError(f"Seasonal period must be >= 2, got {period}.")
    target = (
        _validate_positive_series(series, "log STL decomposition")
        if log_transform
        else series.astype(float)
    )
    if log_transform:
        target = pd.Series(np.log(target.to_numpy()), index=target.index, name=target.name)
    return STL(target, period=period, robust=robust).fit()


def decompose_classical(
    series: pd.Series,
    period: int,
    model: str = "multiplicative",
) -> DecomposeResult:
    if period < 2:
        raise ValueError(f"Seasonal period must be >= 2, got {period}.")
    if model not in {"additive", "multiplicative"}:
        raise ValueError(f"Unsupported classical decomposition model: {model}")
    target = (
        _validate_positive_series(series, "multiplicative decomposition")
        if model == "multiplicative"
        else series.astype(float)
    )
    return seasonal_decompose(target, model=model, period=period, extrapolate_trend=0)


def compute_component_strengths(
    observed: pd.Series,
    trend: pd.Series,
    seasonal: pd.Series,
    resid: pd.Series,
    model: str,
) -> dict[str, Any]:
    if model not in {"additive", "multiplicative"}:
        raise ValueError(f"Unsupported decomposition model: {model}")
    frame = pd.DataFrame(
        {
            "observed": observed.astype(float),
            "trend": trend.astype(float),
            "seasonal": seasonal.astype(float),
            "resid": resid.astype(float),
        }
    ).dropna()
    if frame.empty:
        raise ValueError("No valid non-NaN rows available to compute strengths.")

    if model == "multiplicative":
        for col in ("trend", "seasonal", "resid"):
            if bool((frame[col] <= 0).any()):
                raise ValueError(f"Non-positive values found in {col} for multiplicative strength.")
        t_vals = np.log(frame["trend"].to_numpy())
        s_vals = np.log(frame["seasonal"].to_numpy())
        r_vals = np.log(frame["resid"].to_numpy())
    else:
        t_vals = frame["trend"].to_numpy()
        s_vals = frame["seasonal"].to_numpy()
        r_vals = frame["resid"].to_numpy()

    var_r = float(np.var(r_vals, ddof=1))
    var_tr = float(np.var(t_vals + r_vals, ddof=1))
    var_sr = float(np.var(s_vals + r_vals, ddof=1))

    trend_strength = float(max(0.0, 1.0 - var_r / var_tr)) if var_tr > 0.0 else 0.0
    seasonal_strength = float(max(0.0, 1.0 - var_r / var_sr)) if var_sr > 0.0 else 0.0

    return {
        "n_valid": int(len(frame)),
        "trend_strength": round(trend_strength, 6),
        "seasonal_strength": round(seasonal_strength, 6),
    }


def _summarize_trend_dynamics(trend: pd.Series) -> dict[str, Any]:
    valid = trend.dropna().astype(float)
    if len(valid) < 2:
        raise ValueError("Trend series needs at least 2 valid observations.")
    start_val = float(valid.iloc[0])
    end_val = float(valid.iloc[-1])
    diffs = valid.diff().dropna()
    inc_steps = int((diffs > 0).sum())
    total_steps = int(len(diffs))
    ratio = float(end_val / start_val) if start_val != 0.0 else None
    return {
        "start_date": f"{valid.index.min():%Y-%m}",
        "end_date": f"{valid.index.max():%Y-%m}",
        "start_value": round(start_val, 4),
        "end_value": round(end_val, 4),
        "net_change": round(end_val - start_val, 4),
        "ratio": round(ratio, 4) if ratio is not None else None,
        "increasing_steps": inc_steps,
        "total_steps": total_steps,
        "increasing_share": round(inc_steps / total_steps, 4),
    }


def _summarize_seasonal_profile(seasonal: pd.Series, model: str) -> dict[str, Any]:
    valid = seasonal.dropna().astype(float)
    monthly_means = valid.groupby(valid.index.month).mean()
    peak_month = int(monthly_means.idxmax())
    trough_month = int(monthly_means.idxmin())
    peak_value = float(monthly_means.loc[peak_month])
    trough_value = float(monthly_means.loc[trough_month])

    profile: dict[str, Any] = {
        "peak_month": peak_month,
        "peak_mean": round(peak_value, 4),
        "trough_month": trough_month,
        "trough_mean": round(trough_value, 4),
        "monthly_means": {str(int(m)): round(float(v), 4) for m, v in monthly_means.items()},
    }
    if model == "multiplicative":
        profile["peak_pct_above_baseline"] = round((peak_value - 1.0) * 100.0, 2)
        profile["trough_pct_below_baseline"] = round((1.0 - trough_value) * 100.0, 2)
        profile["peak_to_trough_ratio"] = round(peak_value / trough_value, 4)
    else:
        profile["peak_to_trough_spread"] = round(peak_value - trough_value, 4)
        yearly_amp = valid.groupby(valid.index.year).agg(lambda x: float(x.max() - x.min()))
        first_year = int(yearly_amp.index.min())
        last_year = int(yearly_amp.index.max())
        first_amp = float(yearly_amp.loc[first_year])
        last_amp = float(yearly_amp.loc[last_year])
        profile["first_year"] = first_year
        profile["last_year"] = last_year
        profile["first_year_amplitude"] = round(first_amp, 4)
        profile["last_year_amplitude"] = round(last_amp, 4)
        profile["amplitude_growth_ratio"] = round(last_amp / first_amp, 4) if first_amp > 0.0 else None
    return profile


def evaluate_residual_white_noise(
    resid: pd.Series,
    acf_config: dict[str, Any],
    ljung_box_lags: list[int],
    log_transform: bool = False,
) -> tuple[pd.DataFrame, float, dict[str, Any]]:
    n_dropped_nan = int(resid.isna().sum())
    clean_resid = resid.dropna().astype(float)
    if log_transform:
        clean_resid = _validate_positive_series(clean_resid, "log residual check")
        clean_resid = pd.Series(
            np.log(clean_resid.to_numpy()),
            index=clean_resid.index,
            name=clean_resid.name,
        )

    table, bound = compute_series_acf(clean_resid, acf_config)
    summary = summarize_white_noise_check(
        clean_resid,
        table,
        bound,
        acf_config["alpha"],
        ljung_box_lags,
    )
    summary["n_dropped_nan"] = n_dropped_nan
    summary["acf_at_lags"] = {
        str(lag): float(table.loc[lag, "ACF"])
        for lag in (1, 12, 24, 36, 40)
        if lag <= int(table["lag"].max())
    }
    return table, bound, summary


def build_components_dataframe(
    stl_raw_result: DecomposeResult,
    classical_result: DecomposeResult,
    stl_log_result: DecomposeResult | None = None,
) -> pd.DataFrame:
    data: dict[str, Any] = {
        "observed": stl_raw_result.observed.astype(float),
        "stl_trend": stl_raw_result.trend.astype(float),
        "stl_seasonal": stl_raw_result.seasonal.astype(float),
        "stl_resid": stl_raw_result.resid.astype(float),
    }
    if stl_log_result is not None:
        data["stl_log_observed"] = stl_log_result.observed.astype(float)
        data["stl_log_trend"] = stl_log_result.trend.astype(float)
        data["stl_log_seasonal"] = stl_log_result.seasonal.astype(float)
        data["stl_log_resid"] = stl_log_result.resid.astype(float)
    data["classical_trend"] = classical_result.trend.astype(float)
    data["classical_seasonal"] = classical_result.seasonal.astype(float)
    data["classical_resid"] = classical_result.resid.astype(float)
    frame = pd.DataFrame(data, index=stl_raw_result.observed.index)
    frame.index.name = stl_raw_result.observed.index.name or "Month"
    return frame


def _summarize_single_method(
    result: DecomposeResult,
    model: str,
    acf_config: dict[str, Any],
    ljung_box_lags: list[int],
) -> tuple[dict[str, Any], pd.DataFrame, float]:
    strengths = compute_component_strengths(
        result.observed,
        result.trend,
        result.seasonal,
        result.resid,
        model=model,
    )
    trend_dynamics = _summarize_trend_dynamics(result.trend)
    seasonal_profile = _summarize_seasonal_profile(result.seasonal, model=model)
    resid_table, resid_bound, resid_summary = evaluate_residual_white_noise(
        result.resid,
        acf_config=acf_config,
        ljung_box_lags=ljung_box_lags,
        log_transform=False,
    )
    payload: dict[str, Any] = {
        "model_type": model,
        "strengths": strengths,
        "trend_dynamics": trend_dynamics,
        "seasonal_profile": seasonal_profile,
        "residual_diagnostics": resid_summary,
    }
    if model == "multiplicative":
        _, _, log_resid_summary = evaluate_residual_white_noise(
            result.resid,
            acf_config=acf_config,
            ljung_box_lags=ljung_box_lags,
            log_transform=True,
        )
        payload["residual_log_diagnostics"] = log_resid_summary
    return payload, resid_table, resid_bound


def summarize_decomposition(
    series: pd.Series,
    stl_raw_result: DecomposeResult,
    classical_result: DecomposeResult,
    config: dict[str, Any],
    stl_log_result: DecomposeResult | None = None,
) -> tuple[dict[str, Any], dict[str, tuple[pd.DataFrame, float]]]:
    decomp_cfg = config["decomposition"]
    acf_cfg = config["acf_pacf"]
    ljung_box_lags = config["white_noise"]["ljung_box_lags"]

    methods: dict[str, Any] = {}
    residual_tables: dict[str, tuple[pd.DataFrame, float]] = {}

    stl_raw_payload, stl_raw_table, stl_raw_bound = _summarize_single_method(
        stl_raw_result,
        model="additive",
        acf_config=acf_cfg,
        ljung_box_lags=ljung_box_lags,
    )
    methods["stl_raw"] = stl_raw_payload
    residual_tables["stl_raw"] = (stl_raw_table, stl_raw_bound)

    if stl_log_result is not None:
        stl_log_payload, stl_log_table, stl_log_bound = _summarize_single_method(
            stl_log_result,
            model="additive",
            acf_config=acf_cfg,
            ljung_box_lags=ljung_box_lags,
        )
        methods["stl_log"] = stl_log_payload
        residual_tables["stl_log"] = (stl_log_table, stl_log_bound)

    classical_model = decomp_cfg["classical_model"]
    classical_payload, classical_table, classical_bound = _summarize_single_method(
        classical_result,
        model=classical_model,
        acf_config=acf_cfg,
        ljung_box_lags=ljung_box_lags,
    )
    classical_key = f"classical_{classical_model}"
    methods[classical_key] = classical_payload
    residual_tables[classical_key] = (classical_table, classical_bound)

    yearly_observed = series.astype(float).groupby(series.index.year).agg(["min", "max", "mean"])
    yearly_observed["amplitude"] = yearly_observed["max"] - yearly_observed["min"]
    first_year = int(yearly_observed.index.min())
    last_year = int(yearly_observed.index.max())

    summary = {
        "exercise": "LAB1-EX3",
        "dataset": config["dataset"]["kaggle_slug"],
        "n_observations": int(len(series)),
        "period": f"{series.index.min():%Y-%m} -> {series.index.max():%Y-%m}",
        "config": {
            "seasonal_period": int(decomp_cfg["seasonal_period"]),
            "stl_robust": bool(decomp_cfg["stl_robust"]),
            "stl_include_log": bool(decomp_cfg.get("stl_include_log", False)),
            "classical_model": classical_model,
            "max_lags": int(acf_cfg["max_lags"]),
            "alpha": float(acf_cfg["alpha"]),
            "ljung_box_lags": [int(lag) for lag in ljung_box_lags],
        },
        "observed_yearly_growth": {
            "first_year": first_year,
            "last_year": last_year,
            "first_year_mean": round(float(yearly_observed.loc[first_year, "mean"]), 2),
            "last_year_mean": round(float(yearly_observed.loc[last_year, "mean"]), 2),
            "mean_growth_ratio": round(
                float(yearly_observed.loc[last_year, "mean"] / yearly_observed.loc[first_year, "mean"]),
                2,
            ),
            "first_year_amplitude": round(float(yearly_observed.loc[first_year, "amplitude"]), 2),
            "last_year_amplitude": round(float(yearly_observed.loc[last_year, "amplitude"]), 2),
            "amplitude_growth_ratio": round(
                float(yearly_observed.loc[last_year, "amplitude"] / yearly_observed.loc[first_year, "amplitude"]),
                2,
            ),
        },
        "methods": methods,
    }
    return summary, residual_tables
