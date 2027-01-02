import json
from pathlib import Path

import nbformat

LAB_DIR = Path(__file__).resolve().parents[2]


def test_05_arima_notebook_executes_clean():
    notebook_path = LAB_DIR / "notebook" / "05_arima_forecast_evaluation.ipynb"
    notebook = nbformat.read(notebook_path, as_version=4)
    nbformat.validate(notebook)
    assert notebook.cells[0].cell_type == "markdown"
    header = notebook.cells[0].source
    for field in ("Created", "Last Updated", "Author", "Objective", "## References & Consumed Artifacts", "Hoàng Văn Hưng"):
        assert field in header
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert len(code_cells) == 6
    for cell in code_cells:
        assert cell.execution_count is not None
        assert not [output for output in cell.outputs if output.output_type == "error"]
        assert not [output for output in cell.outputs if output.get("name") == "stderr"]
        serialized = json.dumps(cell.outputs, ensure_ascii=False)
        assert "C:\\Users" not in serialized
        assert "/Users/" not in serialized
