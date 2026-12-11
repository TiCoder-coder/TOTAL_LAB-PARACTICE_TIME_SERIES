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
    figsize: tuple[float, float] = (10.0, 5.0),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(original.index, original.to_numpy(), color="#1f4e79", linewidth=1.2, label="Ground truth")
    ax.plot(corrupted.index, corrupted.to_numpy(), color="#7f7f7f", linewidth=0.7, linestyle=":", label="Corrupted")
    masked_index = mask[mask].index
    ax.scatter(masked_index, forward_fill.reindex(masked_index).to_numpy(), marker="s", s=30, color="#c55a11", label="Forward-fill")
    ax.scatter(masked_index, interpolated.reindex(masked_index).to_numpy(), marker="o", s=30, color="#548235", label="Interpolation")
    ax.set(title="Imputation at masked positions", xlabel="Thời gian (Tháng)", ylabel="Passengers")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper left", fontsize=8)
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


def plot_seasonal_by_month(
    series: pd.Series,
    figsize: tuple[float, float] = (10.0, 5.0),
) -> Figure:
    clean = series.astype(float)
    frame = pd.DataFrame({"value": clean.to_numpy(), "year": clean.index.year, "month": clean.index.month})
    fig, ax = plt.subplots(figsize=figsize)
    for year, group in frame.groupby("year"):
        ordered = group.sort_values("month")
        ax.plot(ordered["month"], ordered["value"], marker="o", markersize=3.0, linewidth=1.1, label=str(year))
    ax.set_title("Seasonal plot theo tháng (mỗi đường là một năm)")
    ax.set_xlabel("Tháng")
    ax.set_ylabel("Passengers")
    ax.set_xticks(range(1, 13))
    ax.grid(alpha=0.25)
    ax.legend(title="Year", loc="upper left", fontsize=7, ncol=2)
    fig.tight_layout()
    return fig


def plot_seasonality_heatmap(
    series: pd.Series,
    cmap: str = "YlOrRd",
    figsize: tuple[float, float] = (10.0, 5.5),
) -> Figure:
    clean = series.astype(float)
    frame = pd.DataFrame({"value": clean.to_numpy(), "year": clean.index.year, "month": clean.index.month})
    pivot = frame.pivot_table(index="year", columns="month", values="value", aggfunc="mean")

    fig, ax = plt.subplots(figsize=figsize)
    image = ax.imshow(pivot.to_numpy(), aspect="auto", cmap=cmap)
    ax.set_xticks(range(pivot.shape[1]))
    ax.set_xticklabels([str(month) for month in pivot.columns])
    ax.set_yticks(range(pivot.shape[0]))
    ax.set_yticklabels([str(year) for year in pivot.index])
    ax.set_title("Heatmap seasonality (month × year)")
    ax.set_xlabel("Tháng")
    ax.set_ylabel("Năm")
    fig.colorbar(image, ax=ax, label="Passengers")
    fig.tight_layout()
    return fig
