import copy
from pathlib import Path

import pytest

import sys

SRC_DIR = Path(__file__).resolve().parents[2] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config_loader import get_lab_dir, load_config, resolve_lab_paths, validate_config


def test_load_config_contains_required_sections():
    cfg = load_config()
    assert cfg["split"]["test_ratio"] == 0.2
    assert cfg["seasonal"]["period"] == 12
    assert cfg["seasonal"]["d"] == 1
    assert cfg["seasonal"]["D"] == 1
    assert cfg["random_seed"] == 42
    assert cfg["download"]["retries"] == 5
    assert cfg["download"]["timeout_seconds"] == 60
    assert cfg["datasets"]["dataset1"]["url"].endswith("/a10.csv")
    assert cfg["datasets"]["dataset2"]["path"].endswith("src/lab/lab_1/data/raw/AirPassengers.csv")
    assert cfg["seasonal"]["test_start"] == "1960-01-01"


def test_validate_config_raises_on_missing_key():
    cfg = copy.deepcopy(load_config())
    del cfg["adf"]["alpha"]
    with pytest.raises(KeyError, match="adf.alpha"):
        validate_config(cfg)


def test_validate_config_raises_on_non_mapping():
    with pytest.raises(ValueError, match="Expected mapping"):
        validate_config([])


def test_resolve_lab_paths():
    cfg = load_config()
    lab_dir = get_lab_dir()
    paths = resolve_lab_paths(cfg, lab_dir)
    assert paths["raw_dir"] == lab_dir / "data/raw"
    assert paths["results_dir"] == lab_dir / "results"
