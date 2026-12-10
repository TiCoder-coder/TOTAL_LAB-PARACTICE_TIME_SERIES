"""Reusable Matplotlib visualization primitives for Lab 1 time-series analysis."""

from __future__ import annotations

import sys

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf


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


def plot_acf_pacf_panel(
    series: pd.Series,
    max_lags: int = 40,
    pacf_method: str = "ldb",
    fft: bool = False,
    figsize: tuple[float, float] = (10.0, 7.0),
) -> Figure:
    """Plot 2-panel ACF and PACF up to `max_lags`."""
    clean_series = series.astype(float)
    fig, (ax_acf, ax_pacf) = plt.subplots(2, 1, figsize=figsize)

    plot_acf(clean_series, lags=max_lags, ax=ax_acf, fft=fft)
    ax_acf.set_title(f"ACF — Air Passengers (đến {max_lags} lags)")
    ax_acf.set_xlabel("Lag")
    ax_acf.set_ylabel("ACF")
    ax_acf.grid(alpha=0.25)

    plot_pacf(clean_series, lags=max_lags, ax=ax_pacf, method=pacf_method)
    ax_pacf.set_title(f"PACF — Air Passengers (đến {max_lags} lags, method='{pacf_method}')")
    ax_pacf.set_xlabel("Lag")
    ax_pacf.set_ylabel("PACF")
    ax_pacf.grid(alpha=0.25)

    fig.tight_layout()
    return fig
