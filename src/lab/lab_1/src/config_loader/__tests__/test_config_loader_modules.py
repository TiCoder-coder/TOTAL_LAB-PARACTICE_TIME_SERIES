"""Unit tests for `config_loader` submodules."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import get_lab_dir, load_config, resolve_lab_paths  # noqa: E402
from config_loader.environment import load_env  # noqa: E402
from config_loader.loader import REQUIRED_CONFIG_SECTIONS  # noqa: E402


def test_lab_dir_points_to_lab1_root() -> None:
    assert get_lab_dir() == LAB_DIR
    assert (get_lab_dir() / "config" / "config.yaml").exists()


def test_load_env_returns_env_path_even_when_missing(tmp_path: Path) -> None:
    assert load_env(tmp_path) == tmp_path / ".env"


def test_load_config_requires_all_sections(tmp_path: Path) -> None:
    partial = tmp_path / "config.yaml"
    partial.write_text("dataset: {}\npaths: {}\n", encoding="utf-8")

    with pytest.raises(KeyError) as exc:
        load_config(partial)
    assert "acf_pacf" in str(exc.value)

    with pytest.raises(FileNotFoundError):
        load_config(tmp_path / "missing.yaml")

    not_mapping = tmp_path / "list.yaml"
    not_mapping.write_text("- a\n- b\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(not_mapping)


def test_real_config_has_required_sections() -> None:
    cfg = load_config()
    for section in REQUIRED_CONFIG_SECTIONS:
        assert section in cfg


def test_resolve_lab_paths_structure(tmp_path: Path) -> None:
    cfg = load_config()
    paths = resolve_lab_paths(cfg, tmp_path)

    assert paths["lab_dir"] == tmp_path
    assert paths["raw_csv"].parent == paths["raw_dir"]
    assert paths["clean_csv"].parent == paths["processed_dir"]
    assert paths["raw_csv"].name == cfg["dataset"]["raw_filename"]
    assert paths["clean_csv"].name == cfg["dataset"]["clean_filename"]
