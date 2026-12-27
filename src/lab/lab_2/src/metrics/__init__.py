import numpy as np


def _as_1d_float(array: object, name: str) -> np.ndarray:
    values = np.asarray(array, dtype="float64")
    if values.ndim != 1:
        raise ValueError(f"{name} must be one-dimensional, got shape {values.shape}")
    if not np.all(np.isfinite(values)):
        raise ValueError(f"{name} contains NaN or infinite values")
    return values


def compute_metrics(y_true: object, y_pred: object) -> dict[str, float]:
    actual = _as_1d_float(y_true, "y_true")
    predicted = _as_1d_float(y_pred, "y_pred")
    if actual.shape != predicted.shape:
        raise ValueError(
            f"y_true and y_pred must have equal length, got {len(actual)} and {len(predicted)}"
        )
    if len(actual) == 0:
        raise ValueError("y_true and y_pred must not be empty")

    errors = actual - predicted
    abs_errors = np.abs(errors)
    mae = float(np.mean(abs_errors))
    rmse = float(np.sqrt(np.mean(errors ** 2)))
    if np.any(actual == 0):
        raise ValueError("MAPE is undefined when y_true contains zero")
    mape = float(np.mean(abs_errors / np.abs(actual)) * 100.0)
    return {"mae": mae, "rmse": rmse, "mape": mape}
