"""Standardized artifact persistence helpers (PNG, CSV, JSON) for Lab 1.

Public API (unchanged from the former `artifact_io.py`):
`ensure_exercise_output_dir`, `save_figure`, `save_dataframe_csv`, `save_summary_json`.
"""

from .directories import ensure_exercise_output_dir
from .figures import save_figure
from .tables import save_dataframe_csv, save_summary_json

__all__ = [
    "ensure_exercise_output_dir",
    "save_dataframe_csv",
    "save_figure",
    "save_summary_json",
]
