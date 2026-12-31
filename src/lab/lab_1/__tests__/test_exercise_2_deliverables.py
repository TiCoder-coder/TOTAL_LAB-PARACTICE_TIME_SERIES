from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[1]
RESULTS = LAB_DIR / "results" / "exercise_2_white_noise"
NOTEBOOK_PATH = LAB_DIR / "notebook" / "02_white_noise.ipynb"


def test_exercise_2_deliverables_complete_and_consistent() -> None:
    for filename in (
        "01_white_noise_series.png",
        "02_white_noise_acf_95ci.png",
        "03_acf_comparison_wn_vs_airpassengers.png",
        "white_noise_acf.csv",
        "summary.json",
        "REPORT.md",
    ):
        path = RESULTS / filename
        assert path.exists() and path.stat().st_size > 0, f"Missing deliverable: {path}"

    table = pd.read_csv(RESULTS / "white_noise_acf.csv")
    summary = json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))
    noise = summary["white_noise"]
    passengers = summary["airpassengers"]

    assert len(table) == 40
    assert noise["n_observations"] == 1000
    assert passengers["n_observations"] == 144
    assert int(table["outside_white_noise"].sum()) == noise["n_lags_outside"]
    assert int(table["outside_airpassengers"].sum()) == passengers["n_lags_outside"]
    assert table["acf_airpassengers"].iloc[0] == pytest.approx(0.9480, abs=1e-4)


def test_report_repeats_the_five_notebook_lines() -> None:
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    section = next(
        "".join(cell["source"])
        for cell in notebook["cells"]
        if cell["cell_type"] == "markdown" and "".join(cell["source"]).startswith("## 4.")
    )
    lines = re.findall(r"^[1-5]\. .+$", section, flags=re.MULTILINE)
    report = (RESULTS / "REPORT.md").read_text(encoding="utf-8")

    assert len(lines) == 5
    assert all(line in report for line in lines)
