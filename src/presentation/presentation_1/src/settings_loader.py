from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REQUIRED_SECTIONS = (
    "lab1",
    "paths",
    "data",
    "features",
    "training",
    "models",
    "benchmark",
    "visualization",
    "part2",
)


def get_presentation_dir() -> Path:
    return Path(__file__).resolve().parents[1]


def load_settings(config_path: Path | None = None) -> dict[str, Any]:
    resolved = config_path or (get_presentation_dir() / "config" / "config.yaml")
    if not resolved.exists():
        raise FileNotFoundError(f"Config file not found: {resolved}")
    with resolved.open("r", encoding="utf-8") as handle:
        settings = yaml.safe_load(handle)
    if not isinstance(settings, dict):
        raise ValueError(f"Expected mapping in config YAML, got {type(settings).__name__}")
    missing = [name for name in REQUIRED_SECTIONS if name not in settings]
    if missing:
        raise KeyError(f"Missing required config sections: {', '.join(missing)}")
    return settings


def resolve_paths(settings: dict[str, Any], base_dir: Path | None = None) -> dict[str, Path]:
    root = base_dir or get_presentation_dir()
    paths_cfg = settings["paths"]
    lab_dir = (root / settings["lab1"]["lab_dir"]).resolve()
    results_dir = root / paths_cfg["results_dir"]
    part1_dir = results_dir / paths_cfg["part1_subdir"]
    return {
        "presentation_dir": root,
        "lab1_dir": lab_dir,
        "lab1_src_dir": lab_dir / "src",
        "lab1_results_dir": lab_dir / "results",
        "results_dir": results_dir,
        "part1_dir": part1_dir,
        "part2_dir": results_dir / paths_cfg["part2_subdir"],
        "checkpoints_dir": part1_dir / paths_cfg["checkpoints_subdir"],
        "live_demo_dir": part1_dir / paths_cfg["live_demo_subdir"],
    }


def register_lab1_modules(settings: dict[str, Any], base_dir: Path | None = None) -> Path:
    lab1_src = resolve_paths(settings, base_dir)["lab1_src_dir"]
    if not lab1_src.exists():
        raise FileNotFoundError(f"Lab 1 src directory not found: {lab1_src}")
    if str(lab1_src) not in sys.path:
        sys.path.insert(0, str(lab1_src))
    return lab1_src


def load_airpassengers(settings: dict[str, Any], base_dir: Path | None = None) -> pd.Series:
    register_lab1_modules(settings, base_dir)
    from config_loader import load_config as load_lab1_config
    from data_loader import load_preprocessed_dataset

    lab1_dir = resolve_paths(settings, base_dir)["lab1_dir"]
    lab1_config = load_lab1_config(lab1_dir / "config" / "config.yaml")
    frame = load_preprocessed_dataset(lab1_config, lab1_dir)
    value_column = lab1_config["dataset"].get("value_column", "Passengers")
    series = frame[value_column].astype(float)
    series.name = value_column
    return series
