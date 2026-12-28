from collections.abc import Iterable
from statistics import NormalDist

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import acf, pacf

from .validation import validate_series


def acf_pacf_table(series: pd.Series, nlags: int, alpha: float) -> pd.DataFrame:
    values = validate_series(series, nlags)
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
