from inspect import signature
from typing import Any

import pandas as pd
from statsmodels.tsa.stattools import adfuller

from .validation import validate_adf_input

VALID_REGRESSIONS = ("c", "ct", "n", "ctt")
VALID_AUTOLAGS = ("AIC", "BIC", "t-stat", None)
_ADF_RETURN_OPTIONS = {"result_object": False} if "result_object" in signature(adfuller).parameters else {}


def run_adf(
    series: pd.Series,
    alpha: float = 0.05,
    regression: str = "c",
    autolag: str | None = "AIC",
    maxlag: int | None = None,
) -> dict[str, Any]:
    result, _ = _fit_adf(series, alpha, regression, autolag, maxlag, False)
    return result


def _fit_adf(
    series: pd.Series,
    alpha: float,
    regression: str,
    autolag: str | None,
    maxlag: int | None,
    with_regression: bool,
) -> tuple[dict[str, Any], Any]:
    validate_adf_input(series, alpha, regression, autolag, maxlag)
    result = adfuller(
        series.to_numpy(dtype=float),
        autolag=autolag,
        maxlag=maxlag,
        regression=regression,
        regresults=with_regression,
        **_ADF_RETURN_OPTIONS,
    )
    fit = None
    if with_regression:
        statistic, p_value, critical_values, stored = result
        used_lag, n_obs, fit = stored.usedlag, stored.nobs, stored.resols
    else:
        statistic, p_value, used_lag, n_obs, critical_values = result[:5]
    return {
        "statistic": float(statistic),
        "p_value": float(p_value),
        "used_lag": int(used_lag),
        "n_obs": int(n_obs),
        "critical_values": {key: float(value) for key, value in critical_values.items()},
        "is_stationary": bool(p_value < alpha),
        "alpha": float(alpha),
        "regression": regression,
        "autolag": autolag,
        "maxlag": maxlag,
        "null_hypothesis": (
            "Chuỗi có nghiệm đơn vị (unit root), tức là chuỗi không dừng; "
            "bác bỏ H0 khi p-value < alpha thì kết luận chuỗi dừng."
        ),
    }, fit
