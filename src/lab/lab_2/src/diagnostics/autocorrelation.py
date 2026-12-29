from collections.abc import Iterable
from statistics import NormalDist

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import acf, pacf


def _validate_series(series: pd.Series, nlags: int) -> pd.Series:
    if not isinstance(series, pd.Series):
        raise TypeError(f"Expected pd.Series, got {type(series).__name__}")
    if series.isna().any():
        raise ValueError("Series contains NaN")
    values = series.astype(float)
    if values.nunique() < 2:
        raise ValueError("Series is constant")
    if nlags < 1 or nlags >= len(values) / 2:
        raise ValueError(f"nlags must be in [1, {len(values) / 2}), got {nlags}")
    return values


def acf_pacf_table(series: pd.Series, nlags: int, alpha: float) -> pd.DataFrame:
    values = _validate_series(series, nlags)
    if not 0 < alpha < 1:
        raise ValueError(f"alpha must be in (0, 1), got {alpha}")
    threshold = NormalDist().inv_cdf(1 - alpha / 2) / np.sqrt(len(values))
    table = pd.DataFrame({
        "lag": np.arange(1, nlags + 1),
        "acf": acf(values, nlags=nlags, fft=False)[1:],
        "pacf": pacf(values, nlags=nlags, method="ywm")[1:],
        "threshold": threshold,
    })
    table["acf_outside_ci"] = table["acf"].abs() > threshold
    table["pacf_outside_ci"] = table["pacf"].abs() > threshold
    return table


def find_cutoff_lag(outside_flags: Iterable[bool]) -> int:
    cutoff = 0
    for outside in outside_flags:
        if not outside:
            break
        cutoff += 1
    return cutoff


def seasonal_lag_summary(
    table: pd.DataFrame,
    period: int = 12,
    n_cycles: int = 3,
) -> pd.DataFrame:
    required_cols = {"lag", "acf", "pacf", "acf_outside_ci", "pacf_outside_ci"}
    missing = required_cols - set(table.columns)
    if missing:
        raise ValueError(f"table missing required columns: {sorted(missing)}")
    if period < 1:
        raise ValueError(f"period must be positive, got {period}")
    if n_cycles < 1:
        raise ValueError(f"n_cycles must be positive, got {n_cycles}")
    target_lags = [period * cycle for cycle in range(1, n_cycles + 1)]
    subset = table.loc[table["lag"].isin(target_lags), [
        "lag",
        "acf",
        "pacf",
        "acf_outside_ci",
        "pacf_outside_ci",
    ]].copy()
    return subset.sort_values("lag").reset_index(drop=True)
