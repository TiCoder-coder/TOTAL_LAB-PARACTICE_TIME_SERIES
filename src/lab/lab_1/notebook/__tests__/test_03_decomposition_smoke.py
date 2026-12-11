from __future__ import annotations

import json
from pathlib import Path

NOTEBOOK_PATH = Path(__file__).resolve().parents[1] / "03_decomposition.ipynb"


def _cells(cell_type: str) -> list[dict]:
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    return [cell for cell in notebook["cells"] if cell["cell_type"] == cell_type]


def test_03_decomposition_header_and_src_imports() -> None:
    header = "".join(_cells("markdown")[0]["source"])
    for field in ("- **Created**:", "- **Last Updated**:", "- **Author**:", "- **Objective**:", "## References"):
        assert field in header
    assert "Hưng" in header

    code = "\n".join("".join(cell["source"]) for cell in _cells("code"))
    for module_name in (
        "config_loader",
        "data_loader",
        "decomposition",
        "visualization",
        "artifact_io",
    ):
        assert f"from {module_name} import" in code


def test_03_decomposition_executed_cleanly_with_inline_figures() -> None:
    code_cells = _cells("code")
    assert len(code_cells) >= 4
    assert all(cell.get("execution_count") is not None for cell in code_cells)
    outputs = [output for cell in code_cells for output in cell.get("outputs", [])]
    assert not any(output.get("output_type") == "error" for output in outputs)
    assert sum("image/png" in (output.get("data") or {}) for output in outputs) == 3
