"""Cache-first dataset acquisition and cleaning for Lab 1."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from config_loader import get_lab_dir, load_env, resolve_lab_paths


def _download_from_kaggle(kaggle_slug: str, raw_filename: str, lab_dir: Path) -> Path:
    """Download dataset via KaggleHub using Lab 1 `.env` credentials."""
    load_env(lab_dir)
    try:
        import kagglehub
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError(
            "Chưa cài `kagglehub`. Chạy: pip install -r src/lab/lab_1/requirements.txt"
        ) from exc

    try:
        downloaded_dir = Path(kagglehub.dataset_download(kaggle_slug))
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(
            "Tải dữ liệu từ Kaggle API thất bại.\n"
            f"  Chi tiết lỗi: {exc}\n"
            "  -> Kiểm tra file `src/lab/lab_1/.env` (KAGGLE_API_TOKEN hoặc KAGGLE_USERNAME/KAGGLE_KEY)\n"
            "  -> Xem hướng dẫn tại `docs/description&report/lab1/ENV_SETUP_GUIDE.md`."
        ) from exc

    csv_files = list(downloaded_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            f"Không tìm thấy file CSV nào trong thư mục Kaggle tải về: {downloaded_dir}"
        )

    return next(
        (p for p in csv_files if p.name.lower() == raw_filename.lower()),
        csv_files[0],
    )


def ensure_raw_dataset(
    config: dict[str, Any],
    lab_dir: Path | None = None,
    force_download: bool = False,
) -> Path:
    """Return local `data/raw/AirPassengers.csv` (cache-first), downloading via Kaggle API only when absent."""
    base_dir = lab_dir or get_lab_dir()
    paths = resolve_lab_paths(config, base_dir)
    raw_csv = paths["raw_csv"]
    raw_csv.parent.mkdir(parents=True, exist_ok=True)

    if raw_csv.exists() and raw_csv.stat().st_size > 0 and not force_download:
        return raw_csv

    dataset_cfg = config["dataset"]
    downloaded_csv = _download_from_kaggle(
        kaggle_slug=dataset_cfg["kaggle_slug"],
        raw_filename=dataset_cfg["raw_filename"],
        lab_dir=base_dir,
    )
    raw_csv.write_bytes(downloaded_csv.read_bytes())
    return raw_csv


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
