from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.dates import DateFormatter, MonthLocator
from matplotlib.figure import Figure

from figure_style import GUIDE, PUBLICATION_RC, TEXT_PRIMARY, style_axis, styled

MODEL_LABELS = {"lstm": "LSTM", "transformer": "Transformer", "seasonal_naive": "Seasonal naive"}
VARIANT_LABELS = {"univariate": "đơn biến", "multivariate": "đa biến"}

FIGURE_FILES = {
    "forecast": "01_forecast_comparison.png",
    "metrics": "02_metrics_five_seeds.png",
    "training": "03_training_curves.png",
    "gates": "04_lstm_gates.png",
    "attention": "05_transformer_attention.png",
    "cost": "06_cost_benchmark.png",
    "diagram": "07_lstm_vs_transformer_diagram.png",
}


def save_figure(fig: Figure, path: Path, dpi: int) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with plt.rc_context(PUBLICATION_RC):
        fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=0.15, facecolor="white")
    plt.close(fig)
    return path


def _sparse_ticks(labels: list[str], every: int = 3) -> tuple[list[int], list[str]]:
    positions = list(range(0, len(labels), every))
    if positions[-1] != len(labels) - 1:
        positions.append(len(labels) - 1)
    return positions, [labels[i] for i in positions]


@styled
def plot_forecast_comparison(
    forecasts: pd.DataFrame,
    history: pd.Series,
    settings: dict[str, Any],
) -> Figure:
    colors = settings["visualization"]["colors"]
    fig, axes = plt.subplots(1, 2, figsize=tuple(settings["visualization"]["figsize_forecast"]), sharey=True)
    test_months = pd.to_datetime(forecasts.loc[forecasts["model"] == "seasonal_naive", "month"]).sort_values()
    context = history.loc[history.index >= test_months.iloc[0] - pd.DateOffset(months=24)]
    for ax, variant in zip(axes, ("univariate", "multivariate")):
        style_axis(ax)
        ax.plot(context.index, context.to_numpy(), color=colors["actual"], linewidth=3.2, label="Thực tế")
        ax.axvline(test_months.iloc[0], color=GUIDE, linewidth=2.0)
        naive = forecasts[forecasts["model"] == "seasonal_naive"].sort_values("horizon_step")
        ax.plot(
            pd.to_datetime(naive["month"]),
            naive["forecast"],
            color=colors["naive_line"],
            linewidth=3.0,
            linestyle="--",
            label="Seasonal naive",
        )
        for model in ("lstm", "transformer"):
            subset = forecasts[(forecasts["model"] == model) & (forecasts["variant"] == variant)]
            grouped = subset.groupby("horizon_step")["forecast"]
            mean = grouped.mean()
            std = grouped.std(ddof=1).fillna(0.0)
            months = pd.to_datetime(subset.groupby("horizon_step")["month"].first())
            ax.fill_between(months, mean - std, mean + std, color=colors[model], alpha=0.18, linewidth=0)
            ax.plot(months, mean, color=colors[model], linewidth=3.0, label=f"{MODEL_LABELS[model]} (TB 5 seed ± độ lệch)")
        ax.set_title(f"Dự báo {VARIANT_LABELS[variant]}")
        ax.xaxis.set_major_locator(MonthLocator(interval=6))
        ax.xaxis.set_major_formatter(DateFormatter("%Y-%m"))
        ax.tick_params(axis="x", rotation=30)
    axes[0].set_ylabel("Hành khách (nghìn)")
    axes[1].legend(loc="upper left", fontsize=14)
    fig.tight_layout(pad=2)
    return fig


