"""JSON-serializable ACF/PACF diagnostic summary."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from .seasonal import verify_seasonal_local_peaks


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
