import warnings
from typing import Any

import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

from .common import (
    extract_fit_summary,
    forecast_model,
    validate_order,
    validate_seasonal_order,
    validate_series_for_model,
)


def fit_sarima(
    train: pd.Series,
    order: tuple[int, int, int],
    seasonal_order: tuple[int, int, int, int],
) -> dict[str, Any]:
    clean = validate_series_for_model(train, "train")
    validated_order = validate_order(order)
    validated_seasonal = validate_seasonal_order(seasonal_order)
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
    summary = extract_fit_summary(result, clean, captured)
    return {
        "order": validated_order,
        "seasonal_order": validated_seasonal,
        **summary,
    }


def forecast_sarima(
    fit: dict[str, Any],
    steps: int,
    index: pd.Index,
) -> pd.Series:
    return forecast_model(fit, steps, index, "SARIMA")
