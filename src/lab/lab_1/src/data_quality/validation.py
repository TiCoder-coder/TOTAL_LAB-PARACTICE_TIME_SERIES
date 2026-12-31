"""Shared argument validation for data-quality routines."""

from __future__ import annotations

from typing import Literal

import numpy as np
import pandas as pd

InterpolationMethod = Literal["time", "linear"]


def _validate_positive_int(value: int, name: str) -> int:
    if not isinstance(value, (int, np.integer)) or isinstance(value, bool) or value <= 0:
        raise ValueError(f"{name} must be a positive integer, got {value!r}")
    return int(value)


def _validate_ratio(value: float, name: str) -> float:
    if not isinstance(value, (int, float, np.floating)) or isinstance(value, bool):
        raise TypeError(f"{name} must be numeric, got {type(value).__name__}")
    ratio = float(value)
    if not 0.0 <= ratio < 1.0:
        raise ValueError(f"{name} must satisfy 0 <= value < 1, got {ratio}")
    return ratio


def _validate_threshold(value: float, name: str) -> float:
    if not isinstance(value, (int, float, np.floating)) or isinstance(value, bool):
        raise TypeError(f"{name} must be numeric, got {type(value).__name__}")
    threshold = float(value)
    if not np.isfinite(threshold) or threshold <= 0:
        raise ValueError(f"{name} must be a finite positive number, got {threshold}")
    return threshold


def _validate_series(series: pd.Series, name: str) -> pd.Series:
    if not isinstance(series, pd.Series):
        raise TypeError(f"{name} must be a pandas Series, got {type(series).__name__}")
    if not isinstance(series.index, pd.DatetimeIndex):
        raise TypeError(f"{name} must have a DatetimeIndex")
    if series.empty:
        raise ValueError(f"{name} must not be empty")
    return series.astype(float)
