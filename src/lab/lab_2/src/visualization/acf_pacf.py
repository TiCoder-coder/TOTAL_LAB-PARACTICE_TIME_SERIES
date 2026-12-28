import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure

from .theme import BLUE, CHART_STYLE, NAVY, SKY, finish_axes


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
