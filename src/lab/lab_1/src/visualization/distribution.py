"""Univariate distribution figure (histogram + KDE and boxplot)."""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde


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
