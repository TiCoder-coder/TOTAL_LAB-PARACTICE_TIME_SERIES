from __future__ import annotations

from functools import wraps
from typing import Any, Callable

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

PALETTE = {
    "blue_main": "#0F4D92",
    "blue_secondary": "#3775BA",
    "green_1": "#DDF3DE",
    "green_2": "#AADCA9",
    "green_3": "#8BCF8B",
    "red_1": "#F6CFCB",
    "red_2": "#E9A6A1",
    "red_strong": "#B64342",
    "neutral": "#CFCECE",
    "neutral_dark": "#767676",
    "neutral_darker": "#4D4D4D",
    "neutral_darkest": "#272727",
    "highlight": "#FFD700",
    "teal": "#42949E",
    "violet": "#9A4D8E",
}

TEXT_PRIMARY = "#000000"
TEXT_SECONDARY = PALETTE["neutral_darker"]
GUIDE = PALETTE["neutral"]

PUBLICATION_RC: dict[str, Any] = {
    "font.family": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 16,
    "axes.linewidth": 2.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 18,
    "axes.labelsize": 16,
    "axes.grid": False,
    "xtick.labelsize": 14,
    "ytick.labelsize": 14,
    "xtick.major.width": 2.0,
    "ytick.major.width": 2.0,
    "xtick.major.size": 6,
    "ytick.major.size": 6,
    "legend.frameon": False,
    "legend.fontsize": 15,
    "lines.linewidth": 3.0,
    "hatch.linewidth": 2.0,
    "svg.fonttype": "none",
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
}


def styled(function: Callable[..., Figure]) -> Callable[..., Figure]:
    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Figure:
        with plt.rc_context(PUBLICATION_RC):
            return function(*args, **kwargs)

    return wrapper


def style_axis(ax) -> None:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(TEXT_PRIMARY)
    ax.tick_params(colors=TEXT_PRIMARY)
    ax.grid(False)
