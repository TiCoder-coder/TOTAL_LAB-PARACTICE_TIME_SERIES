"""Integration tests verifying Lab 1 shared data layout and Exercise 1 deliverables."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[1]
RAW_CSV = LAB_DIR / "data" / "raw" / "AirPassengers.csv"
CLEAN_CSV = LAB_DIR / "data" / "processed" / "AirPassengers_clean.csv"
EX1_RESULTS = LAB_DIR / "results" / "exercise_1_acf_pacf"


def test_shared_data_exists_and_not_duplicated_in_results() -> None:
    assert RAW_CSV.exists() and RAW_CSV.stat().st_size > 0
    assert CLEAN_CSV.exists() and CLEAN_CSV.stat().st_size > 0
    assert not (EX1_RESULTS / "AirPassengers.csv").exists()
    assert not (EX1_RESULTS / "AirPassengers_clean.csv").exists()
    assert not (LAB_DIR / "src" / "exercise_1_acf_pacf.py").exists()


def test_exercise_1_deliverables_complete_and_consistent() -> None:
    expected_files = (
        "01_airpassengers_timeseries.png",
        "02_acf_pacf_40lags.png",
        "acf_pacf_40lags.csv",
        "summary.json",
        "REPORT.md",
    )
    for filename in expected_files:
        path = EX1_RESULTS / filename
        assert path.exists() and path.stat().st_size > 0, f"Missing deliverable: {path}"

    table = pd.read_csv(EX1_RESULTS / "acf_pacf_40lags.csv")
    summary = json.loads((EX1_RESULTS / "summary.json").read_text(encoding="utf-8"))

    assert len(table) == 41
    assert summary["n_observations"] == 144
    assert table.loc[table["lag"] == 1, "ACF"].iloc[0] == pytest.approx(
        summary["acf_lag1"], abs=1e-4
    )
    assert table.loc[table["lag"] == 12, "ACF"].iloc[0] == pytest.approx(
        summary["acf_lag12"], abs=1e-4
    )
