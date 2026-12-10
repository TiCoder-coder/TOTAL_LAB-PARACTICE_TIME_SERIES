"""Centralized configuration and path loader for Lab 1."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

REQUIRED_CONFIG_SECTIONS = ("dataset", "paths", "acf_pacf", "visualization")


def get_lab_dir() -> Path:
    """Return the root directory of Lab 1 (`src/lab/lab_1/`)."""
    return Path(__file__).resolve().parents[1]


def load_env(lab_dir: Path | None = None) -> Path:
    """Load Lab 1 local `.env` into process environment if `python-dotenv` is installed."""
    target_dir = lab_dir or get_lab_dir()
    env_path = target_dir / ".env"
    try:
        from dotenv import load_dotenv

        if env_path.exists():
            load_dotenv(env_path)
    except ImportError:
        pass
    return env_path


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


def resolve_lab_paths(
    config: dict[str, Any], lab_dir: Path | None = None
) -> dict[str, Path]:
    """Resolve data and results filesystem paths relative to `lab_dir`."""
    base_dir = lab_dir or get_lab_dir()
    paths_cfg = config["paths"]
    dataset_cfg = config["dataset"]

    raw_dir = base_dir / paths_cfg["raw_dir"]
    processed_dir = base_dir / paths_cfg["processed_dir"]
    results_dir = base_dir / paths_cfg["results_dir"]

    return {
        "lab_dir": base_dir,
        "raw_dir": raw_dir,
        "processed_dir": processed_dir,
        "results_dir": results_dir,
        "raw_csv": raw_dir / dataset_cfg["raw_filename"],
        "clean_csv": processed_dir / dataset_cfg["clean_filename"],
    }
