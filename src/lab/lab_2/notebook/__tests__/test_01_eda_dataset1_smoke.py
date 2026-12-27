from pathlib import Path
import sys

import nbformat
import pytest

LAB_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = LAB_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config_loader import load_config


def test_01_eda_notebook_executes_clean():
    notebook_path = LAB_DIR / "notebook" / "01_eda_dataset1.ipynb"
    nb = nbformat.read(notebook_path, as_version=4)
    assert nb.cells[0].cell_type == "markdown"
    header = nb.cells[0].source
    for field in ("Created", "Last Updated", "Author", "Objective", "## References & Consumed Artifacts"):
        assert field in header
    for cell in nb.cells:
        if cell.cell_type == "code":
            assert cell.execution_count is not None
            assert not [out for out in cell.outputs if out.output_type == "error"]
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    assert cfg["datasets"]["dataset1"]["expected_observations"] == 204
