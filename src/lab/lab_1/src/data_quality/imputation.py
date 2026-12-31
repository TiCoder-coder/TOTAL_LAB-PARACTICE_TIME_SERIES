"""Missing-value imputation strategies and recovery evaluation."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from .validation import InterpolationMethod, _validate_series


def impute_forward_fill(series: pd.Series) -> pd.Series:
    clean = _validate_series(series, "series")
    filled = clean.ffill()
    filled.name = clean.name
    return filled


def impute_interpolation(
    series: pd.Series,
    method: InterpolationMethod = "time",
    limit_area: str | None = "inside",
) -> pd.Series:
    clean = _validate_series(series, "series")
    if method not in ("time", "linear"):
        raise ValueError(f"Unsupported interpolation method: {method!r}")
    if limit_area not in (None, "inside", "outside"):
        raise ValueError(f"Unsupported limit_area: {limit_area!r}")
    filled = clean.interpolate(method=method, limit_area=limit_area)
    filled.name = clean.name
    return filled


def evaluate_imputation(
    ground_truth: pd.Series,
    candidate: pd.Series,
    mask: pd.Series,
) -> dict[str, Any]:
    truth = _validate_series(ground_truth, "ground_truth")
    estimate = _validate_series(candidate, "candidate")
    if not truth.index.equals(estimate.index):
        raise ValueError("ground_truth and candidate must share the same index")
    if not truth.index.equals(mask.index):
        raise ValueError("mask must share the index of ground_truth")

    masked = mask.astype(bool)
    n_masked = int(masked.sum())
    recovered = masked & estimate.notna()
    n_recovered = int(recovered.sum())
    evaluation = recovered & truth.notna()
    n_evaluated = int(evaluation.sum())

    if n_evaluated == 0:
        mae = None
        rmse = None
    else:
        errors = estimate[evaluation] - truth[evaluation]
        mae = float(errors.abs().mean())
        rmse = float(np.sqrt((errors**2).mean()))

    return {
        "n_masked": n_masked,
        "n_recovered": n_recovered,
        "n_remaining_missing": int(masked.sum() - n_recovered),
        "recovery_coverage": float(n_recovered / n_masked) if n_masked else None,
        "n_evaluated": n_evaluated,
        "mae": mae,
        "rmse": rmse,
    }
