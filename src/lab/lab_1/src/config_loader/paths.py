"""Lab 1 root discovery and filesystem path resolution."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def get_lab_dir() -> Path:
    """Return the root directory of Lab 1 (`src/lab/lab_1/`)."""
    return Path(__file__).resolve().parents[2]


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
