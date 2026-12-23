"""Seasonal structure helpers: representative lag selection and local peak verification."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd


def extract_highlight_lags(
    table: pd.DataFrame, highlight_lags: list[int]
) -> pd.DataFrame:
    """Filter the full ACF/PACF table to representative structural lags."""
    return table[table["lag"].isin(highlight_lags)].reset_index(drop=True)


def verify_seasonal_local_peaks(
    acf_values: np.ndarray, seasonal_period: int = 12, max_lags: int = 40
) -> list[dict[str, Any]]:
    """Verify whether seasonal multiples (`12, 24, 36, ...`) form true local peaks in ACF."""
    peaks: list[dict[str, Any]] = []
    for k in range(seasonal_period, max_lags, seasonal_period):
        is_local_peak = bool(
            acf_values[k] > acf_values[k - 1] and acf_values[k] > acf_values[k + 1]
        )
        peaks.append(
            {
                "lag": int(k),
                "acf": round(float(acf_values[k]), 4),
                "prev_lag_acf": round(float(acf_values[k - 1]), 4),
                "next_lag_acf": round(float(acf_values[k + 1]), 4),
                "is_local_peak": is_local_peak,
            }
        )
    return peaks
