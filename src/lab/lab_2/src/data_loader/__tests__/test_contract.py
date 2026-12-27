from pathlib import Path

import pandas as pd
import pytest

from config_loader import load_config
from data_loader import load_raw_dataframe, load_series


def test_dataset1_series_contract():
    config = load_config()
    series = load_series(config, "dataset1")
    assert len(series) == 204
    assert series.index[0] == pd.Timestamp("1991-07-01")
    assert series.index[-1] == pd.Timestamp("2008-06-01")
    assert series.index.freqstr == "MS"
    assert series.dtype == "float64"
    assert not series.isna().any()


def test_dataset2_uses_lab1_file():
    config = load_config()
    series = load_series(config, "dataset2")
    source = Path(config["datasets"]["dataset2"]["path"])
    assert source.name == "AirPassengers.csv"
    assert len(series) == 144
    assert series.index[0] == pd.Timestamp("1949-01-01")
    assert series.index[-1] == pd.Timestamp("1960-12-01")


def test_raw_dataframe_preserves_source_columns():
    config = load_config()
    assert list(load_raw_dataframe(config, "dataset1").columns) == ["date", "value"]
    assert list(load_raw_dataframe(config, "dataset2").columns) == ["Month", "#Passengers"]


def test_unknown_dataset_is_rejected():
    with pytest.raises(KeyError, match="Unknown dataset key"):
        load_series(load_config(), "dataset3")
