from __future__ import annotations

import sys
from typing import Any

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from figure_style import PALETTE, TEXT_PRIMARY, TEXT_SECONDARY, styled

STRIP_FILL = "#EDEDED"
STRIP_EDGE = PALETTE["neutral_dark"]
ARROW_GRAY = PALETTE["neutral_dark"]
RULE_GRAY = PALETTE["neutral"]


def _box(ax, x: float, y: float, w: float, h: float, face: str, edge: str, alpha: float = 1.0) -> None:
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0,rounding_size=0.12",
            facecolor=face,
            edgecolor=edge,
            linewidth=2.0,
            alpha=alpha,
        )
    )


def _arrow(ax, start: tuple[float, float], end: tuple[float, float], color: str, rad: float = 0.0,
           style: str = "-|>", width: float = 2.0, alpha: float = 1.0, mutation: float = 13.0) -> None:
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle=style,
            mutation_scale=mutation,
            linewidth=width,
            color=color,
            alpha=alpha,
            connectionstyle=f"arc3,rad={rad}",
            shrinkA=0,
            shrinkB=0,
        )
    )


def _input_strip(ax, y: float, window: int, dates: pd.DatetimeIndex) -> None:
    for index in range(window):
        x = 1.0 + index
        _box(ax, x, y, 0.82, 0.78, STRIP_FILL, STRIP_EDGE)
        ax.text(x + 0.41, y + 0.39, str(index + 1), ha="center", va="center", fontsize=10, color=TEXT_SECONDARY)
    ax.text(1.0, y + 1.0, dates[0].strftime("%Y-%m"), ha="left", va="bottom", fontsize=12, color=TEXT_SECONDARY)
    ax.text(window + 0.82, y + 1.0, dates[-1].strftime("%Y-%m"), ha="right", va="bottom", fontsize=12, color=TEXT_SECONDARY)
    ax.text(0.7, y + 0.39, "Cửa sổ vào", ha="right", va="center", fontsize=12, color=TEXT_PRIMARY)


@styled
def draw_architecture_diagram(settings: dict[str, Any], dates: pd.DatetimeIndex, horizon: int) -> Figure:
    viz = settings["visualization"]
    colors = viz["colors"]
    lstm_color = colors["lstm"]
    tf_color = colors["transformer"]
    window = len(dates)
    fig, ax = plt.subplots(figsize=tuple(viz["figsize_diagram"]))
    ax.set_xlim(-2.4, window + 2.0)
    ax.set_ylim(0, 17.2)
    ax.axis("off")

    ax.text(-2.2, 16.7, "LSTM: đọc tuần tự, nén quá khứ vào trạng thái (h, c)", fontsize=18, fontweight="bold",
            color=lstm_color, va="center")
    _input_strip(ax, 14.3, window, dates)
    cell_y = 12.0
    for index in range(window):
        x = 1.0 + index
        _arrow(ax, (x + 0.41, 14.3), (x + 0.41, cell_y + 1.1), ARROW_GRAY, width=1.3, mutation=9)
        _box(ax, x, cell_y, 0.82, 1.1, lstm_color, lstm_color, alpha=0.22)
        ax.text(x + 0.41, cell_y + 0.55, f"LSTM\nt{index + 1}", ha="center", va="center", fontsize=8.5, color=TEXT_PRIMARY)
        if index < window - 1:
            _arrow(ax, (x + 0.84, cell_y + 0.55), (x + 1.0, cell_y + 0.55), lstm_color, width=2.2, mutation=10)
    ax.text(window / 2 + 0.5, 11.55, "h và c đi từ tháng này sang tháng sau: bước t phải chờ bước t − 1 xong", ha="center",
            va="top", fontsize=13, color=lstm_color)
    last_x = 1.0 + window - 1 + 0.41
    _arrow(ax, (last_x, cell_y), (last_x, 10.3), lstm_color, width=2.6, mutation=13)
    _box(ax, last_x - 6.4, 9.3, 7.2, 0.95, "white", lstm_color)
    ax.text(last_x - 2.8, 9.78, f"Linear: h₂₄ → {horizon} tháng dự báo", ha="center", va="center", fontsize=13, color=TEXT_PRIMARY)
    ax.text(1.0, 9.78, "Chi phí tăng gần tuyến tính theo L (L bước nối tiếp)\nThông tin tháng xa phải đi qua mọi bước ở giữa",
            ha="left", va="center", fontsize=13, color=TEXT_PRIMARY)

    ax.plot([-2.2, window + 1.8], [8.55, 8.55], color=RULE_GRAY, linewidth=2.0)

    ax.text(-2.2, 8.0, "Transformer: mọi tháng nhìn thẳng mọi tháng qua attention", fontsize=18, fontweight="bold",
            color=tf_color, va="center")
    _input_strip(ax, 5.9, window, dates)
    token_y = 4.4
    for index in range(window):
        x = 1.0 + index
        _arrow(ax, (x + 0.41, 5.9), (x + 0.41, token_y + 0.78), ARROW_GRAY, width=1.3, mutation=9)
        _box(ax, x, token_y, 0.82, 0.78, tf_color, tf_color, alpha=0.30)
    ax.text(0.7, token_y + 0.39, "Token\n+ vị trí", ha="right", va="center", fontsize=12, color=TEXT_PRIMARY)
    for first in range(window):
        for second in range(first + 1, window):
            distance = second - first
            _arrow(ax, (1.41 + first, token_y), (1.41 + second, token_y), tf_color, rad=0.15, style="-",
                   width=0.7, alpha=0.14)
    for key in range(window - 1):
        _arrow(ax, (last_x, token_y), (1.41 + key, token_y), tf_color, rad=-0.15, style="-", width=1.5, alpha=0.6)
    ax.text(window / 2 + 0.5, 1.95, "Mọi cặp tháng (24 × 24 = 576) được so trực tiếp; nét đậm: tháng 24 nhìn mọi tháng còn lại",
            ha="center", va="center", fontsize=13, color=tf_color)
    _box(ax, 8.0, 0.75, 9.5, 0.75, "white", tf_color)
    ax.text(12.75, 1.12, f"Trung bình các vị trí → Linear → {horizon} tháng dự báo", ha="center", va="center", fontsize=13,
            color=TEXT_PRIMARY)
    ax.text(1.0, 0.12, "Các vị trí tính song song; chi phí tăng theo L² (ma trận attention L × L)", ha="left", va="center",
            fontsize=13, color=TEXT_PRIMARY)
    return fig
