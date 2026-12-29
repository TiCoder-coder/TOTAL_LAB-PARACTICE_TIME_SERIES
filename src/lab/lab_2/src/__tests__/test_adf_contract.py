import numpy as np
import pandas as pd
import pytest

from stationarity import run_adf


def test_adf_result_contains_required_contract():
    result = run_adf(pd.Series(np.random.default_rng(42).normal(size=200)))
    assert {"statistic", "p_value", "used_lag", "n_obs", "critical_values"} <= result.keys()
    assert {"1%", "5%", "10%"} == set(result["critical_values"])
    assert result["is_stationary"] == (result["p_value"] < result["alpha"])


def test_adf_rejects_invalid_series():
    with pytest.raises(ValueError, match="at least 20"):
        run_adf(pd.Series(np.arange(10, dtype=float)))
    with pytest.raises(ValueError, match="constant"):
        run_adf(pd.Series(np.ones(50)))
    with pytest.raises(ValueError, match="NaN"):
        run_adf(pd.Series([1.0] * 49 + [np.nan]))
