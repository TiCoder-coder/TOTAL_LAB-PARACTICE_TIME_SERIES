"""Unit tests for cache-first data loading and cleaning in `src/data_loader.py`."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
import data_loader  # noqa: E402


def test_ensure_raw_dataset_uses_local_cache_without_kaggle(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = load_config()
    raw_dir = tmp_path / "data" / "raw"
    raw_dir.mkdir(parents=True)
    cached_csv = raw_dir / "AirPassengers.csv"
    cached_csv.write_text("Month,#Passengers\n1949-01,112\n1949-02,118\n", encoding="utf-8")

    def _forbid_kaggle(*args: object, **kwargs: object) -> Path:
        raise AssertionError("Kaggle download should not be called when local cache exists.")

    monkeypatch.setattr(data_loader, "_download_from_kaggle", _forbid_kaggle)
    result = data_loader.ensure_raw_dataset(cfg, lab_dir=tmp_path, force_download=False)
    assert result == cached_csv


def test_clean_air_passengers_invariants() -> None:
    cfg = load_config()
    _, clean_df = data_loader.load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)

    assert len(clean_df) == 144
    assert int(clean_df["Passengers"].isna().sum()) == 0
    assert clean_df.index.freqstr == "MS"
    assert f"{clean_df.index.min():%Y-%m}" == "1949-01"
    assert f"{clean_df.index.max():%Y-%m}" == "1960-12"

    desc = clean_df["Passengers"].describe()
    assert float(desc["mean"]) == pytest.approx(280.30, abs=0.05)
    assert float(desc["min"]) == 104.0
    assert float(desc["max"]) == 622.0
