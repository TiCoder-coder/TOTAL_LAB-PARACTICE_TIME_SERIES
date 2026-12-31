"""Seasonal profile summary for a decomposition seasonal component."""

from __future__ import annotations

from typing import Any

import pandas as pd


def _summarize_seasonal_profile(seasonal: pd.Series, model: str) -> dict[str, Any]:
    valid = seasonal.dropna().astype(float)
    monthly_means = valid.groupby(valid.index.month).mean()
    peak_month = int(monthly_means.idxmax())
    trough_month = int(monthly_means.idxmin())
    peak_value = float(monthly_means.loc[peak_month])
    trough_value = float(monthly_means.loc[trough_month])

    profile: dict[str, Any] = {
        "peak_month": peak_month,
        "peak_mean": round(peak_value, 4),
        "trough_month": trough_month,
        "trough_mean": round(trough_value, 4),
        "monthly_means": {str(int(m)): round(float(v), 4) for m, v in monthly_means.items()},
    }
    if model == "multiplicative":
        profile["peak_pct_above_baseline"] = round((peak_value - 1.0) * 100.0, 2)
        profile["trough_pct_below_baseline"] = round((1.0 - trough_value) * 100.0, 2)
        profile["peak_to_trough_ratio"] = round(peak_value / trough_value, 4)
    else:
        profile["peak_to_trough_spread"] = round(peak_value - trough_value, 4)
        yearly_amp = valid.groupby(valid.index.year).agg(lambda x: float(x.max() - x.min()))
        first_year = int(yearly_amp.index.min())
        last_year = int(yearly_amp.index.max())
        first_amp = float(yearly_amp.loc[first_year])
        last_amp = float(yearly_amp.loc[last_year])
        profile["first_year"] = first_year
        profile["last_year"] = last_year
        profile["first_year_amplitude"] = round(first_amp, 4)
        profile["last_year_amplitude"] = round(last_amp, 4)
        profile["amplitude_growth_ratio"] = round(last_amp / first_amp, 4) if first_amp > 0.0 else None
    return profile
