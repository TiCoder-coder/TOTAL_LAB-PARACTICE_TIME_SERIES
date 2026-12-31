from __future__ import annotations

from typing import Any

import pandas as pd

FIVE_W_ONE_H_ORDER = ("Who", "What", "When", "Where", "Why", "How")


def format_mean_std(mean: float, std: float, digits: int = 1) -> str:
    return f"{mean:.{digits}f} ± {std:.{digits}f}"


def five_w_one_h_markdown(items: dict[str, str]) -> str:
    missing = [key for key in FIVE_W_ONE_H_ORDER if key not in items]
    if missing:
        raise KeyError(f"Missing 5W1H fields: {', '.join(missing)}")
    lines = ["| 5W1H | Nội dung |", "|---|---|"]
    lines.extend(f"| **{key}** | {items[key]} |" for key in FIVE_W_ONE_H_ORDER)
    return "\n".join(lines)


def results_context(summary: dict[str, Any], what: str, why: str, how: str, who: str | None = None) -> dict[str, str]:
    env = summary["environment"]
    seeds = ", ".join(str(seed) for seed in summary["seeds"])
    return {
        "What": what,
        "Why": why,
        "When": f"Chạy lúc {summary['generated_at']}",
        "Where": (
            f"{env['machine']}, {env['processor']}, Python {env['python']}, torch {env['torch']}, "
            f"thiết bị {env['device']}, {env['torch_threads']} luồng"
        ),
        "Who": who if who is not None else f"Script `src/train.py`, seed {seeds}",
        "How": how,
    }


def compare_with_baseline(aggregate: pd.DataFrame, metric: str = "mae") -> list[dict[str, Any]]:
    baseline = aggregate[aggregate["model"] == "seasonal_naive"].iloc[0][f"{metric}_mean"]
    rows = []
    for _, row in aggregate[aggregate["model"] != "seasonal_naive"].iterrows():
        mean = float(row[f"{metric}_mean"])
        std = float(row[f"{metric}_std"])
        difference = mean - float(baseline)
        rows.append(
            {
                "model": row["model"],
                "variant": row["variant"],
                "mean": mean,
                "std": std,
                "baseline": float(baseline),
                "difference": difference,
                "better_than_baseline": difference < 0,
                "within_one_std": abs(difference) < std,
            }
        )
    return rows


def describe_comparison(entry: dict[str, Any], labels: dict[str, str]) -> str:
    direction = "thấp hơn" if entry["better_than_baseline"] else "cao hơn"
    note = "; chênh lệch nhỏ hơn một độ lệch giữa các seed" if entry["within_one_std"] else ""
    return (
        f"{labels[entry['model']]} {labels[entry['variant']]}: {format_mean_std(entry['mean'], entry['std'])}, "
        f"{direction} seasonal naive ({entry['baseline']:.1f}) {abs(entry['difference']):.1f}{note}"
    )
