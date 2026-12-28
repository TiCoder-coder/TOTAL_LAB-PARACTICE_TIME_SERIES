import numpy as np
import pandas as pd


def validate_series_for_arima(series: pd.Series, name: str = "series") -> pd.Series:
    if not isinstance(series, pd.Series):
        raise TypeError(f"{name} must be pd.Series, got {type(series).__name__}")
    if len(series) == 0:
        raise ValueError(f"{name} must not be empty")
    if series.index.has_duplicates:
        raise ValueError(f"{name} index contains duplicate timestamps")
    if not series.index.is_monotonic_increasing:
        raise ValueError(f"{name} index must be sorted in ascending chronological order")
    values = series.astype(float)
    if not np.all(np.isfinite(values.to_numpy())):
        raise ValueError(f"{name} contains NaN or infinite values")
    return values


def validate_order(order: object) -> tuple[int, int, int]:
    if not isinstance(order, (tuple, list)) or len(order) != 3:
        raise ValueError(f"order must be a 3-tuple of non-negative integers, got {order!r}")
    parsed: list[int] = []
    for item in order:
        if isinstance(item, bool) or not isinstance(item, int) or item < 0:
            raise ValueError(f"Each element of order must be a non-negative integer, got {order!r}")
        parsed.append(item)
    return (parsed[0], parsed[1], parsed[2])
