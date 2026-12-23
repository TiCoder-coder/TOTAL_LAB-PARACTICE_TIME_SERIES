"""YAML configuration reading and schema validation for Lab 1."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from .paths import get_lab_dir

REQUIRED_CONFIG_SECTIONS = ("dataset", "paths", "acf_pacf", "visualization")


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    """Read and validate `config/config.yaml` for Lab 1."""
    resolved_path = config_path or (get_lab_dir() / "config" / "config.yaml")
    if not resolved_path.exists():
        raise FileNotFoundError(f"Config file not found: {resolved_path}")

    with resolved_path.open("r", encoding="utf-8") as fh:
        config = yaml.safe_load(fh)

    if not isinstance(config, dict):
        raise ValueError(f"Expected mapping in config YAML, got {type(config).__name__}")

    missing = [section for section in REQUIRED_CONFIG_SECTIONS if section not in config]
    if missing:
        raise KeyError(f"Missing required config sections: {', '.join(missing)}")

    return config
