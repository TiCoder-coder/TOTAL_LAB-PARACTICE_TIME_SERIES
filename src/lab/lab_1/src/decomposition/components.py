"""Consolidated decomposition component table (STL raw/log + Classical)."""

from __future__ import annotations

from typing import Any

import pandas as pd
from statsmodels.tsa.seasonal import DecomposeResult


def build_components_dataframe(
    stl_raw_result: DecomposeResult,
    classical_result: DecomposeResult,
    stl_log_result: DecomposeResult | None = None,
) -> pd.DataFrame:
    data: dict[str, Any] = {
        "observed": stl_raw_result.observed.astype(float),
        "stl_trend": stl_raw_result.trend.astype(float),
        "stl_seasonal": stl_raw_result.seasonal.astype(float),
        "stl_resid": stl_raw_result.resid.astype(float),
    }
    if stl_log_result is not None:
        data["stl_log_observed"] = stl_log_result.observed.astype(float)
        data["stl_log_trend"] = stl_log_result.trend.astype(float)
        data["stl_log_seasonal"] = stl_log_result.seasonal.astype(float)
        data["stl_log_resid"] = stl_log_result.resid.astype(float)
    data["classical_trend"] = classical_result.trend.astype(float)
    data["classical_seasonal"] = classical_result.seasonal.astype(float)
    data["classical_resid"] = classical_result.resid.astype(float)
    frame = pd.DataFrame(data, index=stl_raw_result.observed.index)
    frame.index.name = stl_raw_result.observed.index.name or "Month"
    return frame
