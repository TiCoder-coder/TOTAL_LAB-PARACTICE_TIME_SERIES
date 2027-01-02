import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from diagnostics import acf_pacf_table, find_cutoff_lag
from stationarity import differencing_checks
from visualization import plot_acf_pacf


def simulate(phi: float, theta: float, size: int = 3000) -> pd.Series:
    noise = np.random.default_rng(42).normal(size=size)
    values = np.zeros(size)
    for index in range(1, size):
        values[index] = phi * values[index - 1] + noise[index] + theta * noise[index - 1]
    return pd.Series(values)


@pytest.mark.parametrize("flags,expected", [([], 0), ([False, True], 0), ([True, False, True], 1), ([True, True], 2)])
def test_find_cutoff_lag(flags, expected):
    assert find_cutoff_lag(flags) == expected


def test_table_shape_and_threshold():
    table = acf_pacf_table(simulate(0.0, 0.0), 20, 0.05)
    assert list(table["lag"]) == list(range(1, 21))
    assert table["threshold"].iloc[0] == pytest.approx(1.959964 / np.sqrt(3000), rel=1e-5)


def test_ar1_pacf_cuts_after_lag_one():
    table = acf_pacf_table(simulate(0.7, 0.0), 20, 0.01)
    assert find_cutoff_lag(table["pacf_outside_ci"]) == 1


def test_ma1_acf_cuts_after_lag_one():
    table = acf_pacf_table(simulate(0.0, 0.7), 20, 0.01)
    assert find_cutoff_lag(table["acf_outside_ci"]) == 1


@pytest.mark.parametrize("series,nlags", [(pd.Series([1.0, np.nan, 2.0, 3.0]), 1), (pd.Series(np.ones(20)), 2), (pd.Series(np.arange(20.0)), 10)])
def test_invalid_input_raises(series, nlags):
    with pytest.raises(ValueError):
        acf_pacf_table(series, nlags, 0.05)


def test_differencing_checks_compares_orders():
    walk = simulate(0.0, 0.0, 300).cumsum()
    result = differencing_checks(walk, [0, 1, 2], "c")
    assert list(result["d"]) == [0, 1, 2]
    assert result.loc[0, "kpss_statistic"] > result.loc[0, "kpss_critical_5pct"]
    assert result.loc[1, "kpss_statistic"] < result.loc[1, "kpss_critical_5pct"]
    assert result.loc[2, "acf_lag1"] == pytest.approx(-0.5, abs=0.1)
    assert result["std"].idxmin() == 1


def test_plot_acf_pacf_omits_lag_zero():
    figure = plot_acf_pacf(acf_pacf_table(simulate(0.5, 0.0), 20, 0.05), 20)
    assert len(figure.axes) == 2
    for axis in figure.axes:
        assert min(axis.lines[0].get_xdata()) == 1
    plt.close(figure)
