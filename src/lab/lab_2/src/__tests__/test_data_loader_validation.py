from pathlib import Path
import sys

import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config_loader import load_config
from data_loader import clean_series


def _cfg():
    return load_config()["datasets"]["dataset1"]


def test_clean_series_rejects_duplicate_dates():
    raw = pd.read_csv("src/lab/lab_2/data/raw/a10.csv")
    raw = pd.concat([raw.iloc[:2], raw], ignore_index=True)
    with pytest.raises(ValueError, match="Duplicate dates"):
        clean_series(raw, _cfg())


def test_clean_series_rejects_missing_month():
    raw = pd.read_csv("src/lab/lab_2/data/raw/a10.csv")
    raw = raw.drop(index=5).reset_index(drop=True)
    with pytest.raises(ValueError, match="Missing months"):
        clean_series(raw, _cfg())


def test_clean_series_rejects_nan_value():
    raw = pd.read_csv("src/lab/lab_2/data/raw/a10.csv")
    raw.loc[10, "value"] = None
    with pytest.raises(ValueError, match="NaN or non-numeric"):
        clean_series(raw, _cfg())


def test_clean_series_rejects_wrong_observation_count():
    raw = pd.read_csv("src/lab/lab_2/data/raw/a10.csv").iloc[:-1]
    with pytest.raises(ValueError, match="Expected 204 observations"):
        clean_series(raw, _cfg())
