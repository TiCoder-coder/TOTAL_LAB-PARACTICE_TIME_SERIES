from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from settings_loader import get_presentation_dir, load_airpassengers, load_settings, resolve_paths


def test_p1_load_settings_rejects_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_settings(tmp_path / "missing.yaml")


def test_p1_load_settings_rejects_missing_section(tmp_path: Path) -> None:
    broken = tmp_path / "broken.yaml"
    broken.write_text("lab1:\n  lab_dir: x\n", encoding="utf-8")
    with pytest.raises(KeyError):
        load_settings(broken)


def test_p1_resolve_paths_points_into_results() -> None:
    settings = load_settings()
    paths = resolve_paths(settings)
    assert paths["part1_dir"] == get_presentation_dir() / "results" / "part_1_lstm_transformer"
    assert paths["checkpoints_dir"].parent == paths["part1_dir"]
    assert paths["lab1_dir"].name == "lab_1"
    assert (paths["lab1_dir"] / "config" / "config.yaml").exists()


def test_p1_load_airpassengers_returns_monthly_series() -> None:
    series = load_airpassengers(load_settings())
    assert isinstance(series.index, pd.DatetimeIndex)
    assert len(series) == 144
    assert series.index.freqstr == "MS"
    assert str(series.index[0].date()) == "1949-01-01"
    assert str(series.index[-1].date()) == "1960-12-01"
    assert series.isna().sum() == 0
