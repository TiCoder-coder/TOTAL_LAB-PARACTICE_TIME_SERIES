"""Consolidated decomposition component table (STL raw/log + Classical)."""

from __future__ import annotations

from typing import Any

import pandas as pd
from statsmodels.tsa.seasonal import DecomposeResult


def build_components_dataframe(
    observed: pd.Series,
    stl_log_result: DecomposeResult,
    classical_result: DecomposeResult,
) -> pd.DataFrame:
    data: dict[str, Any] = {
        "observed": observed.astype(float),
        "stl_log_observed": stl_log_result.observed.astype(float),
        "stl_log_trend": stl_log_result.trend.astype(float),
        "stl_log_seasonal": stl_log_result.seasonal.astype(float),
        "stl_log_resid": stl_log_result.resid.astype(float),
        "classical_trend": classical_result.trend.astype(float),
        "classical_seasonal": classical_result.seasonal.astype(float),
        "classical_resid": classical_result.resid.astype(float),
    }
    frame = pd.DataFrame(data, index=observed.index)
    frame.index.name = observed.index.name or "Month"
    return frame
