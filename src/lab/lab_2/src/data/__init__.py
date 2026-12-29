from pathlib import Path
from typing import Any

import pandas as pd

from .acquisition import ensure_raw_dataset
from .cleaning import clean_series


def load_series(
    config: dict[str, Any],
    dataset_key: str,
    lab_dir: Path | None = None,
) -> pd.Series:
    if dataset_key not in config["datasets"]:
        raise KeyError(f"Unknown dataset key: {dataset_key}")
    cache_path = ensure_raw_dataset(config, dataset_key, lab_dir)
    raw_df = pd.read_csv(cache_path)
    return clean_series(raw_df, config["datasets"][dataset_key])


def load_raw_dataframe(
    config: dict[str, Any],
    dataset_key: str,
    lab_dir: Path | None = None,
) -> pd.DataFrame:
    if dataset_key not in config["datasets"]:
        raise KeyError(f"Unknown dataset key: {dataset_key}")
    cache_path = ensure_raw_dataset(config, dataset_key, lab_dir)
    return pd.read_csv(cache_path)
