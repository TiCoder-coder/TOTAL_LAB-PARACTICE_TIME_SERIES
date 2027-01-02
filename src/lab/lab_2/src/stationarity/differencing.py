import warnings
from collections.abc import Iterable
from typing import Any

import pandas as pd
from statsmodels.tsa.stattools import acf, kpss

from .adf import run_adf


def difference_series(
    series: pd.Series,
    order: int,
    seasonal_period: int | None = None,
    seasonal_order: int = 0,
) -> pd.Series:
    if not isinstance(series, pd.Series):
        raise TypeError(f"Expected pd.Series, got {type(series).__name__}")
    if order < 0:
        raise ValueError(f"order must be non-negative, got {order}")
    if seasonal_order < 0:
        raise ValueError(f"seasonal_order must be non-negative, got {seasonal_order}")
    if seasonal_order and (seasonal_period is None or seasonal_period < 1):
        raise ValueError("seasonal_period must be positive when seasonal_order is non-zero")
    result = series.astype(float).copy()
    for _ in range(order):
        result = result.diff()
    for _ in range(seasonal_order):
        result = result.diff(periods=seasonal_period)
    result = result.dropna()
    if result.empty:
        raise ValueError("Differencing removed all observations")
    return result.rename(series.name)


def select_differencing_order(
    series: pd.Series,
    alpha: float,
    max_d: int,
    regression: str,
    autolag: str | None,
    maxlag: int | None,
) -> tuple[int | None, pd.DataFrame]:
    if max_d < 0:
        raise ValueError(f"max_d must be non-negative, got {max_d}")
    rows: list[dict[str, Any]] = []
    selected: int | None = None
    for order in range(max_d + 1):
        differenced = difference_series(series, order)
        result = run_adf(differenced, alpha, regression, autolag, maxlag)
        rows.append({
            "d": order,
            "n_obs": len(differenced),
            "statistic": result["statistic"],
            "p_value": result["p_value"],
            "is_stationary": result["is_stationary"],
        })
        if selected is None and result["is_stationary"]:
            selected = order
    return selected, pd.DataFrame(rows)


def differencing_checks(
    series: pd.Series,
    orders: Iterable[int],
    regression: str,
) -> pd.DataFrame:
    rows = []
    for order in orders:
        differenced = difference_series(series, order)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            statistic, _, _, critical_values = kpss(
                differenced, regression=regression, nlags="auto"
            )[:4]
        rows.append({
            "d": order,
            "kpss_statistic": float(statistic),
            "kpss_critical_5pct": float(critical_values["5%"]),
            "acf_lag1": float(acf(differenced, nlags=1, fft=False)[1]),
            "std": float(differenced.std()),
        })
    return pd.DataFrame(rows)
