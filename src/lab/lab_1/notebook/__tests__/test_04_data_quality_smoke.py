from __future__ import annotations

import ast
import io
import json
import tokenize
from pathlib import Path

NOTEBOOK_PATH = Path(__file__).resolve().parents[1] / "04_data_quality.ipynb"
LAB_DIR = Path(__file__).resolve().parents[2]


def _notebook() -> dict:
    assert NOTEBOOK_PATH.exists(), f"Missing notebook: {NOTEBOOK_PATH}"
    return json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))


def _cells(cell_type: str) -> list[dict]:
    return [cell for cell in _notebook()["cells"] if cell["cell_type"] == cell_type]


def test_04_data_quality_header_and_src_imports() -> None:
    header = "".join(_cells("markdown")[0]["source"])
    for field in ("- **Created**:", "- **Last Updated**:", "- **Author**:", "- **Objective**:", "## References"):
        assert field in header

    code = "\n".join("".join(cell["source"]) for cell in _cells("code"))
    for module_name in (
        "config_loader",
        "data_loader",
        "data_quality",
        "visualization",
        "artifact_io",
    ):
        assert f"from {module_name} import" in code


def test_04_data_quality_required_headings() -> None:
    headings = "\n".join("".join(cell["source"]) for cell in _cells("markdown"))
    for heading in (
        "## 1. Problem Statement",
        "## 2. Mathematical and Theoretical Foundations",
        "## 5. Missing Value Simulation",
        "## 6. Forward-fill",
        "## 7. Interpolation",
        "## 8. Fair Imputation Comparison",
        "## 9. Rolling Statistics",
        "## 10. Outlier Detection",
    ):
        assert heading in headings, f"Missing heading: {heading}"


def test_04_data_quality_executed_cleanly_with_inline_figures() -> None:
    code_cells = _cells("code")
    assert all(cell.get("execution_count") is not None for cell in code_cells)
    outputs = [output for cell in code_cells for output in cell.get("outputs", [])]
    assert not any(output.get("output_type") == "error" for output in outputs)
    assert sum("image/png" in (output.get("data") or {}) for output in outputs) >= 5


def test_04_data_quality_code_cells_contain_no_comments() -> None:
    for cell in _cells("code"):
        source = "".join(cell["source"])
        tree = ast.parse(source)
        for node in ast.walk(tree):
            assert not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)), (
                "Explanatory string literal found in code cell"
            )
        comments = [
            token
            for token in tokenize.generate_tokens(io.StringIO(source).readline)
            if token.type == tokenize.COMMENT
        ]
        assert comments == [], f"Comment tokens found in code cell: {comments}"


def test_04_data_quality_exports_artifacts() -> None:
    code = "\n".join("".join(cell["source"]) for cell in _cells("code"))
    results_dir = LAB_DIR / "results" / "exercise_4_data_quality"
    for artifact in (
        "missing_value_comparison.csv",
        "imputation_metrics.csv",
        "rolling_statistics.csv",
        "outlier_diagnostics.csv",
        "treatment_comparison.csv",
        "summary.json",
        "REPORT.md",
    ):
        assert artifact in code, f"Notebook does not export: {artifact}"
        assert (results_dir / artifact).exists(), f"Missing artifact on disk: {artifact}"
