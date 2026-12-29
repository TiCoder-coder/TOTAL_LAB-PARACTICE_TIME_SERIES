import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import pytest

matplotlib.use("Agg")

LAB_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = LAB_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from diagnostics import acf_pacf_table, seasonal_lag_summary
from models import split_train_test
from stationarity import difference_series
from visualization import plot_stl_decomposition, plot_train_test_series


def _sample_monthly_series(n_obs: int = 144) -> pd.Series:
    index = pd.date_range("1949-01-01", periods=n_obs, freq="MS")
    t = np.arange(n_obs, dtype=float)
    values = 100.0 + 2.0 * t + 20.0 * np.sin(2.0 * np.pi * t / 12.0)
    return pd.Series(values, index=index, name="Passengers")


def test_split_train_test_separates_without_overlap() -> None:
    series = _sample_monthly_series(144)
    train, test = split_train_test(series, 0.2)
    assert len(train) == 115
    assert len(test) == 29
    assert train.index[-1] == pd.Timestamp("1958-07-01")
    assert test.index[0] == pd.Timestamp("1958-08-01")
    assert test.index[-1] == pd.Timestamp("1960-12-01")
    assert set(train.index).isdisjoint(set(test.index))


def test_split_train_test_rejects_invalid_ratio() -> None:
    series = _sample_monthly_series(24)
    with pytest.raises(ValueError, match="test_ratio"):
        split_train_test(series, 1.0)


def test_difference_series_regular_and_seasonal_removes_13_points() -> None:
    series = _sample_monthly_series(132)
    diffed = difference_series(series, order=1, seasonal_period=12, seasonal_order=1)
    assert len(diffed) == 119
    assert np.allclose(diffed.to_numpy(), 0.0, atol=1e-10)


def test_seasonal_lag_summary_extracts_cycles() -> None:
    series = _sample_monthly_series(132)
    table = acf_pacf_table(series, nlags=40, alpha=0.05)
    summary = seasonal_lag_summary(table, period=12, n_cycles=3)
    assert list(summary["lag"]) == [12, 24, 36]
    assert list(summary.columns) == [
        "lag",
        "acf",
        "pacf",
        "acf_outside_ci",
        "pacf_outside_ci",
    ]


def test_plot_train_test_series_uses_solid_and_dashed_lines() -> None:
    series = _sample_monthly_series(144)
    train, test = split_train_test(series, 0.2)
    fig = plot_train_test_series(train, test)
    ax = fig.axes[0]
    lines = ax.get_lines()
    assert lines[0].get_linestyle() == "-"
    assert lines[1].get_linestyle() == "--"


def test_plot_stl_decomposition_creates_four_panels() -> None:
    series = _sample_monthly_series(132)
    fig = plot_stl_decomposition(series, period=12)
    assert len(fig.axes) == 4
