from pathlib import Path
import sys

import nbformat

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))


def test_02_adf_original_series_notebook_executes_clean():
    notebook_path = LAB_DIR / "notebook" / "02_adf_original_series.ipynb"
    nb = nbformat.read(notebook_path, as_version=4)
    assert nb.cells[0].cell_type == "markdown"
    header = nb.cells[0].source
    for field in ("Created", "Last Updated", "Author", "Objective", "## References & Consumed Artifacts"):
        assert field in header
    code_cells = [cell for cell in nb.cells if cell.cell_type == "code"]
    assert len(code_cells) == 3
    for cell in code_cells:
        assert cell.execution_count is not None
        assert not [out for out in cell.outputs if out.output_type == "error"]