@styled
def plot_metrics(aggregate: pd.DataFrame, single_seed: pd.DataFrame, settings: dict[str, Any]) -> Figure:
    colors = settings["visualization"]["colors"]
    order = [("seasonal_naive", "univariate"), ("lstm", "univariate"), ("lstm", "multivariate"),
             ("transformer", "univariate"), ("transformer", "multivariate")]
    fig, axes = plt.subplots(1, 2, figsize=tuple(settings["visualization"]["figsize_metrics"]))
    for ax, (metric, title) in zip(axes, (("mae", "MAE"), ("rmse", "RMSE"))):
        style_axis(ax)
        top = 0.0
        labels = []
        for position, (model, variant) in enumerate(order):
            row = aggregate[(aggregate["model"] == model) & (aggregate["variant"] == variant)].iloc[0]
            color = colors["naive" if model == "seasonal_naive" else model]
            multivariate = variant == "multivariate"
            ax.bar(position, row[f"{metric}_mean"], width=0.66, color=color, edgecolor="white" if multivariate else color,
                   hatch="//" if multivariate else None, linewidth=0)
            ax.bar(position, row[f"{metric}_mean"], width=0.66, fill=False, edgecolor=TEXT_PRIMARY, linewidth=2.2)
            ax.errorbar(position, row[f"{metric}_mean"], yerr=row[f"{metric}_std"], color=TEXT_PRIMARY, capsize=6,
                        linewidth=2.2, capthick=2.2)
            reach = row[f"{metric}_mean"] + row[f"{metric}_std"]
            seed_row = single_seed[(single_seed["model"] == model) & (single_seed["variant"] == variant)]
            if not seed_row.empty:
                ax.scatter(position, seed_row.iloc[0][metric], marker="D", s=120, color="white",
                           edgecolor=TEXT_PRIMARY, linewidth=2.2, zorder=5)
                reach = max(reach, float(seed_row.iloc[0][metric]))
            top = max(top, reach)
            labels.append((position, reach, row[f"{metric}_mean"]))
        ax.set_ylim(0, top * 1.16)
        for position, reach, value in labels:
            ax.text(position, reach + 0.04 * top, f"{value:.1f}", ha="center", va="bottom", fontsize=16, color=TEXT_PRIMARY)
        ax.set_xticks(range(len(order)))
        ax.set_xticklabels(
            [f"{MODEL_LABELS[m]}\n{VARIANT_LABELS[v]}" if m != "seasonal_naive" else "Seasonal\nnaive" for m, v in order],
            fontsize=14,
        )
        ax.set_ylabel(f"{title} trên 12 tháng test (nghìn hành khách)")
    axes[1].scatter([], [], marker="D", s=120, color="white", edgecolor=TEXT_PRIMARY, linewidth=2.2, label="Seed 42")
    axes[1].errorbar([], [], yerr=[], color=TEXT_PRIMARY, capsize=6, linewidth=2.2, label="Trung bình ± độ lệch mẫu (5 seed)")
    handles, legend_labels = axes[1].get_legend_handles_labels()
    fig.legend(handles, legend_labels, loc="lower center", ncol=2, fontsize=15)
    fig.tight_layout(pad=2, rect=(0, 0.08, 1, 1))
    return fig


@styled
def plot_training_curves(history: pd.DataFrame, settings: dict[str, Any]) -> Figure:
    colors = settings["visualization"]["colors"]
    fig, ax = plt.subplots(figsize=tuple(settings["visualization"]["figsize_training"]))
    style_axis(ax)
    for model in ("lstm", "transformer"):
        for variant, style in (("univariate", "-"), ("multivariate", "--")):
            subset = history[(history["model"] == model) & (history["variant"] == variant)]
            curve = subset.groupby("epoch")["train_loss"].mean()
            ax.plot(curve.index, curve.to_numpy(), color=colors[model], linestyle=style, linewidth=3.2,
                    label=f"{MODEL_LABELS[model]} {VARIANT_LABELS[variant]}")
    ax.set_yscale("log")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("MSE train (đã chuẩn hóa), trung bình các seed")
    ax.legend(loc="upper right")
    fig.tight_layout(pad=2)
    return fig


