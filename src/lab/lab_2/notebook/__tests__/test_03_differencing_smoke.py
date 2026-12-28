from pathlib import Path
import json
import sys

import nbformat
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))


def test_03_differencing_notebook_executes_clean():
    notebook = nbformat.read(LAB_DIR / "notebook" / "03_differencing_adf.ipynb", as_version=4)
    nbformat.validate(notebook)
    assert notebook.cells[0].cell_type == "markdown"
    assert "## References & Consumed Artifacts" in notebook.cells[0].source
    assert "**Author**: Võ Anh Nhật" in notebook.cells[0].source
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert len(code_cells) == 3
    for cell in code_cells:
        assert cell.execution_count is not None
        assert not [output for output in cell.outputs if output.output_type == "error"]


def test_ex3_handoff_matches_diagnostics_on_a10():
    output = LAB_DIR / "results" / "exercise_3_differencing"
    summary = json.loads((output / "summary.json").read_text())
    assert all((output / name).stat().st_size > 0 for name in summary["artifacts"])
    assert summary["n_obs_differenced"] == 203
    assert summary["adf_only_d"] == 2
    assert summary["recommended_d"] is None
    assert summary["decision_status"] == "inconclusive"
    assert summary["candidate_d"] == [1, 2]

    adf = pd.read_csv(output / "adf_by_d.csv").set_index("d")
    assert adf.loc[1, "adf_p_value"] == pytest.approx(0.1166534, rel=1e-5)
    assert adf.loc[2, "adf_p_value"] < 0.05
    assert (adf.loc[[1, 2], "kpss_relation"] == ">").all()
    checks = pd.read_csv(output / "adf_residual_checks.csv")
    baseline = checks.loc[checks["baseline"] & (checks["horizon"] == 12)].set_index("d")
    assert baseline.loc[1, "residual_acf"] == pytest.approx(-0.206734, abs=1e-5)
    assert baseline.loc[2, "residual_acf"] == pytest.approx(-0.234725, abs=1e-5)
    assert (baseline.loc[[1, 2], "bg_f_p"] < 0.05).all()

    comparison = pd.read_csv(output / "overdifferencing.csv").set_index("d")
    assert comparison["n_obs"].tolist() == [202, 202, 202]
    assert comparison.loc[2, "possible_overdifferencing"]
    assert not comparison.loc[1, "possible_overdifferencing"]
