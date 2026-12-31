"""Output directory creation for Lab 1 exercise artifacts."""

from __future__ import annotations

from pathlib import Path


def ensure_exercise_output_dir(results_dir: Path, exercise_subdir: str) -> Path:
    """Ensure `results/<exercise_subdir>/` exists and return its Path."""
    out_dir = results_dir / exercise_subdir
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir
