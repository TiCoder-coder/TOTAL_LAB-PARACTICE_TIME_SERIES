import json
from pathlib import Path
import sys

import pandas as pd

LAB_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = LAB_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config_loader import load_config


def test_exercise_2_adf_original_artifact_contract():
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    out_dir = LAB_DIR / cfg["paths"]["results_dir"] / "exercise_2_adf_original"
    required = ["adf_result.csv", "summary.json", "REPORT.md"]
    for name in required:
        assert (out_dir / name).exists(), f"Missing artifact: {name}"

    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    assert summary["exercise"] == "LAB2-EX2"
    assert summary["dataset"] == "dataset1"
    assert summary["n_obs"] == 204
    assert summary["start"] == "1991-07-01"
    assert summary["end"] == "2008-06-01"
    assert summary["freq"] == "MS"
    assert summary["alpha"] == cfg["adf"]["alpha"]
    assert summary["regression"] == cfg["adf"]["regression"]
    assert summary["autolag"] == cfg["adf"]["autolag"]
    assert summary["maxlag"] == cfg["adf"]["maxlag"]
    for key in ("statistic", "p_value", "used_lag", "n_obs_adf"):
        assert isinstance(summary[key], (int, float))
    assert set(summary["critical_values"]) == {"1%", "5%", "10%"}
    assert summary["is_stationary"] == (summary["p_value"] < summary["alpha"])
    assert summary["is_stationary"] is False
    assert "unit root" in summary["null_hypothesis"]

    csv = pd.read_csv(out_dir / "adf_result.csv")
    assert set(csv["metric"]) >= {
        "adf_statistic",
        "p_value",
        "used_lag",
        "critical_value_5%",
        "is_stationary",
    }
    report = (out_dir / "REPORT.md").read_text(encoding="utf-8")
    for term in ("5W1H", "3.145186", "1.000000", "-2.877040", "H₀", "không dừng"):
        assert term in report
