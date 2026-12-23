from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd

UNIVARIATE = "univariate"
MULTIVARIATE = "multivariate"


@dataclass(frozen=True)
class WindowedData:
    variant: str
    feature_names: tuple[str, ...]
    x_train: np.ndarray
    y_train: np.ndarray
    x_test: np.ndarray
    y_test: np.ndarray
    target_mean: float
    target_std: float
    test_input_raw: np.ndarray
    test_target_raw: np.ndarray
    test_input_dates: pd.DatetimeIndex
    test_target_dates: pd.DatetimeIndex
    n_train_months: int


def build_feature_frame(series: pd.Series, rolling_window: int) -> pd.DataFrame:
    if not isinstance(series.index, pd.DatetimeIndex):
        raise TypeError("series must have a DatetimeIndex")
    months = series.index.month.to_numpy()
    angle = 2.0 * np.pi * (months - 1) / 12.0
    frame = pd.DataFrame(index=series.index)
    frame["passengers"] = series.to_numpy(dtype=float)
    frame["month_sin"] = np.sin(angle)
    frame["month_cos"] = np.cos(angle)
    frame["year"] = series.index.year.to_numpy(dtype=float)
    frame["rolling_mean_12"] = series.rolling(window=rolling_window, min_periods=1).mean().to_numpy()
    return frame


def make_windows(
    values: np.ndarray,
    target: np.ndarray,
    input_window: int,
    horizon: int,
    starts: range,
) -> tuple[np.ndarray, np.ndarray]:
    x = np.stack([values[s : s + input_window] for s in starts]).astype(np.float32)
    y = np.stack([target[s + input_window : s + input_window + horizon] for s in starts]).astype(np.float32)
    return x, y


def prepare_windowed_data(
    series: pd.Series,
    settings: dict[str, Any],
    variant: str,
) -> WindowedData:
    data_cfg = settings["data"]
    if variant not in settings["features"]:
        raise KeyError(f"Unknown variant: {variant}")
    window = int(data_cfg["input_window"])
    horizon = int(data_cfg["horizon"])
    test_months = int(data_cfg["test_months"])
    names = tuple(settings["features"][variant])
    n_total = len(series)
    n_train = n_total - test_months
    if horizon != test_months:
        raise ValueError("horizon must equal test_months for the single forecast origin design")
    if n_train < window + horizon:
        raise ValueError("not enough training months for one window")

    frame = build_feature_frame(series, int(data_cfg["rolling_window"]))
    scaled = frame.copy()
    for column in ("passengers", "year", "rolling_mean_12"):
        train_part = frame[column].iloc[:n_train]
        mean = float(train_part.mean())
        std = float(train_part.std(ddof=0))
        scaled[column] = (frame[column] - mean) / std
    target_mean = float(frame["passengers"].iloc[:n_train].mean())
    target_std = float(frame["passengers"].iloc[:n_train].std(ddof=0))

    values = scaled[list(names)].to_numpy(dtype=np.float32)
    target = scaled["passengers"].to_numpy(dtype=np.float32)

    train_starts = range(0, n_train - window - horizon + 1)
    x_train, y_train = make_windows(values, target, window, horizon, train_starts)
    test_start = n_total - horizon - window
    x_test, y_test = make_windows(values, target, window, horizon, range(test_start, test_start + 1))

    raw = frame["passengers"].to_numpy(dtype=float)
    return WindowedData(
        variant=variant,
        feature_names=names,
        x_train=x_train,
        y_train=y_train,
        x_test=x_test,
        y_test=y_test,
        target_mean=target_mean,
        target_std=target_std,
        test_input_raw=raw[test_start : test_start + window].copy(),
        test_target_raw=raw[test_start + window :].copy(),
        test_input_dates=series.index[test_start : test_start + window],
        test_target_dates=series.index[test_start + window :],
        n_train_months=n_train,
    )


def inverse_target(scaled: np.ndarray, data: WindowedData) -> np.ndarray:
    return np.asarray(scaled, dtype=float) * data.target_std + data.target_mean
