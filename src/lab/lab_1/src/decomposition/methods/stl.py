"""STL seasonal-trend decomposition (optionally on the log scale)."""

from __future__ import annotations

import numpy as np
import pandas as pd
from statsmodels.tsa.seasonal import STL, DecomposeResult

from ..validation import _validate_positive_series


def decompose_stl(
    series: pd.Series,
    period: int,
    robust: bool = True,
    log_transform: bool = False,
) -> DecomposeResult:
    if period < 2:
        raise ValueError(f"Seasonal period must be >= 2, got {period}.")
    target = (
        _validate_positive_series(series, "log STL decomposition")
        if log_transform
        else series.astype(float)
    )
    if log_transform:
        target = pd.Series(np.log(target.to_numpy()), index=target.index, name=target.name)
    return STL(target, period=period, robust=robust).fit()
