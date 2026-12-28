from collections.abc import Sequence
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.diagnostic import acorr_ljungbox


def residual_diagnostics(
    resid: pd.Series | Sequence[float] | np.ndarray,
    skip_first: int = 0,
    ljung_box_lags: Sequence[int] = (10, 20),
    alpha: float = 0.05,
    model_df: int = 0,
) -> dict[str, Any]:
    series = resid.astype(float) if isinstance(resid, pd.Series) else pd.Series(resid, dtype=float)
    if len(series) == 0:
        raise ValueError("resid must not be empty")
    if isinstance(skip_first, bool) or not isinstance(skip_first, int) or skip_first < 0:
        raise ValueError(f"skip_first must be a non-negative integer, got {skip_first!r}")
    if skip_first >= len(series):
        raise ValueError(f"skip_first ({skip_first}) must be smaller than len(resid) ({len(series)})")
    if isinstance(alpha, bool) or not isinstance(alpha, (int, float)) or not 0.0 < float(alpha) < 1.0:
        raise ValueError(f"alpha must be in (0, 1), got {alpha!r}")
    if isinstance(model_df, bool) or not isinstance(model_df, int) or model_df < 0:
        raise ValueError(f"model_df must be a non-negative integer, got {model_df!r}")

    trimmed = series.iloc[skip_first:].astype(float)
    values = trimmed.to_numpy()
    if not np.all(np.isfinite(values)):
        raise ValueError("resid contains NaN or infinite values after skipping initial observations")
    if len(values) < 3:
        raise ValueError(f"resid requires at least 3 observations after skip_first, got {len(values)}")
    if np.std(values, ddof=1) == 0.0:
        raise ValueError("resid is constant after skipping initial observations")

    lags = list(ljung_box_lags)
    if not lags:
        raise ValueError("ljung_box_lags must not be empty")
    for lag in lags:
        if isinstance(lag, bool) or not isinstance(lag, int) or lag < 1:
            raise ValueError(f"Each lag in ljung_box_lags must be a positive integer, got {lag!r}")
        if lag >= len(values):
            raise ValueError(f"Lag {lag} must be smaller than effective residual length {len(values)}")
        if lag <= model_df:
            raise ValueError(f"Lag {lag} must be greater than model_df ({model_df})")

    lb_table = acorr_ljungbox(trimmed, lags=lags, model_df=model_df)
    ljung_box: dict[int, dict[str, float]] = {}
    for lag in lags:
        lb_stat = float(lb_table.loc[lag, "lb_stat"])
        lb_pvalue = float(lb_table.loc[lag, "lb_pvalue"])
        if not (np.isfinite(lb_stat) and np.isfinite(lb_pvalue)):
            raise ValueError(f"Ljung-Box returned non-finite statistics at lag {lag}")
        ljung_box[int(lag)] = {
            "lb_stat": lb_stat,
            "lb_pvalue": lb_pvalue,
        }

    t_stat, t_pvalue = stats.ttest_1samp(values, popmean=0.0)
    alpha_val = float(alpha)
    is_white_noise = bool(all(entry["lb_pvalue"] >= alpha_val for entry in ljung_box.values()))
    return {
        "skip_first": skip_first,
        "n_obs": int(len(values)),
        "mean": float(np.mean(values)),
        "std": float(np.std(values, ddof=1)),
        "mean_t_stat": float(t_stat),
        "mean_p_value": float(t_pvalue),
        "alpha": alpha_val,
        "model_df": model_df,
        "ljung_box": ljung_box,
        "is_white_noise": is_white_noise,
    }
