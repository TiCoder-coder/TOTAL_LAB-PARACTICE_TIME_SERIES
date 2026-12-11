from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[1]
RESULTS = LAB_DIR / "results" / "exercise_4_data_quality"
RAW_CSV = LAB_DIR / "data" / "raw" / "AirPassengers.csv"


def _summary() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def test_exercise_4_deliverables_complete() -> None:
    for filename in (
        "01_original_and_missing_series.png",
        "02_imputation_comparison.png",
        "03_imputation_error_comparison.png",
        "04_rolling_statistics.png",
        "05_outlier_detection.png",
        "06_before_after_treatment.png",
        "missing_value_comparison.csv",
        "imputation_metrics.csv",
        "rolling_statistics.csv",
        "outlier_diagnostics.csv",
        "treatment_comparison.csv",
        "summary.json",
        "REPORT.md",
    ):
        path = RESULTS / filename
        assert path.exists() and path.stat().st_size > 0, f"Missing deliverable: {path}"


def test_raw_dataset_ready_and_immutable_shape() -> None:
    assert RAW_CSV.exists() and RAW_CSV.stat().st_size > 0
    raw = pd.read_csv(RAW_CSV)
    assert len(raw) == 144
    assert raw.columns[0].strip().lower() == "month"
    assert raw.iloc[0, 1] == 112
    assert raw.iloc[-1, 1] == 432


def test_summary_dataset_provenance_and_baseline() -> None:
    summary = _summary()
    dataset = summary["dataset"]
    assert dataset["name"] == "AirPassengers"
    assert dataset["kaggle_slug"] == "chirag19/air-passengers"
    assert dataset["n_observations"] == 144
    assert dataset["frequency"] == "MS"
    assert dataset["time_range"] == ["1949-01-01", "1960-12-01"]
    assert dataset["baseline_missing"] == 0


def test_missing_simulation_consistent_with_comparison_csv() -> None:
    summary = _summary()
    comparison = pd.read_csv(RESULTS / "missing_value_comparison.csv")
    assert int(comparison["is_simulated_missing"].sum()) == summary["missing_simulation"]["n_injected"]
    corrupted_missing = int(comparison["corrupted_value"].isna().sum())
    assert corrupted_missing == summary["missing_simulation"]["n_injected"]
    assert len(comparison) == 144


def test_imputation_metrics_file_matches_summary() -> None:
    summary = _summary()
    metrics = pd.read_csv(RESULTS / "imputation_metrics.csv", index_col=0)
    for method in ("Forward-fill", "Interpolation"):
        assert metrics.loc[method, "n_masked"] == summary["imputation"][method]["n_masked"]
        assert metrics.loc[method, "mae"] == pytest.approx(summary["imputation"][method]["mae"], rel=1e-9)
        assert metrics.loc[method, "rmse"] == pytest.approx(summary["imputation"][method]["rmse"], rel=1e-9)
        assert metrics.loc[method, "n_remaining_missing"] == 0


def test_interpolation_not_worse_than_forward_fill_on_current_mask() -> None:
    summary = _summary()
    ff, it = summary["imputation"]["Forward-fill"], summary["imputation"]["Interpolation"]
    assert ff["n_masked"] == it["n_masked"]
    assert it["mae"] <= ff["mae"]
    assert it["rmse"] <= ff["rmse"]


def test_rolling_statistics_file_consistency() -> None:
    summary = _summary()
    rolling = pd.read_csv(RESULTS / "rolling_statistics.csv", index_col=0)
    valid = rolling["rolling_variance"].dropna()
    assert valid.iloc[0] == pytest.approx(summary["rolling_statistics"]["rolling_variance_first_valid"])
    assert valid.iloc[-1] == pytest.approx(summary["rolling_statistics"]["rolling_variance_last_valid"])
    assert rolling["rolling_variance"].dropna().is_monotonic_increasing or valid.iloc[-1] > valid.iloc[0]


def test_outlier_diagnostics_counts_match_summary() -> None:
    summary = _summary()
    diagnostics = pd.read_csv(RESULTS / "outlier_diagnostics.csv", index_col=0)
    assert int(diagnostics["rolling_flag"].sum()) == summary["outlier_detection"]["rolling_candidates"]
    assert int(diagnostics["zscore_flag"].sum()) == summary["outlier_detection"]["zscore_candidates"]
    assert int(diagnostics["iqr_flag"].sum()) == summary["outlier_detection"]["iqr_candidates"]
    assert not diagnostics["rolling_flag"].where(~diagnostics["rolling_evaluable"], False).any()


def test_synthetic_anomalies_detected_by_all_detectors() -> None:
    summary = _summary()
    experiment = summary["synthetic_anomaly_experiment"]
    assert experiment["n_injected"] == 3
    for name in ("rolling", "zscore", "iqr"):
        assert experiment["detected_by"][name] == 3


def test_treatment_improves_error_against_ground_truth() -> None:
    table = pd.read_csv(RESULTS / "treatment_comparison.csv")
    assert table.loc[0, "mae_after_treatment"] < table.loc[0, "mae_before_treatment"]
    assert table.loc[0, "n_changed"] >= table.loc[0, "n_injected"]


def test_summary_json_is_valid_and_has_no_nan_tokens() -> None:
    text = (RESULTS / "summary.json").read_text(encoding="utf-8")
    assert "NaN" not in text and "Infinity" not in text
    summary = json.loads(text)
    assert "limitations" in summary and len(summary["limitations"]) >= 4
    for artifact in summary["artifacts"]:
        assert (RESULTS / artifact).exists(), f"Summary references missing artifact: {artifact}"


def test_report_matches_summary_numbers() -> None:
    summary = _summary()
    report = (RESULTS / "REPORT.md").read_text(encoding="utf-8")
    assert f"{summary['imputation']['Forward-fill']['mae']:.4f}" in report
    assert f"{summary['imputation']['Interpolation']['mae']:.4f}" in report
    assert "## 11. Artifact References" in report
