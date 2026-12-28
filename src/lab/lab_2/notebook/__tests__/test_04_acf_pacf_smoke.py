from pathlib import Path

import nbformat

LAB_DIR = Path(__file__).resolve().parents[2]


def test_04_acf_pacf_notebook_executes_clean():
    notebook = nbformat.read(LAB_DIR / "notebook" / "04_acf_pacf_order.ipynb", as_version=4)
    assert notebook.cells[0].cell_type == "markdown"
    header = notebook.cells[0].source
    for field in ("Created", "Last Updated", "Author", "Objective", "## References & Consumed Artifacts"):
        assert field in header
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert len(code_cells) == 4
    for cell in code_cells:
        assert cell.execution_count is not None
        assert not [output for output in cell.outputs if output.output_type == "error"]
        assert not [output for output in cell.outputs if output.get("name") == "stderr"]
