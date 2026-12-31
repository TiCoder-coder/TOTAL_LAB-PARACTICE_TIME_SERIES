"""Unit tests for Matplotlib figure builders in `src/visualization.py`."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402
from visualization import (  # noqa: E402
    plot_acf_pacf_panel,
    plot_full_timeseries_line,
    plot_rolling_mean_std,
    plot_seasonal_by_month,
    plot_seasonality_heatmap,
    plot_timeseries,
    plot_univariate_distribution,
)


def test_visualization_builders_return_valid_figures() -> None:
    cfg = load_config()
    raw_df, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)

    fig_uni = plot_univariate_distribution(raw_df, col="#Passengers")
    assert len(fig_uni.axes) == 2
    plt.close(fig_uni)

    fig_ts = plot_timeseries(clean_df)
    assert len(fig_ts.axes) == 1
    assert "Air Passengers" in fig_ts.axes[0].get_title()
    plt.close(fig_ts)

    fig_acf = plot_acf_pacf_panel(clean_df["Passengers"], max_lags=40, pacf_method="ldb")
    assert len(fig_acf.axes) == 2
    plt.close(fig_acf)


def test_exercise_5_visualization_builders() -> None:
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    series = clean_df["Passengers"].astype(float)
    window = cfg["visualization"]["rolling_window"]

    fig_line = plot_full_timeseries_line(series)
    assert len(fig_line.axes) == 1
    assert len(fig_line.axes[0].lines[0].get_xdata()) == len(series)
    plt.close(fig_line)

    fig_rolling = plot_rolling_mean_std(series, window=window)
    assert len(fig_rolling.axes) == 2
    mean_line = fig_rolling.axes[0].lines[1].get_ydata()
    assert sum(value != value for value in mean_line[: window - 1]) == window - 1
    plt.close(fig_rolling)

    fig_seasonal = plot_seasonal_by_month(series)
    assert len(fig_seasonal.axes[0].lines) == series.index.year.nunique()
    plt.close(fig_seasonal)

    fig_heatmap = plot_seasonality_heatmap(series, cmap=cfg["visualization"]["heatmap_cmap"])
    assert len(fig_heatmap.axes) == 2
    image = fig_heatmap.axes[0].images[0]
    assert image.get_array().shape == (series.index.year.nunique(), 12)
    plt.close(fig_heatmap)
