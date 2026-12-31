"""Seasonality figures (per-month seasonal plot and month x year heatmap)."""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import pandas as pd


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
