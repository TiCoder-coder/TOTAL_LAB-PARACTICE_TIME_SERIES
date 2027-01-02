from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import pandas as pd
from matplotlib.figure import Figure

LAB_DIR = Path(__file__).resolve().parents[2]
for sub in ("src", ""):
    path = LAB_DIR / sub
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from artifact_io import (
    ensure_exercise_output_dir,
    save_dataframe_csv,
    save_figure,
    save_summary_json,
)
from visualization import plot_series


def test_artifact_io_writes_contract(tmp_path):
    out_dir = ensure_exercise_output_dir(tmp_path / "results", "exercise_1_eda")
    assert out_dir.is_dir()

    series = pd.Series(
        [1.0, 2.0, 3.0],
        index=pd.date_range("2000-01-01", periods=3, freq="MS"),
        name="value",
    )
    fig = plot_series(series, title="Test")
    assert isinstance(fig, Figure)
    assert save_figure(fig, out_dir / "01_test.png", dpi=100, close=True).exists()
    assert save_dataframe_csv(series.to_frame(), out_dir / "table.csv").exists()
    assert save_summary_json({"n_obs": 3}, out_dir / "summary.json").exists()
    assert (out_dir / "summary.json").read_text(encoding="utf-8").strip().endswith("}")
