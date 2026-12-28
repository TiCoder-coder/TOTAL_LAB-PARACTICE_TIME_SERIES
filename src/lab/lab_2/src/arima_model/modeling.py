import warnings
from typing import Any

import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

from .validation import validate_order, validate_series_for_arima


def fit_arima(
    train: pd.Series,
    order: tuple[int, int, int],
) -> dict[str, Any]:
    clean = validate_series_for_arima(train, "train")
    validated_order = validate_order(order)
    p, d, q = validated_order
    min_obs = max(p, q) + d + 2
    if len(clean) < min_obs:
        raise ValueError(
            f"train requires at least {min_obs} observations for ARIMA{validated_order}, got {len(clean)}"
        )
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        result = ARIMA(clean, order=validated_order).fit()
    mle_retvals = getattr(result, "mle_retvals", None)
    converged = bool(mle_retvals.get("converged", False)) if isinstance(mle_retvals, dict) else False
    trend = str(getattr(result.model, "trend", "c" if d == 0 else "n"))
    resid = pd.Series(
        np.asarray(result.resid, dtype="float64"),
        index=clean.index,
        name="residual",
    )
    warning_messages = [f"{item.category.__name__}: {item.message}" for item in captured]
    return {
        "order": validated_order,
        "aic": float(result.aic),
        "bic": float(result.bic),
        "converged": converged,
        "trend": trend,
        "warnings": warning_messages,
        "resid": resid,
        "result": result,
    }


def forecast_arima(
    fit: dict[str, Any],
    steps: int,
    index: pd.Index,
) -> pd.Series:
    if not isinstance(fit, dict) or "result" not in fit:
        raise ValueError("fit must be a result dictionary returned by fit_arima")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 1:
        raise ValueError(f"steps must be a positive integer, got {steps!r}")
    if not isinstance(index, pd.Index):
        index = pd.Index(index)
    if len(index) != steps:
        raise ValueError(f"index length ({len(index)}) must equal steps ({steps})")
    raw_forecast = fit["result"].forecast(steps=steps)
    values = np.asarray(raw_forecast, dtype="float64")
    if values.shape != (steps,) or not np.all(np.isfinite(values)):
        raise ValueError("ARIMA forecast returned invalid or non-finite values")
    return pd.Series(values, index=index, name="forecast")
