from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[1]
RESULTS = LAB_DIR / "results" / "exercise_3_decomposition"
NOTEBOOK_PATH = LAB_DIR / "notebook" / "03_decomposition.ipynb"


def test_exercise_3_deliverables_complete_and_consistent() -> None:
    expected = (
        "01_stl_decomposition.png",
        "02_classical_decomposition.png",
        "03_residual_diagnostics.png",
        "decomposition_components.csv",
        "summary.json",
        "REPORT.md",
    )
    for filename in expected:
        path = RESULTS / filename
        assert path.exists() and path.stat().st_size > 0, f"Missing deliverable: {path}"

    components = pd.read_csv(RESULTS / "decomposition_components.csv")
    summary = json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))

    assert len(components) == 144
    assert components["Month"].iloc[0] == "1949-01-01"
    assert components["Month"].iloc[-1] == "1960-12-01"
    assert int(components["stl_log_resid"].isna().sum()) == 0
    assert int(components["classical_trend"].isna().sum()) == 12
    assert int(components["classical_resid"].isna().sum()) == 12
    for removed_col in ("stl_trend", "stl_seasonal", "stl_resid"):
        assert removed_col not in components.columns

    stl_log_sum = (
        components["stl_log_trend"] + components["stl_log_seasonal"] + components["stl_log_resid"]
    )
    assert np.allclose(np.exp(stl_log_sum.to_numpy()), components["observed"].to_numpy(), atol=1e-8)

    assert summary["exercise"] == "LAB1-EX3"
    assert summary["n_observations"] == 144
    assert set(summary["methods"].keys()) == {"stl_log", "classical_multiplicative"}
    assert summary["methods"]["stl_log"]["strengths"]["trend_strength"] == pytest.approx(0.9961, abs=1e-4)
    assert summary["methods"]["stl_log"]["strengths"]["seasonal_strength"] == pytest.approx(0.9593, abs=1e-4)
    assert summary["methods"]["classical_multiplicative"]["strengths"]["seasonal_strength"] == pytest.approx(0.9337, abs=1e-4)
    assert summary["methods"]["classical_multiplicative"]["residual_diagnostics"]["n_observations"] == 132


def test_exercise_3_report_contains_required_metrics_and_conclusions() -> None:
    report = (RESULTS / "REPORT.md").read_text(encoding="utf-8")
    for token in (
        "[STATUS: COMPLETED]",
        "5W1H",
        "0.9961",
        "0.9593",
        "0.9337",
        "4/40",
        "15/40",
        "22.66%",
        "19.88%",
        "01_stl_decomposition.png",
        "02_classical_decomposition.png",
        "03_residual_diagnostics.png",
    ):
        assert token in report

    notebook_text = "".join(
        "".join(cell["source"])
        for cell in json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))["cells"]
        if cell["cell_type"] == "markdown"
    )
    assert "0.9961" in notebook_text
    assert "0.9593" in notebook_text
    assert "15/40" in notebook_text
