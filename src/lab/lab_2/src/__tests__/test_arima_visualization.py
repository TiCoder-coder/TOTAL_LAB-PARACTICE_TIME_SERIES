import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.figure import Figure

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from visualization import plot_forecast, plot_residual_diagnostics


def test_plot_residual_diagnostics_returns_two_panel_figure_without_lag_zero():
    index = pd.date_range("2000-01-01", periods=100, freq="MS")
    resid = pd.Series(np.random.default_rng(42).normal(size=100), index=index, name="residual")
    fig = plot_residual_diagnostics(resid, nlags=20, alpha=0.05, skip_first=1, title_suffix="(ARIMA(1,1,1))")
    assert isinstance(fig, Figure)
    assert len(fig.axes) == 2
    acf_x = fig.axes[1].lines[0].get_xdata()
    assert min(acf_x) == 1
    assert max(acf_x) == 20
    plt.close(fig)


def test_plot_forecast_renders_train_test_and_forecast_lines():
    index = pd.date_range("2000-01-01", periods=60, freq="MS")
    train = pd.Series(np.linspace(1.0, 10.0, 48), index=index[:48], name="value")
    test = pd.Series(np.linspace(10.2, 12.5, 12), index=index[48:], name="value")
    forecast = pd.Series(np.linspace(10.0, 11.8, 12), index=index[48:], name="forecast")
    fig = plot_forecast(train, test, forecast, title="Test Forecast Plot")
    assert isinstance(fig, Figure)
    assert len(fig.axes) == 1
    labels = [line.get_label() for line in fig.axes[0].lines]
    assert "Train" in labels
    assert "Test (Actual)" in labels
    assert "Forecast" in labels
    plt.close(fig)
