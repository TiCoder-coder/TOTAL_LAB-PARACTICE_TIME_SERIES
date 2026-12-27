from pathlib import Path
import sys

import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config_loader import get_lab_dir, load_config, resolve_lab_paths
from data_loader import load_raw_dataframe, load_series


def test_dataset1_series_contract_from_cache():
    cfg = load_config()
    series = load_series(cfg, "dataset1")
    assert len(series) == 204
    assert series.index[0] == pd.Timestamp("1991-07-01")
    assert series.index[-1] == pd.Timestamp("2008-06-01")
    assert series.index.freqstr == "MS"
    assert series.dtype == "float64"
    assert series.name == "value"
    assert not series.isna().any()


def test_dataset1_cache_is_complete():
    cfg = load_config()
    lab_dir = get_lab_dir()
    cache_path = resolve_lab_paths(cfg, lab_dir)["raw_dir"] / "a10.csv"
    assert cache_path.exists()
    load_series(cfg, "dataset1")
    assert cache_path.stat().st_size > 0
    assert not cache_path.with_name(cache_path.name + ".part").exists()


def test_dataset2_from_lab1_source():
    cfg = load_config()
    series = load_series(cfg, "dataset2")
    assert len(series) == 144
    assert series.index[0] == pd.Timestamp("1949-01-01")
    assert series.index[-1] == pd.Timestamp("1960-12-01")
    assert series.index.freqstr == "MS"
    assert series.dtype == "float64"
    assert not series.isna().any()


def test_load_raw_dataframe_and_unknown_key():
    cfg = load_config()
    raw = load_raw_dataframe(cfg, "dataset1")
    assert list(raw.columns) == ["date", "value"]
    assert list(load_raw_dataframe(cfg, "dataset2").columns) == ["Month", "#Passengers"]
    with pytest.raises(KeyError, match="Unknown dataset key"):
        load_series(cfg, "dataset3")
