from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from reporting import (
    FIVE_W_ONE_H_ORDER,
    compare_with_baseline,
    describe_comparison,
    five_w_one_h_markdown,
    format_mean_std,
    results_context,
)

LABELS = {"lstm": "LSTM", "transformer": "Transformer", "univariate": "đơn biến", "multivariate": "đa biến"}


def _aggregate() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "model": ["lstm", "transformer", "seasonal_naive"],
            "variant": ["univariate", "multivariate", "univariate"],
            "mae_mean": [43.0, 35.0, 48.0],
            "mae_std": [6.0, 1.0, 0.0],
        }
    )


def test_p1_format_mean_std() -> None:
    assert format_mean_std(43.846, 6.37) == "43.8 ± 6.4"
    assert format_mean_std(1.0, 0.123, 2) == "1.00 ± 0.12"


def test_p1_five_w_one_h_requires_all_fields() -> None:
    items = {key: f"value {key}" for key in FIVE_W_ONE_H_ORDER}
    block = five_w_one_h_markdown(items)
    for key in FIVE_W_ONE_H_ORDER:
        assert f"**{key}**" in block
    del items["Where"]
    with pytest.raises(KeyError):
        five_w_one_h_markdown(items)


def test_p1_results_context_names_machine_and_seeds() -> None:
    summary = {
        "environment": {"machine": "M1", "processor": "arm", "python": "3.12", "torch": "2.14", "device": "cpu", "torch_threads": 4},
        "seeds": [42, 43],
        "generated_at": "2026-12-12T23:00:00+07:00",
    }
    context = results_context(summary, "w", "y", "h")
    assert "M1" in context["Where"] and "torch 2.14" in context["Where"]
    assert "42, 43" in context["Who"]
    assert "2026-12-12" in context["When"]
    assert set(context) == set(FIVE_W_ONE_H_ORDER)
    assert results_context(summary, "w", "y", "h", who="Người khác")["Who"] == "Người khác"


def test_p1_compare_with_baseline_flags_direction_and_noise() -> None:
    entries = {(e["model"], e["variant"]): e for e in compare_with_baseline(_aggregate())}
    lstm = entries[("lstm", "univariate")]
    assert lstm["better_than_baseline"] and lstm["within_one_std"]
    transformer = entries[("transformer", "multivariate")]
    assert transformer["better_than_baseline"] and not transformer["within_one_std"]
    assert transformer["difference"] == pytest.approx(-13.0)


def test_p1_describe_comparison_text() -> None:
    entry = compare_with_baseline(_aggregate())[0]
    text = describe_comparison(entry, LABELS)
    assert "LSTM đơn biến" in text and "thấp hơn" in text and "nhỏ hơn một độ lệch" in text
    worse = dict(entry, better_than_baseline=False, within_one_std=False, difference=5.0)
    assert "cao hơn" in describe_comparison(worse, LABELS)