@styled
def plot_lstm_gates(gates: pd.DataFrame, settings: dict[str, Any]) -> Figure:
    viz = settings["visualization"]
    colors = viz["colors"]
    months = list(gates.loc[gates["gate"] == "input_gate"].drop_duplicates("step").sort_values("step")["month"])
    fig = plt.figure(figsize=tuple(viz["figsize_gates"]), layout="constrained")
    grid = fig.add_gridspec(2, 3, width_ratios=[1, 1, 0.035])
    heat_axes = [fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]), fig.add_subplot(grid[1, 0])]
    line_ax = fig.add_subplot(grid[1, 1])
    cbar_ax = fig.add_subplot(grid[0, 2])
    ticks, tick_labels = _sparse_ticks(months, 3)
    titles = {"input_gate": "Cổng vào (input gate)", "forget_gate": "Cổng quên (forget gate)", "output_gate": "Cổng ra (output gate)"}
    image = None
    for ax, name in zip(heat_axes, titles):
        matrix = gates[gates["gate"] == name].pivot(index="unit", columns="step", values="value")
        image = ax.imshow(matrix.to_numpy(), aspect="auto", cmap=viz["sequential_cmap_lstm"], vmin=0.0, vmax=1.0)
        ax.set_title(titles[name], fontsize=17)
        ax.set_xticks(ticks)
        ax.set_xticklabels(tick_labels, rotation=45, fontsize=12)
        ax.set_ylabel("Đơn vị ẩn")
        ax.tick_params(colors=TEXT_PRIMARY, labelsize=12)
    style_axis(line_ax)
    line_styles = {"input_gate": (colors["lstm"], "-", "o"), "forget_gate": (colors["violet"], "--", "s"),
                   "output_gate": (colors["teal"], ":", "^")}
    for name in titles:
        mean = gates[gates["gate"] == name].groupby("step")["value"].mean()
        color, style, marker = line_styles[name]
        line_ax.plot(mean.index, mean.to_numpy(), color=color, linestyle=style, marker=marker, markersize=7,
                     linewidth=3.0, label=titles[name])
    line_ax.set_ylim(0, 1)
    line_ax.set_xticks(ticks)
    line_ax.set_xticklabels(tick_labels, rotation=45, fontsize=12)
    line_ax.set_title("Giá trị cổng trung bình theo tháng", fontsize=17)
    line_ax.legend(loc="lower left", fontsize=13)
    colorbar = fig.colorbar(image, cax=cbar_ax)
    colorbar.set_label("Giá trị cổng (0 đến 1)", fontsize=14)
    colorbar.outline.set_linewidth(1.5)
    colorbar.ax.tick_params(labelsize=12)
    return fig


@styled
def plot_attention(attention: pd.DataFrame, profile: pd.DataFrame, settings: dict[str, Any]) -> Figure:
    viz = settings["visualization"]
    colors = viz["colors"]
    months = list(attention.drop_duplicates("query").sort_values("query")["query_month"])
    ticks, tick_labels = _sparse_ticks(months, 3)
    fig = plt.figure(figsize=tuple(viz["figsize_attention"]), layout="constrained")
    grid = fig.add_gridspec(1, 5, width_ratios=[1, 1, 0.04, 0.4, 1.25])
    heat_axes = [fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1])]
    cbar_ax = fig.add_subplot(grid[0, 2])
    ax = fig.add_subplot(grid[0, 4])
    image = None
    for heat_ax, layer in zip(heat_axes, sorted(attention["layer"].unique())):
        matrix = attention[attention["layer"] == layer].groupby(["query", "key"])["weight"].mean().unstack()
        image = heat_ax.imshow(matrix.to_numpy(), aspect="equal", cmap=viz["sequential_cmap_transformer"])
        heat_ax.set_title(f"Lớp {int(layer) + 1}: trung bình các head", fontsize=17)
        heat_ax.set_xticks(ticks)
        heat_ax.set_xticklabels(tick_labels, rotation=60, fontsize=11)
        heat_ax.set_yticks(ticks)
        heat_ax.set_yticklabels(tick_labels, fontsize=11)
        heat_ax.set_xlabel("Tháng được nhìn (key)", fontsize=14)
        heat_ax.set_ylabel("Tháng đang hỏi (query)", fontsize=14)
    colorbar = fig.colorbar(image, cax=cbar_ax)
    colorbar.set_label("Trọng số attention", fontsize=14)
    colorbar.outline.set_linewidth(1.5)
    colorbar.ax.tick_params(labelsize=12)
    style_axis(ax)
    ax.plot(profile["lag"], profile["mean_weight"], color=colors["transformer"], linewidth=3.2, label="Trọng số trung bình")
    uniform = 1.0 / len(months)
    ax.axhline(uniform, color=colors["naive_line"], linestyle="--", linewidth=2.2, label=f"Đều (1/{len(months)})")
    for lag in (-12, 12):
        ax.axvline(lag, color=GUIDE, linewidth=2.0, zorder=0)
    ax.set_xlabel("Độ trễ = key − query (tháng; âm là nhìn về quá khứ)", fontsize=14)
    ax.set_ylabel("Trọng số attention trung bình", fontsize=14)
    ax.set_title("Attention theo độ trễ", fontsize=17)
    ax.legend(fontsize=13)
    return fig


