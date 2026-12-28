import json
from pathlib import Path
import sys

import pandas as pd
import pytest
from statsmodels.tsa.stattools import acf, pacf

LAB_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = LAB_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config_loader import load_config
from diagnostics import find_cutoff_lag

OUT_DIR = LAB_DIR / "results" / "exercise_4_acf_pacf"


@pytest.fixture(scope="module")
def summary():
    return json.loads((OUT_DIR / "summary.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def table():
    return pd.read_csv(OUT_DIR / "acf_pacf_table.csv")


def test_exercise_4_artifacts_and_parameters(summary):
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    for name in summary["artifacts"]:
        assert (OUT_DIR / name).exists(), f"Missing artifact: {name}"
    assert summary["exercise"] == "LAB2-EX4"
    assert summary["d"] == cfg["acf_pacf"]["d"]
    assert summary["nlags"] == cfg["acf_pacf"]["nlags"]
    assert summary["alpha"] == cfg["acf_pacf"]["alpha"]


def test_exercise_4_table_matches_exercise_3_series(table):
    differenced = pd.read_csv(LAB_DIR / "results" / "exercise_3_differencing" / "differenced_series.csv")["difference"]
    assert table["lag"].tolist() == list(range(1, 41))
    assert table["acf"].to_numpy() == pytest.approx(acf(differenced, nlags=40, fft=False)[1:])
    assert table["pacf"].to_numpy() == pytest.approx(pacf(differenced, nlags=40, method="ywm")[1:])


def test_exercise_4_orders_follow_cutoffs(summary, table):
    assert summary["acf_cutoff"] == find_cutoff_lag(table["acf_outside_ci"])
    assert summary["pacf_cutoff"] == find_cutoff_lag(table["pacf_outside_ci"])
    assert summary["proposed_orders"][0] == [0, summary["d"], summary["acf_cutoff"]]
    assert all(order[1] == summary["d"] for order in summary["proposed_orders"])


def test_exercise_4_covers_every_candidate_of_exercise_3(summary):
    exercise_3 = json.loads((LAB_DIR / "results" / "exercise_3_differencing" / "summary.json").read_text(encoding="utf-8"))
    assert summary["candidate_d"] == exercise_3["candidate_d"]
    assert summary["d"] in summary["candidate_d"]
    report = (OUT_DIR / "REPORT.md").read_text(encoding="utf-8")
    for row in summary["cutoffs_by_d"]:
        name = "acf_pacf_table.csv" if row["d"] == summary["d"] else f"acf_pacf_table_d{row['d']}.csv"
        order_table = pd.read_csv(OUT_DIR / name)
        assert row["acf_cutoff"] == find_cutoff_lag(order_table["acf_outside_ci"])
        assert row["pacf_cutoff"] == find_cutoff_lag(order_table["pacf_outside_ci"])
        assert f"| {row['d']} | {row['acf_cutoff']} | {row['pacf_cutoff']} |" in report


def test_exercise_4_report_uses_measured_values(summary, table):
    report = (OUT_DIR / "REPORT.md").read_text(encoding="utf-8")
    first, second = summary["differencing_checks"]
    expected = [
        *(f"{value:.4f}" for value in table.loc[[0, 1, 2, 3, 4, 11, 23, 35], "acf"]),
        *(f"{value:.4f}" for value in table.loc[[0, 1, 2, 3, 4, 11, 23, 35], "pacf"]),
        *(f"{row[key]:.4f}" for row in (first, second) for key in ("kpss_statistic", "acf_lag1", "std")),
        "5W1H",
    ]
    for term in expected:
        assert term in report, f"Missing value in REPORT.md: {term}"
