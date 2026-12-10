"""Reusable ACF/PACF computation, seasonal peak verification, and quantitative summary helpers."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import acf, pacf


def compute_acf_pacf_table(
    series: pd.Series,
    max_lags: int = 40,
    z_critical: float = 1.96,
    pacf_method: str = "ldb",
    fft: bool = False,
) -> tuple[pd.DataFrame, float]:
    """Compute ACF and PACF up to `max_lags` with 95% white-noise confidence threshold."""
    clean_series = series.astype(float)
    n = len(clean_series)
    if n <= max_lags:
        raise ValueError(f"Series length ({n}) must exceed max_lags ({max_lags}).")

    acf_values = acf(clean_series, nlags=max_lags, fft=fft)
    pacf_values = pacf(clean_series, nlags=max_lags, method=pacf_method)

    if not (np.all(np.isfinite(acf_values)) and np.all(np.isfinite(pacf_values))):
        raise ValueError("ACF/PACF computation produced NaN or infinite values.")
    if float(np.max(np.abs(pacf_values[1:]))) > 1.0 + 1e-9:
        raise ValueError(
            f"PACF exceeded [-1, 1] with method='{pacf_method}'. Use Levinson-Durbin ('ldb')."
        )

    bound = float(z_critical / np.sqrt(n))
    table = pd.DataFrame(
        {
            "lag": np.arange(max_lags + 1, dtype=int),
            "ACF": np.round(acf_values, 4),
            "PACF": np.round(pacf_values, 4),
            "ACF_significant_95pct": np.abs(acf_values) > bound,
            "PACF_significant_95pct": np.abs(pacf_values) > bound,
        }
    )
    return table, bound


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


def summarize_acf_pacf(
    series: pd.Series,
    table: pd.DataFrame,
    bound: float,
    dataset_slug: str,
    seasonal_period: int = 12,
) -> dict[str, Any]:
    """Build structured JSON-serializable summary dictionary for ACF/PACF diagnostics."""
    acf_values = table["ACF"].to_numpy(dtype=float)
    pacf_values = table["PACF"].to_numpy(dtype=float)
    max_lags = int(table["lag"].max())

    top_acf = sorted(
        ((int(k), round(float(v), 4)) for k, v in enumerate(acf_values) if k > 0),
        key=lambda x: abs(x[1]),
        reverse=True,
    )[:5]
    top_pacf = sorted(
        ((int(k), round(float(v), 4)) for k, v in enumerate(pacf_values) if k > 0),
        key=lambda x: abs(x[1]),
        reverse=True,
    )[:5]

    sig_pacf_lags = [
        int(row.lag)
        for row in table.itertuples(index=False)
        if row.lag > 0 and bool(row.PACF_significant_95pct)
    ]

    return {
        "dataset": dataset_slug,
        "n_observations": int(len(series)),
        "period": f"{series.index.min():%Y-%m} -> {series.index.max():%Y-%m}",
        "confidence_bound_95pct": round(float(bound), 4),
        "acf_lag1": round(float(acf_values[1]), 4),
        "pacf_lag1": round(float(pacf_values[1]), 4),
        "acf_lag12": round(float(acf_values[12]), 4),
        "pacf_lag12": round(float(pacf_values[12]), 4),
        "acf_lag24": round(float(acf_values[24]), 4),
        "acf_lag36": round(float(acf_values[36]), 4),
        "n_significant_acf_of_40": int((np.abs(acf_values[1:]) > bound).sum()),
        "n_significant_pacf_of_40": int((np.abs(pacf_values[1:]) > bound).sum()),
        "significant_pacf_lags": sig_pacf_lags,
        "seasonal_local_peaks": verify_seasonal_local_peaks(
            acf_values, seasonal_period=seasonal_period, max_lags=max_lags
        ),
        "top5_abs_acf_lags": [list(item) for item in top_acf],
        "top5_abs_pacf_lags": [list(item) for item in top_pacf],
    }
