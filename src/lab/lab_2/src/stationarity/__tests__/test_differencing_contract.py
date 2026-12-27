import numpy as np
import pandas as pd
import pytest

from stationarity import difference_series, select_differencing_order


def test_difference_series_removes_one_initial_observation():
    series = pd.Series(np.arange(20, dtype=float), name="value")
    result = difference_series(series, order=1)
    assert len(result) == 19
    assert result.name == "value"
    assert result.iloc[0] == 1.0


def test_difference_series_supports_seasonal_difference():
    series = pd.Series(np.arange(36, dtype=float), name="value")
    result = difference_series(series, order=1, seasonal_period=12, seasonal_order=1)
    assert len(result) == 23
    assert result.index[0] == 13


def test_difference_series_rejects_invalid_order():
    with pytest.raises(ValueError, match="order"):
        difference_series(pd.Series([1.0, 2.0]), order=-1)
    with pytest.raises(ValueError, match="seasonal_period"):
        difference_series(pd.Series(range(20), dtype=float), order=0, seasonal_order=1)


def test_select_differencing_order_returns_table_and_first_stationary_order():
    rng = np.random.default_rng(42)
    series = pd.Series(np.cumsum(rng.normal(size=300)))
    order, table = select_differencing_order(series, 0.05, 2, "c", "AIC", None)
    assert order == 1
    assert list(table.columns) == ["d", "n_obs", "statistic", "p_value", "is_stationary"]
    assert table["d"].tolist() == [0, 1, 2]
