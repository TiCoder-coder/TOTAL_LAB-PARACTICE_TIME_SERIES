"""Synthetic Gaussian white-noise generation."""

from __future__ import annotations

import numpy as np
import pandas as pd


def generate_white_noise(
    n_samples: int, mean: float, std: float, random_seed: int
) -> pd.Series:
    values = np.random.default_rng(random_seed).normal(loc=mean, scale=std, size=n_samples)
    return pd.Series(values, name="white_noise")
