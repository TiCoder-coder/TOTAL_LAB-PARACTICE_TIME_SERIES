from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

PRESENTATION_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = PRESENTATION_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from figures import FIGURE_FILES
from settings_loader import load_airpassengers, load_settings

PART1 = PRESENTATION_DIR / "results" / "part_1_lstm_transformer"
PART2 = PRESENTATION_DIR / "results" / "part_2_lab1_recap"


def test_p1_part1_artifacts_exist() -> None:
    for name in (
        "metrics_per_run.csv",
        "metrics_aggregate.csv",
        "metrics_seed42.csv",
        "forecasts_per_run.csv",
        "training_history.csv",
        "mechanism_lstm_gates.csv",
        "mechanism_attention.csv",
        "mechanism_attention_lag_profile.csv",
        "cost_benchmark.csv",
        "summary.json",
        "07_lstm_vs_transformer_diagram.svg",
        *FIGURE_FILES.values(),
    ):
        assert (PART1 / name).exists(), name


def test_p1_part2_artifacts_exist() -> None:
    for name in ("lab1_key_findings.csv", "summary.json"):
        assert (PART2 / name).exists(), name


def test_p1_diagram_svg_is_vector() -> None:
    assert "<svg" in (PART1 / "07_lstm_vs_transformer_diagram.svg").read_text(encoding="utf-8")[:2000]


def test_p1_five_seeds_per_configuration() -> None:
    runs = pd.read_csv(PART1 / "metrics_per_run.csv")
    expected_seeds = load_settings()["training"]["seeds"]
    for (_, _), group in runs.groupby(["model", "variant"]):
        assert sorted(group["seed"]) == sorted(expected_seeds)
    assert len(runs) == 4 * len(expected_seeds)
    summary = json.loads((PART1 / "summary.json").read_text(encoding="utf-8"))
    assert summary["seeds"] == expected_seeds
    assert summary["headline_seed"] in expected_seeds


def test_p1_aggregate_recomputed_from_per_run() -> None:
    runs = pd.read_csv(PART1 / "metrics_per_run.csv")
    aggregate = pd.read_csv(PART1 / "metrics_aggregate.csv")
    for _, row in aggregate[aggregate["model"] != "seasonal_naive"].iterrows():
        group = runs[(runs["model"] == row["model"]) & (runs["variant"] == row["variant"])]
        assert group["mae"].mean() == pytest.approx(row["mae_mean"])
        assert group["mae"].std(ddof=1) == pytest.approx(row["mae_std"])
        assert group["rmse"].mean() == pytest.approx(row["rmse_mean"])


def test_p1_forecasts_are_scored_against_real_last_year() -> None:
    forecasts = pd.read_csv(PART1 / "forecasts_per_run.csv")
    series = load_airpassengers(load_settings())
    expected = series.iloc[-12:].to_numpy()
    for _, group in forecasts.groupby(["model", "variant", "seed"]):
        np.testing.assert_allclose(group.sort_values("horizon_step")["actual"].to_numpy(), expected)
    runs = pd.read_csv(PART1 / "metrics_per_run.csv")
    first = runs.iloc[0]
    group = forecasts[(forecasts["model"] == first["model"]) & (forecasts["variant"] == first["variant"]) & (forecasts["seed"] == first["seed"])]
    assert np.mean(np.abs(group["actual"] - group["forecast"])) == pytest.approx(first["mae"])


def test_p1_seasonal_naive_equals_previous_year() -> None:
    forecasts = pd.read_csv(PART1 / "forecasts_per_run.csv")
    series = load_airpassengers(load_settings())
    naive = forecasts[forecasts["model"] == "seasonal_naive"].sort_values("horizon_step")
    np.testing.assert_allclose(naive["forecast"].to_numpy(), series.iloc[-24:-12].to_numpy())
    aggregate = pd.read_csv(PART1 / "metrics_aggregate.csv")
    row = aggregate[aggregate["model"] == "seasonal_naive"].iloc[0]
    assert row["mae_mean"] == pytest.approx(float(np.mean(np.abs(naive["actual"] - naive["forecast"]))))


def test_p1_attention_rows_sum_to_one_in_saved_artifact() -> None:
    attention = pd.read_csv(PART1 / "mechanism_attention.csv")
    sums = attention.groupby(["layer", "head", "query"])["weight"].sum()
    np.testing.assert_allclose(sums.to_numpy(), 1.0, atol=1e-4)


def test_p1_live_demo_reproduces_main_seed42_run() -> None:
    demo = pd.read_csv(PART1 / "live_demo" / "metrics_per_run.csv")
    runs = pd.read_csv(PART1 / "metrics_per_run.csv")
    reference = runs[(runs["model"] == "lstm") & (runs["variant"] == "univariate") & (runs["seed"] == 42)].iloc[0]
    assert demo.iloc[0]["mae"] == pytest.approx(reference["mae"], abs=1e-6)


def test_p1_part2_live_check_and_conclusion() -> None:
    summary = json.loads((PART2 / "summary.json").read_text(encoding="utf-8"))
    assert summary["live_acf_check"]["matches_stored_summary"] is True
    assert summary["final_conclusion"].startswith("Từ toàn bộ kết quả")
    findings = pd.read_csv(PART2 / "lab1_key_findings.csv")
    assert len(findings) == summary["n_findings"]
