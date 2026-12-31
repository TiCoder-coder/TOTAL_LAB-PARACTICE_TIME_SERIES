"""Rolling window mean/variance/std statistics."""

from __future__ import annotations

import pandas as pd

from .validation import _validate_positive_int, _validate_series


def compute_rolling_statistics(
    series: pd.Series,
    window: int,
    min_periods: int | None = None,
    ddof: int = 1,
) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    window = _validate_positive_int(window, "window")
    effective_min = min_periods if min_periods is not None else window
    _validate_positive_int(effective_min, "min_periods")
    if effective_min > window:
        raise ValueError("min_periods must not exceed window")
    if ddof < 0 or ddof >= window:
        raise ValueError(f"ddof must satisfy 0 <= ddof < window, got {ddof}")

    rolling = clean.rolling(window=window, min_periods=effective_min)
    return pd.DataFrame(
        {
            "observed": clean,
            "rolling_mean": rolling.mean(),
            "rolling_variance": rolling.var(ddof=ddof),
            "rolling_std": rolling.std(ddof=ddof),
        }
    )
