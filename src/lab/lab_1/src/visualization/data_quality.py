"""Figures for missing values, imputation, rolling statistics, and outlier handling."""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import pandas as pd


def plot_original_and_missing(
    original: pd.Series,
    corrupted: pd.Series,
    figsize: tuple[float, float] = (10.0, 4.5),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(original.index, original.to_numpy(), color="#1f4e79", linewidth=1.2, label="Original")
    ax.plot(
        corrupted.index,
        corrupted.to_numpy(),
        color="#c55a11",
        linewidth=1.0,
        marker=".",
        markersize=4,
        label="Simulated missing",
    )
    missing = corrupted[corrupted.isna()]
    ax.scatter(
        missing.index,
        original.reindex(missing.index).to_numpy(),
        marker="x",
        s=45,
        color="#c00000",
        label=f"Missing ({len(missing)})",
    )
    ax.set(title="Original series and simulated missing positions", xlabel="Thời gian (Tháng)", ylabel="Passengers")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper left")
    fig.tight_layout()
    return fig


def plot_imputation_comparison(
    original: pd.Series,
    corrupted: pd.Series,
    forward_fill: pd.Series,
    interpolated: pd.Series,
    mask: pd.Series,
    figsize: tuple[float, float] = (10.5, 5.0),
) -> Figure:
    """Plot full original (faded), forward-fill, and interpolated series with imputed markers."""
    del corrupted
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(
        original.index,
        original.to_numpy(),
        color="#1f4e79",
        linewidth=2.0,
        alpha=0.30,
        zorder=2,
        label="Original (Ground truth)",
    )
    ax.plot(
        interpolated.index,
        interpolated.to_numpy(),
        color="#2e7d32",
        linewidth=1.5,
        linestyle="-",
        alpha=0.90,
        zorder=3,
        label="Interpolation",
    )
    ax.plot(
        forward_fill.index,
        forward_fill.to_numpy(),
        color="#d95f02",
        linewidth=1.5,
        linestyle="--",
        alpha=0.90,
        zorder=4,
        label="Forward-fill",
    )
    masked_index = mask[mask].index
    ax.scatter(
        masked_index,
        interpolated.reindex(masked_index).to_numpy(),
        marker="o",
        s=32,
        color="#2e7d32",
        zorder=5,
    )
    ax.scatter(
        masked_index,
        forward_fill.reindex(masked_index).to_numpy(),
        marker="s",
        s=28,
        color="#d95f02",
        zorder=6,
    )
    ax.set(
        title="Imputation comparison across full series (Original vs Forward-fill vs Interpolation)",
        xlabel="Thời gian (Tháng)",
        ylabel="Passengers",
    )
    ax.grid(alpha=0.25)
    ax.legend(loc="upper left", fontsize=8.5)
    fig.tight_layout()
    return fig


def plot_imputation_errors(
    metrics: pd.DataFrame,
    figsize: tuple[float, float] = (8.0, 4.0),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    metric_names = ["mae", "rmse"]
    width = 0.35
    positions = range(len(metrics))
    for offset, metric in enumerate(metric_names):
        values = metrics[metric].to_numpy()
        ax.bar([p + (offset - 0.5) * width for p in positions], values, width=width, label=metric.upper())
    ax.set_xticks(list(positions))
    ax.set_xticklabels(metrics.index.tolist())
    ax.set(title="Imputation error comparison", ylabel="Error (Passengers)")
    ax.grid(alpha=0.25, axis="y")
    ax.legend(loc="upper right")
    fig.tight_layout()
    return fig


def plot_rolling_statistics(
    table: pd.DataFrame,
    window: int,
    figsize: tuple[float, float] = (10.0, 6.5),
) -> Figure:
    fig, axes = plt.subplots(3, 1, figsize=figsize, sharex=True)
    axes[0].plot(table.index, table["observed"].to_numpy(), color="#1f4e79", linewidth=1.0, label="Observed")
    axes[0].plot(table.index, table["rolling_mean"].to_numpy(), color="#c55a11", linewidth=1.4, label=f"Rolling mean (w={window})")
    axes[0].set_ylabel("Value")
    axes[0].legend(loc="upper left", fontsize=8)
    axes[1].plot(table.index, table["rolling_variance"].to_numpy(), color="#548235", linewidth=1.4)
    axes[1].set_ylabel("Variance")
    axes[2].plot(table.index, table["rolling_std"].to_numpy(), color="#2e75b6", linewidth=1.4)
    axes[2].set_ylabel("Std")
    axes[2].set_xlabel("Thời gian (Tháng)")
    for ax in axes:
        ax.grid(alpha=0.25)
    fig.suptitle(f"Rolling statistics (window={window})")
    fig.tight_layout()
    return fig


def plot_outlier_detection(
    observed: pd.Series,
    flags: dict[str, pd.Series],
    injected: pd.Series | None = None,
    figsize: tuple[float, float] = (10.0, 5.0),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(observed.index, observed.to_numpy(), color="#1f4e79", linewidth=1.0, label="Observed")
    styles = {"rolling": ("s", "#c55a11"), "zscore": ("o", "#548235"), "iqr": ("^", "#7f3fbf")}
    for name, flag in flags.items():
        marker, color = styles.get(name, ("x", "black"))
        positions = flag[flag].index
        ax.scatter(positions, observed.reindex(positions).to_numpy(), marker=marker, s=34, color=color, label=f"{name} candidates")
    if injected is not None and injected.any():
        ax.scatter(
            injected[injected].index,
            observed.reindex(injected[injected].index).to_numpy(),
            marker="*",
            s=140,
            facecolors="none",
            edgecolors="#c00000",
            linewidths=1.4,
            label="Injected anomaly",
        )
    ax.set(title="Outlier candidate detection", xlabel="Thời gian (Tháng)", ylabel="Passengers")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    return fig


def plot_before_after_treatment(
    original: pd.Series,
    corrupted: pd.Series,
    treated: pd.Series,
    changed_index: pd.Index,
    figsize: tuple[float, float] = (10.0, 5.0),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(original.index, original.to_numpy(), color="#1f4e79", linewidth=1.1, label="Original")
    ax.plot(corrupted.index, corrupted.to_numpy(), color="#c55a11", linewidth=1.0, label="With injected anomalies")
    ax.plot(treated.index, treated.to_numpy(), color="#548235", linewidth=1.3, linestyle="--", label="Treated")
    ax.scatter(changed_index, corrupted.reindex(changed_index).to_numpy(), marker="x", s=45, color="#c00000", label="Treated positions")
    ax.set(title="Before and after outlier treatment", xlabel="Thời gian (Tháng)", ylabel="Passengers")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    return fig
