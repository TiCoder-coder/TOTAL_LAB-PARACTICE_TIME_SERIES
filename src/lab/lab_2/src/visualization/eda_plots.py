import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.figure import Figure

from .theme import BLUE, CHART_STYLE, NAVY, SKY, finish_axes


def plot_adf_residual_acf(correlations: pd.DataFrame, seasonal_period: int) -> Figure:
    groups = list(correlations.groupby("d"))
    with plt.rc_context(CHART_STYLE):
        fig, axes = plt.subplots(
            len(groups), 1, figsize=(10, 2.7 * len(groups)),
            sharex=True, squeeze=False, layout="constrained",
        )
        for ax, (order, rows) in zip(axes.flat, groups):
            values = rows.loc[rows["lag"] > 0]
            ax.vlines(values["lag"], 0, values["acf"], color=BLUE)
            ax.axhline(0, color=NAVY, linewidth=0.8)
            for lag in (seasonal_period, 2 * seasonal_period):
                ax.axvline(lag, color=SKY, linestyle="--", linewidth=1.2)
            finish_axes(ax, f"Phần dư hồi quy ADF · d={order}", "ACF")
            ax.set_ylim(-1, 1)
        axes[-1, 0].set_xlabel("Độ trễ (tháng)")
        return fig


def plot_differenced_comparison(series_by_d: pd.DataFrame) -> Figure:
    with plt.rc_context(CHART_STYLE):
        fig, axes = plt.subplots(
            len(series_by_d.columns), 1, figsize=(11, 2.6 * len(series_by_d.columns)),
            sharex=True, sharey=True, squeeze=False, layout="constrained",
        )
        for ax, (order, series) in zip(axes.flat, series_by_d.items()):
            ax.plot(series.index, series.to_numpy(), color=BLUE, linewidth=1)
            finish_axes(ax, f"Sai phân thường · d={order}", "Giá trị")
        axes[-1, 0].set_xlabel("Tháng")
        axes[-1, 0].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        return fig


def plot_series(
    series: pd.Series,
    title: str = "Monthly Retail Sales (Dataset 1)",
    figsize: tuple[float, float] = (11.0, 4.5),
) -> Figure:
    with plt.rc_context(CHART_STYLE):
        fig, ax = plt.subplots(figsize=figsize, layout="constrained")
        ax.fill_between(series.index, series.to_numpy(), color=SKY, alpha=0.16)
        ax.plot(series.index, series.to_numpy(), linewidth=1.9, color=BLUE)
        finish_axes(ax, title, "Value")
        ax.set_xlabel("Date")
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        return fig


def plot_rolling_statistics(
    series: pd.Series,
    window: int,
    figsize: tuple[float, float] = (11.0, 4.5),
) -> Figure:
    with plt.rc_context(CHART_STYLE):
        fig, axes = plt.subplots(
            2, 1, figsize=(figsize[0], figsize[1] * 1.45),
            sharex=True, layout="constrained",
            gridspec_kw={"height_ratios": [2, 1]},
        )
        rolling_mean = series.rolling(window).mean()
        rolling_std = series.rolling(window).std()
        axes[0].plot(series.index, series, linewidth=1, color=SKY, label="Original")
        axes[0].plot(series.index, rolling_mean, linewidth=2.2, color=NAVY, label=f"Rolling mean (w={window})")
        finish_axes(axes[0], "Trend and local variability", "Value")
        axes[0].legend(loc="upper left", ncol=2)
        axes[1].fill_between(series.index, rolling_std, color=SKY, alpha=0.25)
        axes[1].plot(series.index, rolling_std, color=BLUE, linewidth=1.8, label=f"Rolling std (w={window})")
        finish_axes(axes[1], "", "Standard deviation")
        axes[1].legend(loc="upper left")
        axes[1].set_xlabel("Date")
        axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        return fig


def plot_monthly_profile(
    profile: pd.DataFrame,
    figsize: tuple[float, float] = (9.0, 4.0),
) -> Figure:
    with plt.rc_context(CHART_STYLE):
        fig, ax = plt.subplots(figsize=figsize, layout="constrained")
        values = profile["mean"].to_numpy()
        span = np.ptp(values)
        intensity = (values - values.min()) / span if span else np.zeros(len(values))
        colors = plt.colormaps["Blues"](0.35 + intensity * 0.5)
        bars = ax.bar(profile.index, values, color=colors, width=0.7, edgecolor="white")
        ax.bar_label(bars, fmt="%.2f", padding=5, color=NAVY, fontsize=9)
        finish_axes(ax, "Monthly mean across years", "Mean value")
        ax.set_xlabel("Month")
        ax.set_xticks(profile.index)
        ax.set_ylim(0, values.max() * 1.18)
        return fig


def plot_acf_pacf(
    table: pd.DataFrame,
    nlags: int,
    figsize: tuple[float, float] = (11.0, 4.5),
    label: str = "",
) -> Figure:
    shown = table[table["lag"].between(1, nlags)]
    with plt.rc_context(CHART_STYLE):
        fig, axes = plt.subplots(1, 2, figsize=figsize, sharey=True, layout="constrained")
        for ax, column, title in zip(axes, ("acf", "pacf"), ("ACF", "PACF")):
            ax.fill_between(shown["lag"], -shown["threshold"], shown["threshold"], color=SKY, alpha=0.25, label="Confidence band")
            ax.vlines(shown["lag"], 0, shown[column], color=BLUE, linewidth=1.8)
            ax.plot(shown["lag"], shown[column], "o", color=NAVY, markersize=3.5)
            ax.axhline(0, color=NAVY, linewidth=0.8)
            finish_axes(ax, f"{title} {label}".strip(), "Correlation" if column == "acf" else "")
            ax.set_xlabel("Lag")
            ax.legend(loc="upper right")
        return fig
