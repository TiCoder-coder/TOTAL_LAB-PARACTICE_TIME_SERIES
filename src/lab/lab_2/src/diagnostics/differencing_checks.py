import warnings
from collections.abc import Iterable

import pandas as pd
from statsmodels.tsa.stattools import acf, kpss

from stationarity import difference_series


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
