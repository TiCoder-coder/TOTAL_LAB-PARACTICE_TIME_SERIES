"""Unit tests for Matplotlib figure builders in `src/visualization.py`."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402
from visualization import plot_acf_pacf_panel, plot_timeseries  # noqa: E402


def test_visualization_builders_return_valid_figures() -> None:
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)

    fig_ts = plot_timeseries(clean_df)
    assert len(fig_ts.axes) == 1
    assert "Air Passengers" in fig_ts.axes[0].get_title()
    plt.close(fig_ts)

    fig_acf = plot_acf_pacf_panel(clean_df["Passengers"], max_lags=40, pacf_method="ldb")
    assert len(fig_acf.axes) == 2
    plt.close(fig_acf)
