from typing import Any

import numpy as np
import pandas as pd


def validate_series_for_model(series: pd.Series, name: str = "series") -> pd.Series:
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


def validate_seasonal_order(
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


def extract_fit_summary(
    result: Any,
    clean: pd.Series,
    captured_warnings: list[Any],
) -> dict[str, Any]:
    mle_retvals = getattr(result, "mle_retvals", None)
    converged = bool(mle_retvals.get("converged", False)) if isinstance(mle_retvals, dict) else False
    resid = pd.Series(
        np.asarray(result.resid, dtype="float64"),
        index=clean.index,
        name="residual",
    )
    warning_messages = [f"{item.category.__name__}: {item.message}" for item in captured_warnings]
    return {
        "aic": float(result.aic),
        "bic": float(result.bic),
        "converged": converged,
        "warnings": warning_messages,
        "resid": resid,
        "result": result,
    }


def forecast_model(
    fit: dict[str, Any],
    steps: int,
    index: pd.Index,
    model_label: str,
) -> pd.Series:
    if not isinstance(fit, dict) or "result" not in fit:
        raise ValueError(f"fit must be a result dictionary returned by fit_{model_label.lower()}")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 1:
        raise ValueError(f"steps must be a positive integer, got {steps!r}")
    if not isinstance(index, pd.Index):
        index = pd.Index(index)
    if len(index) != steps:
        raise ValueError(f"index length ({len(index)}) must equal steps ({steps})")
    raw_forecast = fit["result"].forecast(steps=steps)
    values = np.asarray(raw_forecast, dtype="float64")
    if values.shape != (steps,) or not np.all(np.isfinite(values)):
        raise ValueError(f"{model_label} forecast returned invalid or non-finite values")
    return pd.Series(values, index=index, name="forecast")


def compare_models(rows: dict[str, dict[str, Any]]) -> pd.DataFrame:
    if not isinstance(rows, dict) or not rows:
        raise ValueError("rows must be a non-empty dict mapping model names to metric dicts")
    records: list[dict[str, Any]] = []
    required = ("mae", "rmse", "mape")
    for model_name, metrics in rows.items():
        if not isinstance(metrics, dict):
            raise TypeError(f"Metrics for {model_name!r} must be a dict")
        missing = [key for key in required if key not in metrics]
        if missing:
            raise ValueError(f"Metrics for {model_name!r} missing required keys: {missing}")
        row = {"model": str(model_name)}
        for key, value in metrics.items():
            row[str(key)] = value
        records.append(row)
    df = pd.DataFrame(records)
    return df.sort_values("rmse", ascending=True).reset_index(drop=True)
