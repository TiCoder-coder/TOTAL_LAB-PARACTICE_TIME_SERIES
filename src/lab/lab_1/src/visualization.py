"""Reusable Matplotlib visualization primitives for Lab 1 time-series analysis."""

from __future__ import annotations

import sys

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.stattools import acf, pacf
from typing import Any


def plot_univariate_distribution(
    df: pd.DataFrame,
    col: str = "#Passengers",
    figsize: tuple[float, float] = (10.5, 4.2),
) -> Figure:
    """Plot 2-panel univariate distribution (Histogram + KDE with Mean/Median, and Boxplot)."""
    values = pd.to_numeric(df[col], errors="coerce").dropna().astype(float)
    mean_val = float(values.mean())
    median_val = float(values.median())

    fig, (ax_hist, ax_box) = plt.subplots(
        1, 2, figsize=figsize, gridspec_kw={"width_ratios": [1.6, 1.0]}
    )

    ax_hist.hist(
        values,
        bins=14,
        density=True,
        color="#5dade2",
        edgecolor="#1b4f72",
        alpha=0.55,
        label="Tần suất chuẩn hóa (Histogram)",
    )
    grid = np.linspace(float(values.min()) - 25.0, float(values.max()) + 25.0, 200)
    kde = gaussian_kde(values.to_numpy())
    ax_hist.plot(grid, kde(grid), color="#1b4f72", linewidth=2.0, label="Ước lượng mật độ (KDE)")
    ax_hist.axvline(
        mean_val,
        color="#c0392b",
        linestyle="--",
        linewidth=1.6,
        label=f"Trung bình ({mean_val:.2f})",
    )
    ax_hist.axvline(
        median_val,
        color="#1e8449",
        linestyle="-.",
        linewidth=1.6,
        label=f"Trung vị ({median_val:.2f})",
    )
    ax_hist.set_title("Phân phối đơn biến của số lượng hành khách (Histogram & KDE)")
    ax_hist.set_xlabel("Số lượng hành khách (nghìn lượt)")
    ax_hist.set_ylabel("Mật độ xác suất")
    ax_hist.grid(alpha=0.25)
    ax_hist.legend(loc="upper right", fontsize=8.3)

    ax_box.boxplot(
        values,
        orientation="horizontal",
        widths=0.45,
        patch_artist=True,
        boxprops={"facecolor": "#aed6f1", "edgecolor": "#1b4f72", "linewidth": 1.3},
        medianprops={"color": "#1e8449", "linewidth": 2.0},
        whiskerprops={"color": "#1b4f72", "linewidth": 1.2},
        capprops={"color": "#1b4f72", "linewidth": 1.2},
    )
    ax_box.scatter([mean_val], [1], color="#c0392b", zorder=5, s=42, label="Trung bình")
    ax_box.set_title("Biểu đồ hộp (Boxplot) kiểm tra độ trải & ngoại lệ IQR")
    ax_box.set_xlabel("Số lượng hành khách (nghìn lượt)")
    ax_box.set_yticks([1])
    ax_box.set_yticklabels(["Passengers"])
    ax_box.grid(axis="x", alpha=0.25)
    ax_box.legend(loc="upper right", fontsize=8.3)

    fig.tight_layout()
    return fig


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
    figsize: tuple[float, float] = (10.8, 7.6),
) -> Figure:
    """Plot 2-panel ACF and PACF up to `max_lags` with explicit 95% white-noise confidence band."""
    clean_series = series.astype(float)
    n_obs = len(clean_series)
    bound = 1.96 / float(np.sqrt(n_obs))

    acf_vals = acf(clean_series, nlags=max_lags, fft=fft)
    pacf_vals = pacf(clean_series, nlags=max_lags, method=pacf_method)
    lags = np.arange(1, max_lags + 1, dtype=int)

    fig, (ax_acf, ax_pacf) = plt.subplots(2, 1, figsize=figsize, sharex=True)

    def _draw_panel(
        ax: Any,
        values: np.ndarray,
        title: str,
        ylabel: str,
        mark_seasonal_peaks: bool,
    ) -> None:
        lag_values = values[1:]
        sig_mask = np.abs(lag_values) > bound

        ax.axhspan(
            -bound,
            bound,
            color="#e74c3c",
            alpha=0.10,
            label=f"Vùng không ý nghĩa 95% (±{bound:.4f})",
        )
        ax.axhline(bound, color="#c0392b", linestyle="--", linewidth=1.2)
        ax.axhline(-bound, color="#c0392b", linestyle="--", linewidth=1.2)
        ax.axhline(0.0, color="#2c3e50", linewidth=0.9)

        for k in (12, 24, 36):
            if k <= max_lags:
                ax.axvline(
                    k,
                    color="#d35400",
                    linestyle=":",
                    linewidth=1.15,
                    alpha=0.75,
                    label="Chu kỳ mùa vụ (12, 24, 36 tháng)" if k == 12 else None,
                )

        if np.any(~sig_mask):
            ax.vlines(
                lags[~sig_mask],
                0.0,
                lag_values[~sig_mask],
                color="#95a5a6",
                linewidth=1.5,
            )
            ax.scatter(
                lags[~sig_mask],
                lag_values[~sig_mask],
                color="#95a5a6",
                s=26,
                zorder=3,
                label="Nằm trong ngưỡng 95%",
            )

        if np.any(sig_mask):
            ax.vlines(
                lags[sig_mask],
                0.0,
                lag_values[sig_mask],
                color="#1f4e79",
                linewidth=1.9,
            )
            ax.scatter(
                lags[sig_mask],
                lag_values[sig_mask],
                color="#1f4e79",
                s=34,
                zorder=4,
                label="Vượt ngưỡng tin cậy 95% (có ý nghĩa)",
            )

        ax.scatter(
            [1, 2],
            [lag_values[0], lag_values[1]],
            color="#117864",
            s=52,
            zorder=5,
            label="Độ trễ trọng tâm (Lag 1 & Lag 2)",
        )

        if mark_seasonal_peaks:
            ax.annotate(
                f"Lag 1 ({lag_values[0]:.3f})",
                xy=(1, lag_values[0]),
                xytext=(2.2, min(1.03, lag_values[0] + 0.03)),
                fontsize=8.3,
                fontweight="bold",
                color="#117864",
            )
            ax.annotate(
                f"Lag 2 ({lag_values[1]:.3f})",
                xy=(2, lag_values[1]),
                xytext=(3.2, lag_values[1] - 0.05),
                fontsize=8.3,
                fontweight="bold",
                color="#117864",
            )
            for k in (12, 24, 36):
                if k <= max_lags:
                    v = lag_values[k - 1]
                    ax.annotate(
                        f"Lag {k} ({v:.3f})",
                        xy=(k, v),
                        xytext=(k + 0.5, v + 0.045),
                        fontsize=8.0,
                        color="#a04000",
                    )
        else:
            ax.annotate(
                f"Lag 1 ({lag_values[0]:.3f})",
                xy=(1, lag_values[0]),
                xytext=(2.3, lag_values[0] - 0.03),
                fontsize=8.3,
                fontweight="bold",
                color="#117864",
            )
            ax.annotate(
                f"Lag 2 ({lag_values[1]:.3f})",
                xy=(2, lag_values[1]),
                xytext=(3.2, lag_values[1] - 0.06),
                fontsize=8.3,
                fontweight="bold",
                color="#117864",
            )

        ax.set_title(title, fontsize=10.8, fontweight="bold")
        ax.set_ylabel(ylabel)
        ax.set_xlim(0, max_lags + 1)
        ax.set_xticks(np.arange(0, max_lags + 1, 2))
        ax.grid(alpha=0.25)
        ax.legend(loc="upper right", fontsize=8.0, frameon=True)

    _draw_panel(
        ax_acf,
        acf_vals,
        f"Hàm tự tương quan (ACF) — Air Passengers (1 đến {max_lags} độ trễ)",
        "Hệ số tự tương quan (ACF)",
        mark_seasonal_peaks=True,
    )
    ax_acf.set_ylim(-0.25, 1.12)

    _draw_panel(
        ax_pacf,
        pacf_vals,
        f"Hàm tự tương quan riêng phần (PACF) — Air Passengers (1 đến {max_lags} độ trễ)",
        "Hệ số tương quan riêng phần (PACF)",
        mark_seasonal_peaks=False,
    )
    ax_pacf.set_ylim(-0.68, 1.12)
    ax_pacf.set_xlabel("Độ trễ (Lag — số tháng)")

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
