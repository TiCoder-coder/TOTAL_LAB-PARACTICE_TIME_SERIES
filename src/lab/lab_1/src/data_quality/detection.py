"""Outlier detectors (rolling z-score, global z-score, IQR) and detection comparison."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .rolling import compute_rolling_statistics
from .validation import _validate_positive_int, _validate_series, _validate_threshold


def detect_rolling_outliers(
    series: pd.Series,
    window: int,
    min_periods: int | None = None,
    ddof: int = 1,
    z_threshold: float = 3.0,
) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    window = _validate_positive_int(window, "window")
    threshold = _validate_threshold(z_threshold, "z_threshold")
    stats = compute_rolling_statistics(clean.shift(1), window, min_periods, ddof)

    std = stats["rolling_std"]
    mean = stats["rolling_mean"]
    evaluable = std.notna() & (std > 0) & clean.notna()
    score = pd.Series(np.nan, index=clean.index, name="rolling_score")
    score[evaluable] = (clean[evaluable] - mean[evaluable]) / std[evaluable]
    flag = (score.abs() > threshold).fillna(False)

    return pd.DataFrame(
        {
            "observed": clean,
            "rolling_mean": mean,
            "rolling_variance": stats["rolling_variance"],
            "rolling_std": std,
            "rolling_score": score,
            "rolling_outlier_flag": flag.astype(bool),
            "rolling_evaluable": evaluable.astype(bool),
        }
    )


def detect_zscore_outliers(
    series: pd.Series,
    z_threshold: float = 3.0,
    ddof: int = 1,
) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    threshold = _validate_threshold(z_threshold, "z_threshold")
    valid = clean.dropna()
    if valid.empty:
        raise ValueError("series contains no valid observations")

    mean = float(valid.mean())
    std = float(valid.std(ddof=ddof))
    evaluable = clean.notna() & np.isfinite(clean)
    if std == 0 or not np.isfinite(std):
        score = pd.Series(0.0, index=clean.index).where(evaluable, np.nan)
        flag = pd.Series(False, index=clean.index)
    else:
        score = ((clean - mean) / std).where(evaluable)
        flag = (score.abs() > threshold).fillna(False)

    return pd.DataFrame(
        {
            "observed": clean,
            "zscore": score,
            "zscore_outlier_flag": flag.astype(bool),
            "zscore_evaluable": evaluable.astype(bool),
        }
    )


def detect_iqr_outliers(series: pd.Series, iqr_multiplier: float = 1.5) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    multiplier = _validate_threshold(iqr_multiplier, "iqr_multiplier")
    valid = clean.dropna()
    if valid.empty:
        raise ValueError("series contains no valid observations")

    q1 = float(valid.quantile(0.25))
    q3 = float(valid.quantile(0.75))
    iqr = q3 - q1
    lower_bound = q1 - multiplier * iqr
    upper_bound = q3 + multiplier * iqr
    evaluable = clean.notna() & np.isfinite(clean)

    if iqr == 0:
        flag = pd.Series(False, index=clean.index)
    else:
        flag = ((clean < lower_bound) | (clean > upper_bound)).fillna(False)

    return pd.DataFrame(
        {
            "observed": clean,
            "q1": q1,
            "q3": q3,
            "iqr": iqr,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "iqr_outlier_flag": flag.astype(bool),
            "iqr_evaluable": evaluable.astype(bool),
        }
    )


def compare_outlier_detections(
    detections: dict[str, pd.Series],
    injected: pd.Series | None = None,
) -> pd.DataFrame:
    if not detections:
        raise ValueError("detections must not be empty")
    index = next(iter(detections.values())).index
    for name, flags in detections.items():
        if not flags.index.equals(index):
            raise ValueError(f"detection series {name!r} has a different index")

    table = pd.DataFrame({name: flags.astype(bool) for name, flags in detections.items()})
    if injected is not None:
        if not injected.index.equals(index):
            raise ValueError("injected mask has a different index")
        labels = injected.astype(bool)
        table["is_injected_outlier"] = labels
        for name in detections:
            detected = table[name]
            true_positive = int((detected & labels).sum())
            table[f"{name}_detected_injected"] = detected & labels
            table[f"{name}_precision"] = (
                float(true_positive / detected.sum()) if detected.sum() else None
            )
            table[f"{name}_recall"] = (
                float(true_positive / labels.sum()) if labels.sum() else None
            )
    table["n_detectors_flagging"] = (
        table[[name for name in detections]].astype(int).sum(axis=1)
    )
    return table
