"""Synthetic anomaly injection and interpolation-based outlier treatment."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .validation import InterpolationMethod, _validate_positive_int, _validate_series, _validate_threshold


def simulate_outliers(
    series: pd.Series,
    outlier_count: int,
    magnitude_in_std: float,
    random_seed: int,
) -> tuple[pd.Series, pd.DataFrame]:
    clean = _validate_series(series, "series")
    count = _validate_positive_int(outlier_count, "outlier_count")
    magnitude = _validate_threshold(magnitude_in_std, "magnitude_in_std")
    seed = _validate_positive_int(random_seed, "random_seed") if random_seed != 0 else 0

    valid_positions = np.flatnonzero(clean.notna().to_numpy())
    if valid_positions.size < count + 2:
        raise ValueError("series is too short for the requested outlier_count")

    rng = np.random.default_rng(seed + 1)
    sampled = rng.choice(valid_positions[1:-1], size=count, replace=False)
    sampled = np.sort(sampled)

    std = float(clean.dropna().std(ddof=1))
    direction = rng.choice([-1.0, 1.0], size=count)
    delta = direction * magnitude * std

    corrupted = clean.copy()
    corrupted.iloc[sampled] = corrupted.iloc[sampled].to_numpy() + delta
    corrupted.name = clean.name

    ground_truth = pd.DataFrame(
        {
            "timestamp": clean.index[sampled],
            "original_value": clean.iloc[sampled].to_numpy(),
            "injected_value": corrupted.iloc[sampled].to_numpy(),
            "injection_delta": delta,
            "is_injected_outlier": True,
        }
    ).set_index("timestamp")
    return corrupted, ground_truth


def treat_outliers(
    series: pd.Series,
    outlier_mask: pd.Series,
    method: InterpolationMethod = "time",
) -> tuple[pd.Series, pd.DataFrame]:
    clean = _validate_series(series, "series")
    if not clean.index.equals(outlier_mask.index):
        raise ValueError("outlier_mask must share the index of series")

    mask = outlier_mask.astype(bool) & clean.notna()
    treated = clean.copy()
    treated.loc[mask] = np.nan
    treated = treated.interpolate(method=method, limit_area="inside")
    treated.name = clean.name

    log = pd.DataFrame(
        {
            "timestamp": clean.index[mask],
            "original_value": clean[mask].to_numpy(),
            "treated_value": treated[mask].to_numpy(),
        }
    ).set_index("timestamp")
    return treated, log
