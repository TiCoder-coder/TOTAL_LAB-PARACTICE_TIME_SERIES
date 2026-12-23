"""Shared input validation for decomposition routines."""

from __future__ import annotations

import pandas as pd


def _validate_positive_series(series: pd.Series, context: str) -> pd.Series:
    clean = series.astype(float)
    if clean.empty:
        raise ValueError(f"Series cannot be empty for {context}.")
    if bool((clean <= 0).any()):
        raise ValueError(f"Series must be strictly positive for {context}.")
    return clean
