"""Classical (additive/multiplicative) seasonal decomposition."""

from __future__ import annotations

import pandas as pd
from statsmodels.tsa.seasonal import DecomposeResult, seasonal_decompose

from ..validation import _validate_positive_series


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
