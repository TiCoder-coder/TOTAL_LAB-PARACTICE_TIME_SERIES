from pathlib import Path

import pytest

from config_loader import get_lab_dir, load_config, resolve_lab_paths, validate_config


def test_load_config_has_lab2_sources():
    config = load_config()
    assert config["datasets"]["dataset1"]["url"].endswith("/a10.csv")
    assert config["datasets"]["dataset2"]["path"].endswith("AirPassengers.csv")
    assert config["seasonal"]["test_start"] == "1960-01-01"


def test_validate_config_reports_missing_nested_key():
    config = load_config()
    del config["datasets"]["dataset1"]["date_column"]
    with pytest.raises(KeyError, match="datasets.dataset1.date_column"):
        validate_config(config)


def test_resolve_lab_paths_returns_paths_under_lab_dir():
    config = load_config()
    paths = resolve_lab_paths(config)
    assert paths["lab_dir"] == get_lab_dir()
    assert paths["raw_dir"] == Path(get_lab_dir(), "data/raw")
    assert paths["results_dir"] == Path(get_lab_dir(), "results")
