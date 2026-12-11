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
from typing import Any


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


def plot_white_noise_series(
    series: pd.Series,
    figsize: tuple[float, float] = (10.0, 4.0),
) -> Figure:
    fig, (ax_series, ax_hist) = plt.subplots(
        1, 2, figsize=figsize, gridspec_kw={"width_ratios": [3, 1]}
    )
    ax_series.plot(series.to_numpy(), color="#1f4e79", linewidth=0.7)
    ax_series.axhline(0, color="black", linewidth=0.8)
    ax_series.set(title="Chuỗi white noise", xlabel="t", ylabel="Giá trị")
    ax_hist.hist(series.to_numpy(), bins=30, color="#1f4e79", edgecolor="white")
    ax_hist.set(title="Phân bố giá trị", xlabel="Giá trị", ylabel="Số điểm")
    fig.tight_layout()
    return fig


def _draw_acf_with_bound(ax, table: pd.DataFrame, bound: float, title: str) -> None:
    lags = table.loc[table["lag"] > 0, "lag"]
    values = table.loc[table["lag"] > 0, "ACF"]
    ax.vlines(lags, 0, values, color="#1f4e79", linewidth=1.8)
    ax.plot(lags, values, "o", color="#1f4e79", markersize=3.5)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axhline(bound, color="red", linestyle="--", linewidth=1, label=f"Ngưỡng 95%: ±{bound:.3f}")
    ax.axhline(-bound, color="red", linestyle="--", linewidth=1)
    ax.set(title=title, xlabel="Lag", ylabel="ACF")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right")


def plot_acf_with_bound(
    table: pd.DataFrame,
    bound: float,
    title: str,
    figsize: tuple[float, float] = (10.0, 4.0),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    _draw_acf_with_bound(ax, table, bound, title)
    fig.tight_layout()
    return fig


def plot_acf_comparison(
    panels: list[tuple[pd.DataFrame, float, str]],
    figsize: tuple[float, float] = (14.0, 4.5),
) -> Figure:
    fig, axes = plt.subplots(1, len(panels), figsize=figsize, sharey=True, squeeze=False)
    for ax, (table, bound, title) in zip(axes[0], panels):
        _draw_acf_with_bound(ax, table, bound, title)
    fig.tight_layout()
    return fig


def plot_decomposition_components(
    result: Any,
    title: str,
    baseline: float = 0.0,
    ylabel_observed: str = "Observed",
    figsize: tuple[float, float] = (10.0, 8.5),
) -> Figure:
    fig, axes = plt.subplots(4, 1, figsize=figsize, sharex=True)
    components = [
        (result.observed, ylabel_observed, "#1f4e79", None),
        (result.trend, "Trend", "#c55a11", None),
        (result.seasonal, "Seasonal", "#2e75b6", baseline),
        (result.resid, "Residual", "#548235", baseline),
    ]
    for ax, (values, label, color, ref_line) in zip(axes, components):
        series = values.astype(float)
        if label == "Residual":
            ax.vlines(series.index, ref_line, series.to_numpy(), color=color, linewidth=1.1, alpha=0.85)
            ax.plot(series.index, series.to_numpy(), "o", color=color, markersize=2.5)
        else:
            ax.plot(series.index, series.to_numpy(), color=color, linewidth=1.35)
        if ref_line is not None:
            ax.axhline(ref_line, color="black", linestyle="--", linewidth=0.8)
        ax.set_ylabel(label)
        ax.grid(alpha=0.25)

    axes[0].set_title(title)
    axes[-1].set_xlabel("Thời gian (Tháng)")
    fig.tight_layout()
    return fig


def plot_residual_diagnostics(
    panels: list[tuple[pd.Series, pd.DataFrame, float, str, float]],
    figsize: tuple[float, float] = (12.0, 7.5),
) -> Figure:
    fig, axes = plt.subplots(len(panels), 2, figsize=figsize, squeeze=False)
    for row_idx, (resid_series, acf_table, bound, label, baseline) in enumerate(panels):
        ax_ts = axes[row_idx, 0]
        clean = resid_series.dropna().astype(float)
        ax_ts.vlines(clean.index, baseline, clean.to_numpy(), color="#1f4e79", linewidth=1.0, alpha=0.8)
        ax_ts.plot(clean.index, clean.to_numpy(), "o", color="#1f4e79", markersize=2.3)
        ax_ts.axhline(baseline, color="black", linestyle="--", linewidth=0.8)
        ax_ts.set_title(f"{label} — Residual theo thời gian")
        ax_ts.set_ylabel("Residual")
        ax_ts.grid(alpha=0.25)

        ax_acf = axes[row_idx, 1]
        _draw_acf_with_bound(ax_acf, acf_table, bound, f"{label} — ACF phần dư")

    axes[-1, 0].set_xlabel("Thời gian (Tháng)")
    fig.tight_layout()
    return fig
