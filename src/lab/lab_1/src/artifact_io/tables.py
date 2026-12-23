"""Tabular (CSV) and summary (JSON) artifact persistence for Lab 1."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd


def save_dataframe_csv(
    df: pd.DataFrame,
    output_path: Path,
    index: bool = False,
) -> Path:
    """Persist a pandas DataFrame to UTF-8 CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=index, encoding="utf-8")
    return output_path


def save_summary_json(
    summary: dict[str, Any],
    output_path: Path,
) -> Path:
    """Persist a JSON-serializable summary dictionary with readable indentation."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return output_path
