import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure


def plot_series(
    series: pd.Series,
    title: str = "Monthly Retail Sales (Dataset 1)",
    figsize: tuple[float, float] = (11.0, 4.5),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(series.index, series.to_numpy(), linewidth=1.6, color="#1f4e79")
    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel("Value")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    return fig


def plot_rolling_statistics(
    series: pd.Series,
    window: int,
    figsize: tuple[float, float] = (11.0, 4.5),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    rolling_mean = series.rolling(window).mean()
    rolling_std = series.rolling(window).std()
    ax.plot(series.index, series.to_numpy(), linewidth=1.0, alpha=0.55, color="#8ba9c5", label="Original")
    ax.plot(rolling_mean.index, rolling_mean.to_numpy(), linewidth=2.0, color="#1f4e79", label=f"Rolling mean (w={window})")
    ax.plot(rolling_std.index, rolling_std.to_numpy(), linewidth=1.8, color="#c0504d", label=f"Rolling std (w={window})")
    ax.set_title("Rolling Mean and Standard Deviation")
    ax.set_xlabel("Date")
    ax.set_ylabel("Value")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    return fig


def plot_monthly_profile(
    profile: pd.DataFrame,
    figsize: tuple[float, float] = (9.0, 4.0),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.bar(profile.index, profile["mean"], color="#1f4e79", alpha=0.85)
    ax.set_title("Monthly Mean Across Years (Seasonality Check)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Mean value")
    ax.set_xticks(range(1, 13))
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    return fig
