"""ACF/PACF computation with a 95% white-noise confidence bound."""

from __future__ import annotations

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
