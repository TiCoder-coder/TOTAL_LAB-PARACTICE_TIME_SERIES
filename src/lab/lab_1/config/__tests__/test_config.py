"""Tests for centralized Lab 1 `config/config.yaml` schema and domain bounds."""

from __future__ import annotations

import sys
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402


def test_config_yaml_contains_all_lab1_sections() -> None:
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    for section in (
        "dataset",
        "paths",
        "acf_pacf",
        "white_noise",
        "decomposition",
        "data_quality",
        "visualization",
    ):
        assert section in cfg


def test_config_acf_pacf_and_dataset_defaults() -> None:
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    assert cfg["dataset"]["kaggle_slug"] == "chirag19/air-passengers"
    assert cfg["dataset"]["freq"] == "MS"
    assert cfg["acf_pacf"]["max_lags"] == 40
    assert cfg["acf_pacf"]["pacf_method"] == "ldb"
    assert cfg["acf_pacf"]["seasonal_period"] == 12
    assert cfg["white_noise"]["n_samples"] == 1000
    assert cfg["visualization"]["rolling_window"] == 12


def test_config_decomposition_defaults() -> None:
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    decomp = cfg["decomposition"]
    assert decomp["seasonal_period"] == 12
    assert isinstance(decomp["stl_robust"], bool)
    assert isinstance(decomp["stl_include_log"], bool)
    assert decomp["classical_model"] in {"additive", "multiplicative"}
    assert len(cfg["visualization"]["figsize_decomposition"]) == 2
    assert len(cfg["visualization"]["figsize_residual_diagnostics"]) == 2
