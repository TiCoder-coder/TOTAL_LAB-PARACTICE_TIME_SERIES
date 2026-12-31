"""Unit tests for `src/config_loader.py`."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import get_lab_dir, load_config, resolve_lab_paths  # noqa: E402


def test_get_lab_dir_points_to_lab1_root() -> None:
    lab_dir = get_lab_dir()
    assert lab_dir == LAB_DIR
    assert (lab_dir / "config" / "config.yaml").exists()


def test_load_config_missing_file_raises(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_config(tmp_path / "nonexistent.yaml")


def test_load_config_missing_required_section_raises(tmp_path: Path) -> None:
    bad_cfg = tmp_path / "bad.yaml"
    bad_cfg.write_text("dataset:\n  kaggle_slug: test\n", encoding="utf-8")
    with pytest.raises(KeyError):
        load_config(bad_cfg)


def test_resolve_lab_paths_structure(tmp_path: Path) -> None:
    cfg = load_config()
    resolved = resolve_lab_paths(cfg, tmp_path)
    assert resolved["raw_csv"] == tmp_path / "data" / "raw" / "AirPassengers.csv"
    assert resolved["clean_csv"] == tmp_path / "data" / "processed" / "AirPassengers_clean.csv"
    assert resolved["results_dir"] == tmp_path / "results"
