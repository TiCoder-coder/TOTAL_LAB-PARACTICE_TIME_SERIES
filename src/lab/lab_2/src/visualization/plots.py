import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.figure import Figure

from .theme import BLUE, CHART_STYLE, NAVY, SKY, finish_axes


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
