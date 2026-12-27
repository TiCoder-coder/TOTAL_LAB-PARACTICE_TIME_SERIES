from pathlib import Path
import sys

import nbformat

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))


def test_03_differencing_notebook_executes_clean():
    notebook = nbformat.read(LAB_DIR / "notebook" / "03_differencing_adf.ipynb", as_version=4)
    assert notebook.cells[0].cell_type == "markdown"
    assert "## References & Consumed Artifacts" in notebook.cells[0].source
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert len(code_cells) == 3
    for cell in code_cells:
        assert cell.execution_count is not None
        assert not [output for output in cell.outputs if output.output_type == "error"]
