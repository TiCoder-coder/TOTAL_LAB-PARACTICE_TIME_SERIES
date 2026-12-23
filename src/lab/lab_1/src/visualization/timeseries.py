"""Time-series line and rolling mean/std figures."""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import pandas as pd


def plot_timeseries(
    clean_df: pd.DataFrame,
    value_col: str = "Passengers",
    figsize: tuple[float, float] = (10.0, 4.0),
) -> Figure:
    """Plot the monthly time series line chart."""
    series = clean_df[value_col].astype(float)

    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(
        series.index,
        series.values,
        color="#1f4e79",
        marker="o",
        markersize=3.0,
        linewidth=1.25,
    )
    ax.set_title("Air Passengers (1949–1960): Số hành khách theo tháng")
    ax.set_xlabel("Thời gian (Tháng)")
    ax.set_ylabel("Passengers")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def plot_full_timeseries_line(
    series: pd.Series,
    figsize: tuple[float, float] = (10.0, 4.0),
) -> Figure:
    clean = series.astype(float)
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(
        clean.index,
        clean.to_numpy(),
        color="#1f4e79",
        marker="o",
        markersize=3.0,
        linewidth=1.25,
    )
    ax.set_title("Air Passengers (1949–1960): toàn bộ chuỗi theo tháng")
    ax.set_xlabel("Thời gian (Tháng)")
    ax.set_ylabel("Passengers")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def plot_rolling_mean_std(
    series: pd.Series,
    window: int = 12,
    min_periods: int | None = None,
    figsize: tuple[float, float] = (10.0, 6.0),
) -> Figure:
    clean = series.astype(float)
    effective_min = min_periods if min_periods is not None else window
    rolling = clean.rolling(window=window, min_periods=effective_min)
    rolling_mean = rolling.mean()
    rolling_std = rolling.std(ddof=1)

    fig, (ax_mean, ax_std) = plt.subplots(2, 1, figsize=figsize, sharex=True)
    ax_mean.plot(clean.index, clean.to_numpy(), color="#9e9e9e", linewidth=1.0, label="Observed")
    ax_mean.plot(rolling_mean.index, rolling_mean.to_numpy(), color="#c55a11", linewidth=1.6, label=f"Rolling mean (w={window})")
    ax_mean.set_ylabel("Mean")
    ax_mean.set_title(f"Rolling mean và rolling std (window={window})")
    ax_mean.grid(alpha=0.25)
    ax_mean.legend(loc="upper left", fontsize=8)

    ax_std.plot(rolling_std.index, rolling_std.to_numpy(), color="#2e75b6", linewidth=1.6, label=f"Rolling std (w={window})")
    ax_std.set_ylabel("Std")
    ax_std.set_xlabel("Thời gian (Tháng)")
    ax_std.grid(alpha=0.25)
    ax_std.legend(loc="upper left", fontsize=8)

    fig.tight_layout()
    return fig
