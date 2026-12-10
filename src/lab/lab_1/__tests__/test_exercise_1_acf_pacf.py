"""Kiem chung so lieu Lab 1 - Bai tap 1 (ACF/PACF Air Passengers).

Chay: python -m pytest src/lab/lab_1/__tests__/test_exercise_1_acf_pacf.py -q
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from statsmodels.tsa.stattools import acf, pacf

LAB_DIR = Path(__file__).resolve().parents[1]
RESULTS = LAB_DIR / "results" / "exercise_1_acf_pacf"


@pytest.fixture(scope="module")
def clean():
    return pd.read_csv(RESULTS / "AirPassengers_clean.csv", parse_dates=["Month"])


def test_clean_shape_and_missing(clean):
    assert len(clean) == 144
    assert clean["Passengers"].isna().sum() == 0
    assert clean["Month"].min() >= pd.Timestamp("1949-01-01")
    assert clean["Month"].max() <= pd.Timestamp("1960-12-01")


def test_summary_key_values():
    s = json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))
    assert s["n_observations"] == 144
    assert s["acf_lag1"] == pytest.approx(0.948, abs=0.002)
    assert s["pacf_lag1"] == pytest.approx(0.948, abs=0.002)
    assert s["acf_lag12"] == pytest.approx(0.7604, abs=0.002)
    assert s["n_significant_acf_of_40"] == 40


def test_recompute_acf_pacf(clean):
    series = clean["Passengers"].astype(float)
    a = acf(series, nlags=40, fft=False)
    p = pacf(series, nlags=40, method="ldb")
    assert np.all(np.isfinite(a)) and np.all(np.isfinite(p))
    assert np.max(np.abs(p[1:])) <= 1.0 + 1e-9
    assert a[1] == pytest.approx(0.948, abs=0.002)
    assert p[1] == pytest.approx(0.948, abs=0.002)


def test_csv_matches_recompute(clean):
    table = pd.read_csv(RESULTS / "acf_pacf_40lags.csv")
    assert len(table) == 41
    assert table.loc[table["lag"] == 1, "ACF"].iloc[0] == pytest.approx(0.948, abs=0.001)


def test_notebook_executed_with_images():
    nb = json.loads((LAB_DIR / "notebook" / "lab1_exercise1_acf_pacf.ipynb").read_text(encoding="utf-8"))
    code = [c for c in nb["cells"] if c["cell_type"] == "code"]
    assert all(c.get("execution_count") for c in code)
    assert any(
        o.get("output_type") == "error" for c in code for o in c.get("outputs", [])
    ) is False
    assert any(
        "image/png" in (o.get("data") or {})
        for c in code for o in c.get("outputs", [])
    )
