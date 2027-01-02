from matplotlib.colors import LinearSegmentedColormap

NAVY = "#123968"
BLUE = "#2269b5"
SKY = "#70b8ee"
BLUES = LinearSegmentedColormap.from_list("lab2_blues", ["#ffffff", "#d7ebfb", "#86bde7"])
CHART_STYLE = {
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "#dce9f5",
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "axes.titlepad": 16,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "grid.color": "#dce9f5",
    "axes.axisbelow": True,
    "legend.frameon": False,
    "savefig.facecolor": "white",
}


def finish_axes(ax, title, ylabel):
    ax.set_title(title, loc="left")
    ax.set_ylabel(ylabel)
    ax.grid(axis="y")
    ax.tick_params(axis="both", length=0, pad=8)
    ax.margins(x=0.02)
