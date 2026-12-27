from pathlib import Path
import sys

import numpy as np
import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from stationarity import run_adf


def test_run_adf_random_walk_is_non_stationary():
    rng = np.random.default_rng(42)
    series = pd.Series(np.cumsum(rng.normal(size=300)), dtype=float)
    result = run_adf(series)
    assert result["is_stationary"] is False
    assert result["p_value"] >= 0.05
    assert result["n_obs"] > 0
    assert "5%" in result["critical_values"]


def test_run_adf_white_noise_is_stationary():
    rng = np.random.default_rng(42)
    series = pd.Series(rng.normal(size=300), dtype=float)
    result = run_adf(series)
    assert result["is_stationary"] is True
    assert result["p_value"] < 0.05
    assert result["statistic"] < result["critical_values"]["5%"]


def test_run_adf_respects_alpha_and_reports_parameters():
    rng = np.random.default_rng(7)
    series = pd.Series(rng.normal(size=200), dtype=float)
    result = run_adf(series, alpha=0.01, regression="ct", autolag="BIC", maxlag=6)
    assert result["alpha"] == 0.01
    assert result["regression"] == "ct"
    assert result["autolag"] == "BIC"
    assert result["maxlag"] == 6
    assert "unit root" in result["null_hypothesis"]


def test_run_adf_rejects_invalid_input():
    with pytest.raises(ValueError, match="at least 20"):
        run_adf(pd.Series(np.arange(10, dtype=float)))
    with pytest.raises(ValueError, match="constant"):
        run_adf(pd.Series(np.ones(50)))
    with pytest.raises(ValueError, match="NaN"):
        run_adf(pd.Series([1.0] * 49 + [np.nan]))
    with pytest.raises(ValueError, match="alpha"):
        run_adf(pd.Series(np.random.default_rng(1).normal(size=50)), alpha=1.5)


def test_run_adf_without_automatic_lag_selection():
    from statsmodels.tsa.stattools import adfuller

    series = pd.Series(np.random.default_rng(42).normal(size=100))
    expected = adfuller(series, autolag=None, maxlag=3, result_object=False)
    actual = run_adf(series, autolag=None, maxlag=3)
    assert actual["statistic"] == pytest.approx(expected[0])
    assert actual["p_value"] == pytest.approx(expected[1])
    assert actual["used_lag"] == 3
    assert actual["n_obs"] == expected[3]
