from pathlib import Path
from typing import Any


def get_lab_dir() -> Path:
    return Path(__file__).resolve().parents[2]


def resolve_lab_paths(
    config: dict[str, Any], lab_dir: Path | None = None
) -> dict[str, Path]:
    base_dir = lab_dir or get_lab_dir()
    paths_cfg = config["paths"]
    raw_dir = base_dir / paths_cfg["raw_dir"]
    processed_dir = base_dir / paths_cfg["processed_dir"]
    results_dir = base_dir / paths_cfg["results_dir"]
    return {
        "lab_dir": base_dir,
        "raw_dir": raw_dir,
        "processed_dir": processed_dir,
        "results_dir": results_dir,
    }
