import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

LAB_DIR = Path(__file__).resolve().parents[2]
NB_PATH = LAB_DIR / "notebook" / "06_sarima_advanced.ipynb"


def test_06_sarima_notebook_executes_cleanly() -> None:
    with open(NB_PATH, encoding="utf-8") as handle:
        notebook = nbformat.read(handle, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=120,
        kernel_name="python3",
        resources={"metadata": {"path": str(NB_PATH.parent)}},
    )
    executed = client.execute()
    for cell in executed.cells:
        if cell.cell_type == "code":
            for output in cell.get("outputs", []):
                assert output.get("output_type") != "error", f"Cell error: {output}"
