"""Unit tests for `decomposition/summary` builders."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[4]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402
from decomposition import decompose_classical, decompose_stl  # noqa: E402
from decomposition.summary import (  # noqa: E402
    _summarize_seasonal_profile,
    _summarize_trend_dynamics,
    summarize_decomposition,
)


@pytest.fixture(scope="module")
def passengers() -> tuple[dict, pd.Series]:
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    return cfg, clean_df[cfg["dataset"]["value_column"]].astype(float)


def test_trend_dynamics_known_fields(passengers) -> None:
    _cfg, series = passengers
    trend = series.rolling(window=12, center=True).mean()
    payload = _summarize_trend_dynamics(trend)

    assert payload["increasing_steps"] + (payload["total_steps"] - payload["increasing_steps"]) == payload["total_steps"]
    assert 0.0 <= payload["increasing_share"] <= 1.0
    assert payload["net_change"] == pytest.approx(payload["end_value"] - payload["start_value"], abs=1e-4)


def test_trend_dynamics_requires_two_valid_points() -> None:
    with pytest.raises(ValueError):
        _summarize_trend_dynamics(pd.Series([pd.NA]))


def test_seasonal_profile_additive_and_multiplicative(passengers) -> None:
    cfg, series = passengers
    stl = decompose_stl(series, period=cfg["decomposition"]["seasonal_period"])
    classical = decompose_classical(series, period=12, model="multiplicative")

    additive = _summarize_seasonal_profile(stl.seasonal, model="additive")
    multiplicative = _summarize_seasonal_profile(classical.seasonal, model="multiplicative")

    assert len(additive["monthly_means"]) == 12
    assert "peak_to_trough_spread" in additive
    assert "peak_to_trough_ratio" in multiplicative
    assert 1 <= additive["peak_month"] <= 12


def test_summarize_decomposition_structure(passengers) -> None:
    cfg, series = passengers
    period = cfg["decomposition"]["seasonal_period"]
    stl_raw = decompose_stl(series, period=period)
    stl_log = decompose_stl(series, period=period, log_transform=True)
    classical = decompose_classical(series, period=period, model="multiplicative")

    summary, residual_tables = summarize_decomposition(
        series, stl_raw, classical, cfg, stl_log_result=stl_log
    )

    assert summary["exercise"] == "LAB1-EX3"
    assert summary["n_observations"] == len(series)
    assert set(summary["methods"]) == {"stl_raw", "stl_log", "classical_multiplicative"}
    assert set(residual_tables) == set(summary["methods"])
    for payload in summary["methods"].values():
        for key in ("model_type", "strengths", "trend_dynamics", "seasonal_profile", "residual_diagnostics"):
            assert key in payload
