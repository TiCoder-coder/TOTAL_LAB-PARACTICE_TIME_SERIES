"""Decomposition component and residual diagnostic figures."""

from __future__ import annotations

from typing import Any

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import pandas as pd

from .acf import _draw_acf_with_bound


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
