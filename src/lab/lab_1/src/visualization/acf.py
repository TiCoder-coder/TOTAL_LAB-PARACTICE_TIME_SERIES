"""ACF/PACF panel and ACF-with-bound figures."""

from __future__ import annotations

from typing import Any

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import acf, pacf


def plot_acf_pacf_panel(
    series: pd.Series,
    max_lags: int = 40,
    pacf_method: str = "ldb",
    fft: bool = False,
    figsize: tuple[float, float] = (10.8, 7.6),
) -> Figure:
    """Plot 2-panel ACF and PACF up to `max_lags` with explicit 95% white-noise confidence band."""
    clean_series = series.astype(float)
    n_obs = len(clean_series)
    bound = 1.96 / float(np.sqrt(n_obs))

    acf_vals = acf(clean_series, nlags=max_lags, fft=fft)
    pacf_vals = pacf(clean_series, nlags=max_lags, method=pacf_method)
    lags = np.arange(1, max_lags + 1, dtype=int)

    fig, (ax_acf, ax_pacf) = plt.subplots(2, 1, figsize=figsize, sharex=True)

    def _draw_panel(
        ax: Any,
        values: np.ndarray,
        title: str,
        ylabel: str,
        mark_seasonal_peaks: bool,
    ) -> None:
        lag_values = values[1:]
        sig_mask = np.abs(lag_values) > bound

        ax.axhspan(
            -bound,
            bound,
            color="#e74c3c",
            alpha=0.10,
            label=f"Vùng không ý nghĩa 95% (±{bound:.4f})",
        )
        ax.axhline(bound, color="#c0392b", linestyle="--", linewidth=1.2)
        ax.axhline(-bound, color="#c0392b", linestyle="--", linewidth=1.2)
        ax.axhline(0.0, color="#2c3e50", linewidth=0.9)

        for k in (12, 24, 36):
            if k <= max_lags:
                ax.axvline(
                    k,
                    color="#d35400",
                    linestyle=":",
                    linewidth=1.15,
                    alpha=0.75,
                    label="Chu kỳ mùa vụ (12, 24, 36 tháng)" if k == 12 else None,
                )

        if np.any(~sig_mask):
            ax.vlines(
                lags[~sig_mask],
                0.0,
                lag_values[~sig_mask],
                color="#95a5a6",
                linewidth=1.5,
            )
            ax.scatter(
                lags[~sig_mask],
                lag_values[~sig_mask],
                color="#95a5a6",
                s=26,
                zorder=3,
                label="Nằm trong ngưỡng 95%",
            )

        if np.any(sig_mask):
            ax.vlines(
                lags[sig_mask],
                0.0,
                lag_values[sig_mask],
                color="#1f4e79",
                linewidth=1.9,
            )
            ax.scatter(
                lags[sig_mask],
                lag_values[sig_mask],
                color="#1f4e79",
                s=34,
                zorder=4,
                label="Vượt ngưỡng tin cậy 95% (có ý nghĩa)",
            )

        focus_lags = [k for k in (1, 13) if k <= max_lags]
        if focus_lags:
            ax.scatter(
                focus_lags,
                [lag_values[k - 1] for k in focus_lags],
                color="#117864",
                s=52,
                zorder=5,
                label="Độ trễ trọng tâm (Lag 1 & Lag 13)",
            )

        if mark_seasonal_peaks:
            ax.annotate(
                f"Lag 1 ({lag_values[0]:.3f})",
                xy=(1, lag_values[0]),
                xytext=(2.2, min(1.03, lag_values[0] + 0.03)),
                fontsize=8.3,
                fontweight="bold",
                color="#117864",
            )
            if max_lags >= 13:
                ax.annotate(
                    f"Lag 13 ({lag_values[12]:.3f})",
                    xy=(13, lag_values[12]),
                    xytext=(13.8, lag_values[12] - 0.07),
                    fontsize=8.3,
                    fontweight="bold",
                    color="#117864",
                )
            for k in (12, 24, 36):
                if k <= max_lags:
                    v = lag_values[k - 1]
                    ax.annotate(
                        f"Lag {k} ({v:.3f})",
                        xy=(k, v),
                        xytext=(k + 0.5, v + 0.045),
                        fontsize=8.0,
                        color="#a04000",
                    )
        else:
            ax.annotate(
                f"Lag 1 ({lag_values[0]:.3f})",
                xy=(1, lag_values[0]),
                xytext=(2.3, lag_values[0] - 0.03),
                fontsize=8.3,
                fontweight="bold",
                color="#117864",
            )
            if max_lags >= 13:
                ax.annotate(
                    f"Lag 13 ({lag_values[12]:.3f})",
                    xy=(13, lag_values[12]),
                    xytext=(13.8, lag_values[12] - 0.03),
                    fontsize=8.3,
                    fontweight="bold",
                    color="#117864",
                )

        ax.set_title(title, fontsize=10.8, fontweight="bold")
        ax.set_ylabel(ylabel)
        ax.set_xlim(0, max_lags + 1)
        ax.set_xticks(np.arange(0, max_lags + 1, 2))
        ax.grid(alpha=0.25)
        ax.legend(loc="upper right", fontsize=8.0, frameon=True)

    _draw_panel(
        ax_acf,
        acf_vals,
        f"Hàm tự tương quan (ACF) — Air Passengers (1 đến {max_lags} độ trễ)",
        "Hệ số tự tương quan (ACF)",
        mark_seasonal_peaks=True,
    )
    ax_acf.set_ylim(-0.25, 1.12)

    _draw_panel(
        ax_pacf,
        pacf_vals,
        f"Hàm tự tương quan riêng phần (PACF) — Air Passengers (1 đến {max_lags} độ trễ)",
        "Hệ số tương quan riêng phần (PACF)",
        mark_seasonal_peaks=False,
    )
    ax_pacf.set_ylim(-0.68, 1.12)
    ax_pacf.set_xlabel("Độ trễ (Lag — số tháng)")

    fig.tight_layout()
    return fig


def _draw_acf_with_bound(ax, table: pd.DataFrame, bound: float, title: str) -> None:
    lags = table.loc[table["lag"] > 0, "lag"]
    values = table.loc[table["lag"] > 0, "ACF"]
    ax.vlines(lags, 0, values, color="#1f4e79", linewidth=1.8)
    ax.plot(lags, values, "o", color="#1f4e79", markersize=3.5)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axhline(bound, color="red", linestyle="--", linewidth=1, label=f"Ngưỡng 95%: ±{bound:.3f}")
    ax.axhline(-bound, color="red", linestyle="--", linewidth=1)
    ax.set(title=title, xlabel="Lag", ylabel="ACF")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right")


def plot_acf_with_bound(
    table: pd.DataFrame,
    bound: float,
    title: str,
    figsize: tuple[float, float] = (10.0, 4.0),
) -> Figure:
    fig, ax = plt.subplots(figsize=figsize)
    _draw_acf_with_bound(ax, table, bound, title)
    fig.tight_layout()
    return fig


def plot_acf_comparison(
    panels: list[tuple[pd.DataFrame, float, str]],
    figsize: tuple[float, float] = (14.0, 4.5),
) -> Figure:
    fig, axes = plt.subplots(1, len(panels), figsize=figsize, sharey=True, squeeze=False)
    for ax, (table, bound, title) in zip(axes[0], panels):
        _draw_acf_with_bound(ax, table, bound, title)
    fig.tight_layout()
    return fig
