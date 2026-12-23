"""Trend/seasonal strength metrics for a decomposition result."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd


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
