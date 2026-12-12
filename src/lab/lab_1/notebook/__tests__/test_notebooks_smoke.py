"""Smoke and convention tests for Lab 1 homework notebooks in `notebook/`."""

from __future__ import annotations

import json
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[2]
NOTEBOOK_PATH = LAB_DIR / "notebook" / "01_acf_pacf.ipynb"


def test_01_acf_pacf_header_and_src_imports() -> None:
    assert NOTEBOOK_PATH.exists()
    assert not (LAB_DIR / "notebook" / "lab1_exercise1_acf_pacf.ipynb").exists()

    nb = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    first_cell = nb["cells"][0]
    assert first_cell["cell_type"] == "markdown"
    header_text = "".join(first_cell["source"])
    for field in ("- **Created**:", "- **Last Updated**:", "- **Author**:", "- **Objective**:", "## References"):
        assert field in header_text

    code_sources = "\n".join(
        "".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"
    )
    for module_name in (
        "config_loader",
        "data_loader",
        "autocorrelation",
        "visualization",
        "artifact_io",
    ):
        assert module_name in code_sources
    assert "exercise_1_acf_pacf" not in code_sources or "results" in code_sources


def test_01_acf_pacf_executed_cleanly_with_inline_figures() -> None:
    nb = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
    assert len(code_cells) >= 6
    assert all(c.get("execution_count") is not None for c in code_cells)

    has_errors = any(
        o.get("output_type") == "error"
        for c in code_cells
        for o in c.get("outputs", [])
    )
    assert not has_errors

    inline_png_count = sum(
        1
        for c in code_cells
        for o in c.get("outputs", [])
        if "image/png" in (o.get("data") or {})
    )
    assert inline_png_count == 3
