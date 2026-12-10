"""Unit tests for `src/artifact_io.py`."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from artifact_io import (  # noqa: E402
    ensure_exercise_output_dir,
    save_dataframe_csv,
    save_figure,
    save_summary_json,
)


def test_artifact_io_persists_png_csv_and_json(tmp_path: Path) -> None:
    out_dir = ensure_exercise_output_dir(tmp_path / "results", "exercise_1_acf_pacf")
    assert out_dir.is_dir()

    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [2, 4, 6])
    png_path = save_figure(fig, out_dir / "chart.png", dpi=100, close=True)
    assert png_path.exists() and png_path.stat().st_size > 0

    df = pd.DataFrame({"lag": [0, 1], "ACF": [1.0, 0.948]})
    csv_path = save_dataframe_csv(df, out_dir / "table.csv", index=False)
    assert csv_path.exists()
    loaded_df = pd.read_csv(csv_path)
    assert list(loaded_df.columns) == ["lag", "ACF"]

    json_path = save_summary_json({"n_observations": 144}, out_dir / "summary.json")
    assert json.loads(json_path.read_text(encoding="utf-8"))["n_observations"] == 144
