"""MCAR missing-value simulation and missingness summarization."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from .validation import _validate_positive_int, _validate_ratio, _validate_series


def simulate_missing_values(
    series: pd.Series,
    missing_ratio: float,
    random_seed: int,
    preserve_boundaries: bool = True,
) -> tuple[pd.Series, pd.Series]:
    clean = _validate_series(series, "series")
    ratio = _validate_ratio(missing_ratio, "missing_ratio")
    seed = _validate_positive_int(random_seed, "random_seed") if random_seed != 0 else 0

    observed_positions = np.flatnonzero(clean.notna().to_numpy())
    eligible_positions = observed_positions
    if preserve_boundaries and eligible_positions.size >= 2:
        eligible_positions = eligible_positions[1:-1]

    n_missing = int(round(ratio * len(clean)))
    n_missing = min(n_missing, eligible_positions.size)
    if n_missing == 0:
        mask = pd.Series(False, index=clean.index, name="is_simulated_missing")
        return clean.copy(), mask

    rng = np.random.default_rng(seed)
    sampled = rng.choice(eligible_positions, size=n_missing, replace=False)
    mask = pd.Series(False, index=clean.index, name="is_simulated_missing")
    mask.iloc[np.sort(sampled)] = True

    corrupted = clean.copy()
    corrupted.loc[mask] = np.nan
    corrupted.name = clean.name
    return corrupted, mask


def summarize_missing_values(series: pd.Series) -> dict[str, Any]:
    clean = _validate_series(series, "series")
    n_total = int(len(clean))
    n_missing = int(clean.isna().sum())
    return {
        "n_observations": n_total,
        "n_missing": n_missing,
        "missing_ratio": float(n_missing / n_total),
        "missing_percentage": float(n_missing / n_total * 100.0),
        "missing_timestamps": [str(ts) for ts in clean.index[clean.isna()]],
    }
