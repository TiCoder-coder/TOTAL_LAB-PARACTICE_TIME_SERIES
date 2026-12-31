"""Per-method decomposition summary (strengths, dynamics, residual diagnostics)."""

from __future__ import annotations

from typing import Any

import pandas as pd
from statsmodels.tsa.seasonal import DecomposeResult

from ..residuals import evaluate_residual_white_noise
from ..strengths import compute_component_strengths
from .seasonal import _summarize_seasonal_profile
from .trend import _summarize_trend_dynamics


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
