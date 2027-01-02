import warnings
from typing import Any

import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

from .common import (
    extract_fit_summary,
    forecast_model,
    validate_order,
    validate_series_for_model,
)


def fit_arima(
    train: pd.Series,
    order: tuple[int, int, int],
) -> dict[str, Any]:
    clean = validate_series_for_model(train, "train")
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
    trend = str(getattr(result.model, "trend", "c" if d == 0 else "n"))
    summary = extract_fit_summary(result, clean, captured)
    return {
        "order": validated_order,
        "trend": trend,
        **summary,
    }


def forecast_arima(
    fit: dict[str, Any],
    steps: int,
    index: pd.Index,
) -> pd.Series:
    return forecast_model(fit, steps, index, "ARIMA")
