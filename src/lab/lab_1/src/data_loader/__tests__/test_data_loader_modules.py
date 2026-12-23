"""Unit tests for `data_loader` submodules (acquisition / cleaning / profiling)."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
import data_loader  # noqa: E402
from data_loader.acquisition import ensure_raw_dataset  # noqa: E402
from data_loader.cleaning import clean_air_passengers, load_preprocessed_dataset  # noqa: E402
from data_loader.profiling import compare_raw_vs_preprocessed, summarize_univariate_distribution  # noqa: E402


@pytest.fixture(scope="module")
def prepared() -> tuple[dict, pd.DataFrame, pd.DataFrame]:
    cfg = load_config()
    raw_df, clean_df = data_loader.load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    return cfg, raw_df, clean_df


def test_acquisition_is_cache_first(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    cfg = load_config()
    raw_dir = tmp_path / "data" / "raw"
    raw_dir.mkdir(parents=True)
    cached = raw_dir / "AirPassengers.csv"
    cached.write_text("Month,#Passengers\n1949-01,112\n", encoding="utf-8")

    def _forbid(*args: object, **kwargs: object) -> Path:
        raise AssertionError("Kaggle must not be called when cache exists")

    monkeypatch.setattr("data_loader.acquisition._download_from_kaggle", _forbid)
    assert ensure_raw_dataset(cfg, lab_dir=tmp_path) == cached


def test_cleaning_invariants(prepared) -> None:
    _cfg, _raw_df, clean_df = prepared
    assert len(clean_df) == 144
    assert clean_df.index.freqstr == "MS"
    assert int(clean_df.isna().sum().sum()) == 0
    assert not clean_df.index.duplicated().any()


def test_clean_function_is_pure_on_raw_csv(prepared) -> None:
    cfg, _raw_df, clean_df = prepared
    paths = data_loader.load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    raw_csv = Path(LAB_DIR / "data" / "raw" / cfg["dataset"]["raw_filename"])
    again = clean_air_passengers(raw_csv, cfg)
    pd.testing.assert_frame_equal(again, paths[1], check_freq=False)
    pd.testing.assert_frame_equal(again, clean_df, check_freq=False)


def test_profiling_tables_shape(prepared) -> None:
    _cfg, raw_df, clean_df = prepared
    uni = summarize_univariate_distribution(raw_df, "#Passengers")
    comp = compare_raw_vs_preprocessed(raw_df, clean_df)
    assert len(uni) == 10
    assert len(comp) == 6
    assert list(comp.columns) == [
        "Tiêu chí đối chiếu",
        "Dữ liệu gốc (Raw)",
        "Sau tiền xử lý (Cleaned + Normalized)",
    ]


def test_load_preprocessed_matches_prepared(prepared) -> None:
    cfg, _raw_df, clean_df = prepared
    direct = load_preprocessed_dataset(cfg, LAB_DIR)
    assert list(direct.columns) == ["Passengers"]
    assert len(direct) == len(clean_df)
