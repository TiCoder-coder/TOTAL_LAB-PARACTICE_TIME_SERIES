import json
from pathlib import Path
import sys

import pandas as pd

LAB_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = LAB_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config_loader import load_config


def test_exercise_1_eda_artifact_contract():
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    out_dir = LAB_DIR / cfg["paths"]["results_dir"] / "exercise_1_eda"
    required = [
        "01_original_series.png",
        "02_rolling_statistics.png",
        "03_monthly_profile.png",
        "eda_descriptive_stats.csv",
        "monthly_profile.csv",
        "yearly_mean.csv",
        "summary.json",
        "REPORT.md",
    ]
    for name in required:
        assert (out_dir / name).exists(), f"Missing artifact: {name}"

    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    assert summary["exercise"] == "LAB2-EX1"
    assert summary["author"] == "Truong Hoai Tu"
    assert summary["n_obs"] == 204
    assert summary["start"] == "1991-07-01"
    assert summary["end"] == "2008-06-01"
    assert summary["freq"] == "MS"
    assert summary["rolling_window"] == cfg["eda"]["rolling_window"]
    for key in ("mean", "std", "first_12m_mean", "last_12m_mean", "acf_lag_1", "acf_lag_12"):
        assert isinstance(summary[key], float)

    monthly = pd.read_csv(out_dir / "monthly_profile.csv")
    assert len(monthly) == 12
    report = (out_dir / "REPORT.md").read_text(encoding="utf-8")
    for term in ("5W1H", "3.4945", "23.1710", "14.1715", "8.6128", "0.9289"):
        assert term in report
