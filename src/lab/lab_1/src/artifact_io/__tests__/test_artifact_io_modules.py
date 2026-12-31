"""Unit tests for `artifact_io` submodules."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from artifact_io.directories import ensure_exercise_output_dir  # noqa: E402
from artifact_io.figures import save_figure  # noqa: E402
from artifact_io.tables import save_dataframe_csv, save_summary_json  # noqa: E402


def test_ensure_output_dir_is_idempotent(tmp_path: Path) -> None:
    first = ensure_exercise_output_dir(tmp_path / "results", "exercise_1_acf_pacf")
    second = ensure_exercise_output_dir(tmp_path / "results", "exercise_1_acf_pacf")
    assert first == second == tmp_path / "results" / "exercise_1_acf_pacf"
    assert first.is_dir()


def test_save_figure_png(tmp_path: Path) -> None:
    fig, ax = plt.subplots()
    ax.plot([0, 1, 2], [0, 1, 4])
    out = save_figure(fig, tmp_path / "nested" / "fig.png", dpi=72, close=True)
    assert out.exists() and out.stat().st_size > 0
    assert not plt.fignum_exists(fig.number)


def test_save_csv_and_json_roundtrip(tmp_path: Path) -> None:
    df = pd.DataFrame({"lag": [1, 2], "ACF": [0.5, -0.25]})
    csv_path = save_dataframe_csv(df, tmp_path / "table.csv")
    pd.testing.assert_frame_equal(pd.read_csv(csv_path), df)

    payload = {"dataset": "air-passengers", "ghi chú": "tiếng Việt"}
    json_path = save_summary_json(payload, tmp_path / "summary.json")
    assert json.loads(json_path.read_text(encoding="utf-8")) == payload
    assert json_path.read_text(encoding="utf-8").endswith("\n")
