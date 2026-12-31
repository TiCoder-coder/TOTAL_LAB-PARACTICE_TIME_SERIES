"""Timestamp normalization, monthly frequency enforcement, and processed dataset loading."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from config_loader import get_lab_dir, resolve_lab_paths

from .acquisition import ensure_raw_dataset


def clean_air_passengers(
    raw_csv_path: Path, config: dict[str, Any]
) -> pd.DataFrame:
    """Clean raw AirPassengers CSV into a monthly-start (`MS`) indexed DataFrame."""
    dataset_cfg = config["dataset"]
    date_format = dataset_cfg.get("date_format", "%Y-%m")
    freq = dataset_cfg.get("freq", "MS")
    index_col_name = dataset_cfg.get("index_column", "Month")
    value_col_name = dataset_cfg.get("value_column", "Passengers")

    df = pd.read_csv(raw_csv_path)
    df.columns = [c.strip() for c in df.columns]

    month_col = next(
        c for c in df.columns if "month" in c.lower() or "date" in c.lower()
    )
    raw_val_col = next(c for c in df.columns if c != month_col)

    df[month_col] = pd.to_datetime(df[month_col], format=date_format)
    df[raw_val_col] = pd.to_numeric(df[raw_val_col], errors="coerce")

    df = df.rename(columns={raw_val_col: value_col_name}).sort_values(month_col)
    df = df.set_index(month_col)
    df.index = df.index.to_period("M").to_timestamp(how="start")
    df = df[~df.index.duplicated(keep="first")].sort_index().asfreq(freq)
    df.index.name = index_col_name
    return df[[value_col_name]]


def load_or_prepare_dataset(
    config: dict[str, Any],
    lab_dir: Path | None = None,
    force_download: bool = False,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Ensure raw CSV exists (cache-first), clean series, save `data/processed/`, and return `(raw_df, clean_df)`."""
    base_dir = lab_dir or get_lab_dir()
    paths = resolve_lab_paths(config, base_dir)
    raw_csv = ensure_raw_dataset(config, base_dir, force_download=force_download)

    raw_df = pd.read_csv(raw_csv)
    clean_df = clean_air_passengers(raw_csv, config)

    paths["processed_dir"].mkdir(parents=True, exist_ok=True)
    clean_df.to_csv(paths["clean_csv"])
    return raw_df, clean_df


def load_preprocessed_dataset(
    config: dict[str, Any],
    lab_dir: Path | None = None,
) -> pd.DataFrame:
    """Load the already-preprocessed `AirPassengers_clean.csv` series directly (preparing it if absent)."""
    base_dir = lab_dir or get_lab_dir()
    paths = resolve_lab_paths(config, base_dir)
    clean_csv = paths["clean_csv"]
    dataset_cfg = config["dataset"]
    index_col = dataset_cfg.get("index_column", "Month")
    value_col = dataset_cfg.get("value_column", "Passengers")
    freq = dataset_cfg.get("freq", "MS")

    if clean_csv.exists() and clean_csv.stat().st_size > 0:
        clean_df = pd.read_csv(clean_csv, parse_dates=[index_col]).set_index(index_col)
        clean_df.index = clean_df.index.to_period("M").to_timestamp(how="start")
        clean_df = clean_df.sort_index().asfreq(freq)
        clean_df.index.name = index_col
        return clean_df[[value_col]]

    _, clean_df = load_or_prepare_dataset(config, base_dir, force_download=False)
    return clean_df