@styled
def plot_cost(benchmark: pd.DataFrame, settings: dict[str, Any]) -> Figure:
    colors = settings["visualization"]["colors"]
    fig, axes = plt.subplots(1, 2, figsize=tuple(settings["visualization"]["figsize_cost"]))
    for ax, (column, title) in zip(axes, (("forward_ms", "Một lượt forward (ms)"), ("train_step_ms", "Một bước train (ms)"))):
        style_axis(ax)
        for model in ("lstm", "transformer"):
            subset = benchmark[benchmark["model"] == model].sort_values("window_length")
            ax.plot(subset["window_length"], subset[column], color=colors[model], marker="o", markersize=10,
                    linewidth=3.2, label=MODEL_LABELS[model])
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.set_xticks(sorted(benchmark["window_length"].unique()))
        ax.set_xticklabels([str(v) for v in sorted(benchmark["window_length"].unique())])
        ax.set_xlabel("Độ dài cửa sổ đầu vào L (tháng)")
        ax.set_title(title)
        ax.legend(loc="upper left")
    fig.tight_layout(pad=2)
    return fig


def build_all_figures(output_dir: Path, settings: dict[str, Any], series: pd.Series) -> dict[str, Path]:
    from diagram import draw_architecture_diagram

    dpi = int(settings["visualization"]["dpi"])
    written: dict[str, Path] = {}

    def read(name: str) -> pd.DataFrame | None:
        path = output_dir / name
        return pd.read_csv(path) if path.exists() else None

    forecasts = read("forecasts_per_run.csv")
    aggregate = read("metrics_aggregate.csv")
    single = read("metrics_seed42.csv")
    history = read("training_history.csv")
    gates = read("mechanism_lstm_gates.csv")
    attention = read("mechanism_attention.csv")
    profile = read("mechanism_attention_lag_profile.csv")
    benchmark = read("cost_benchmark.csv")

    if forecasts is not None:
        written["forecast"] = save_figure(plot_forecast_comparison(forecasts, series, settings), output_dir / FIGURE_FILES["forecast"], dpi)
    if aggregate is not None and single is not None:
        written["metrics"] = save_figure(plot_metrics(aggregate, single, settings), output_dir / FIGURE_FILES["metrics"], dpi)
    if history is not None:
        written["training"] = save_figure(plot_training_curves(history, settings), output_dir / FIGURE_FILES["training"], dpi)
    if gates is not None:
        written["gates"] = save_figure(plot_lstm_gates(gates, settings), output_dir / FIGURE_FILES["gates"], dpi)
    if attention is not None and profile is not None:
        written["attention"] = save_figure(plot_attention(attention, profile, settings), output_dir / FIGURE_FILES["attention"], dpi)
    if benchmark is not None:
        written["cost"] = save_figure(plot_cost(benchmark, settings), output_dir / FIGURE_FILES["cost"], dpi)

    window = int(settings["data"]["input_window"])
    horizon = int(settings["data"]["horizon"])
    test_months = int(settings["data"]["test_months"])
    start = len(series) - test_months - window
    dates = series.index[start : start + window]
    png_path = output_dir / FIGURE_FILES["diagram"]
    written["diagram"] = save_figure(draw_architecture_diagram(settings, dates, horizon), png_path, dpi)
    fig = draw_architecture_diagram(settings, dates, horizon)
    with plt.rc_context(PUBLICATION_RC):
        fig.savefig(png_path.with_suffix(".svg"), bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return written
