"""Matplotlib figure persistence for Lab 1 exercise artifacts."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.figure import Figure


def save_figure(
    fig: Figure,
    output_path: Path,
    dpi: int = 150,
    close: bool = False,
) -> Path:
    """Save a Matplotlib figure with consistent DPI and optional closure."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=dpi, bbox_inches="tight")
    if close:
        plt.close(fig)
    return output_path
