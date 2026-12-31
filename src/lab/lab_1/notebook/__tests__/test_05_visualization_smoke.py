from __future__ import annotations

import ast
import io
import json
import tokenize
from pathlib import Path

NOTEBOOK_PATH = Path(__file__).resolve().parents[1] / "05_time_series_data_visualization.ipynb"
LAB_DIR = Path(__file__).resolve().parents[2]


def _notebook() -> dict:
    assert NOTEBOOK_PATH.exists(), f"Missing notebook: {NOTEBOOK_PATH}"
    return json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))


def _cells(cell_type: str) -> list[dict]:
    return [cell for cell in _notebook()["cells"] if cell["cell_type"] == cell_type]


def test_05_visualization_header_and_src_imports() -> None:
    header = "".join(_cells("markdown")[0]["source"])
    for field in ("- **Created**:", "- **Last Updated**:", "- **Author**:", "- **Objective**:", "## References"):
        assert field in header
    assert "- **Author**: Tú" in header

    code = "\n".join("".join(cell["source"]) for cell in _cells("code"))
    for module_name in (
        "config_loader",
        "data_loader",
        "visualization",
        "artifact_io",
    ):
        assert f"from {module_name} import" in code


def test_05_visualization_required_headings() -> None:
    headings = "\n".join("".join(cell["source"]) for cell in _cells("markdown"))
    for heading in (
        "## 1. Problem Statement",
        "## 2. Mathematical and Theoretical Foundations",
        "## 4. Line Chart toàn bộ chuỗi",
        "## 5. Rolling Mean và Rolling Std (`window=12`)",
        "## 6. Seasonal Plot theo tháng",
        "## 7. Heatmap Seasonality (`month × year`)",
        "## 10. Kết luận",
    ):
        assert heading in headings, f"Missing heading: {heading}"


def test_05_visualization_executed_cleanly_with_inline_figures() -> None:
    code_cells = _cells("code")
    assert all(cell.get("execution_count") is not None for cell in code_cells)
    outputs = [output for cell in code_cells for output in cell.get("outputs", [])]
    assert not any(output.get("output_type") == "error" for output in outputs)
    assert sum("image/png" in (output.get("data") or {}) for output in outputs) == 4


def test_05_visualization_code_cells_contain_no_comments() -> None:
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


def test_05_visualization_exports_artifacts() -> None:
    code = "\n".join("".join(cell["source"]) for cell in _cells("code"))
    results_dir = LAB_DIR / "results" / "exercise_5_visualization"
    for artifact in (
        "01_full_timeseries_line.png",
        "02_rolling_mean_std_w12.png",
        "03_monthly_seasonal_plot.png",
        "04_seasonality_heatmap_month_year.png",
        "rolling_statistics_w12.csv",
        "seasonality_pivot_month_year.csv",
        "summary.json",
        "REPORT.md",
    ):
        assert artifact in code, f"Notebook does not export: {artifact}"
        assert (results_dir / artifact).exists(), f"Missing artifact on disk: {artifact}"
