import warnings
from typing import Any

import numpy as np
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

from arima_model.validation import validate_order, validate_series_for_arima


def _validate_seasonal_order(
    seasonal_order: tuple[int, int, int, int],
) -> tuple[int, int, int, int]:
    if not isinstance(seasonal_order, (tuple, list)) or len(seasonal_order) != 4:
        raise ValueError(
            f"seasonal_order must be a 4-tuple (P, D, Q, s), got {seasonal_order!r}"
        )
    for item in seasonal_order:
        if isinstance(item, bool) or not isinstance(item, int):
            raise TypeError(
                f"seasonal_order elements must be integers, got {type(item).__name__}"
            )
    s_p, s_d, s_q, period = seasonal_order
    if s_p < 0 or s_d < 0 or s_q < 0:
        raise ValueError(
            f"seasonal_order (P, D, Q) must be non-negative, got {seasonal_order!r}"
        )
    if period < 1:
        raise ValueError(f"seasonal period s must be >= 1, got {period}")
    return (s_p, s_d, s_q, period)


def fit_sarima(
    train: pd.Series,
    order: tuple[int, int, int],
    seasonal_order: tuple[int, int, int, int],
) -> dict[str, Any]:
    clean = validate_series_for_arima(train, "train")
    validated_order = validate_order(order)
    validated_seasonal = _validate_seasonal_order(seasonal_order)
    _, d, _ = validated_order
    s_p, s_d, s_q, period = validated_seasonal
    min_obs = d + s_d * period + max(s_p, s_q) * period + 2
    if len(clean) < min_obs:
        raise ValueError(
            f"train requires at least {min_obs} observations for SARIMA{validated_order}{validated_seasonal}, got {len(clean)}"
        )
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        result = SARIMAX(
            clean,
            order=validated_order,
            seasonal_order=validated_seasonal,
            enforce_stationarity=True,
            enforce_invertibility=True,
        ).fit(disp=False)
    mle_retvals = getattr(result, "mle_retvals", None)
    converged = bool(mle_retvals.get("converged", False)) if isinstance(mle_retvals, dict) else False
    resid = pd.Series(
        np.asarray(result.resid, dtype="float64"),
        index=clean.index,
        name="residual",
    )
    warning_messages = [f"{item.category.__name__}: {item.message}" for item in captured]
    return {
        "order": validated_order,
        "seasonal_order": validated_seasonal,
        "aic": float(result.aic),
        "bic": float(result.bic),
        "converged": converged,
        "warnings": warning_messages,
        "resid": resid,
        "result": result,
    }


def forecast_sarima(
    fit: dict[str, Any],
    steps: int,
    index: pd.Index,
) -> pd.Series:
    if not isinstance(fit, dict) or "result" not in fit:
        raise ValueError("fit must be a result dictionary returned by fit_sarima")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 1:
        raise ValueError(f"steps must be a positive integer, got {steps!r}")
    if not isinstance(index, pd.Index):
        index = pd.Index(index)
    if len(index) != steps:
        raise ValueError(f"index length ({len(index)}) must equal steps ({steps})")
    raw_forecast = fit["result"].forecast(steps=steps)
    values = np.asarray(raw_forecast, dtype="float64")
    if values.shape != (steps,) or np.isnan(values).any():
        raise ValueError("SARIMA forecast returned invalid or NaN values")
    return pd.Series(values, index=index, name="forecast")
