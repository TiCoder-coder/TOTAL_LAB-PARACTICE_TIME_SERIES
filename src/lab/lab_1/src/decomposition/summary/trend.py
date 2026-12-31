"""Trend dynamics summary for a decomposition trend component."""

from __future__ import annotations

from typing import Any

import pandas as pd


def _summarize_trend_dynamics(trend: pd.Series) -> dict[str, Any]:
    valid = trend.dropna().astype(float)
    if len(valid) < 2:
        raise ValueError("Trend series needs at least 2 valid observations.")
    start_val = float(valid.iloc[0])
    end_val = float(valid.iloc[-1])
    diffs = valid.diff().dropna()
    inc_steps = int((diffs > 0).sum())
    total_steps = int(len(diffs))
    ratio = float(end_val / start_val) if start_val != 0.0 else None
    return {
        "start_date": f"{valid.index.min():%Y-%m}",
        "end_date": f"{valid.index.max():%Y-%m}",
        "start_value": round(start_val, 4),
        "end_value": round(end_val, 4),
        "net_change": round(end_val - start_val, 4),
        "ratio": round(ratio, 4) if ratio is not None else None,
        "increasing_steps": inc_steps,
        "total_steps": total_steps,
        "increasing_share": round(inc_steps / total_steps, 4),
    }
