"""Cache-first dataset acquisition and cleaning for Lab 1."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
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
            "  -> Xem hướng dẫn tại `docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md`."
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


def summarize_univariate_distribution(
    df: pd.DataFrame, col: str
) -> pd.DataFrame:
    """Compute univariate distribution metrics (location, spread, skewness, kurtosis, IQR bounds)."""
    s = pd.to_numeric(df[col], errors="coerce").dropna().astype(float)
    q25, median, q75 = np.percentile(s, [25, 50, 75])
    iqr = float(q75 - q25)
    lower_fence = float(q25 - 1.5 * iqr)
    upper_fence = float(q75 + 1.5 * iqr)
    mean_val = float(s.mean())
    std_val = float(s.std(ddof=1))
    outliers = int(((s < lower_fence) | (s > upper_fence)).sum())

    rows = [
        ("Số quan sát hợp lệ", f"{len(s)}"),
        ("Trung bình (Mean)", f"{mean_val:.2f}"),
        ("Trung vị (Median / Q50)", f"{median:.2f}"),
        ("Độ lệch chuẩn (Std)", f"{std_val:.2f}"),
        ("Hệ số biến thiên (CV%)", f"{std_val / mean_val * 100.0:.2f}%"),
        ("Nhỏ nhất (Min) — Lớn nhất (Max)", f"{s.min():.0f} — {s.max():.0f}"),
        ("Tứ phân vị Q25 — Q75 (IQR)", f"{q25:.2f} — {q75:.2f} (IQR = {iqr:.2f})"),
        ("Độ lệch phân phối (Skewness)", f"{float(s.skew()):.4f}"),
        ("Độ nhọn phân phối (Kurtosis)", f"{float(s.kurt()):.4f}"),
        ("Ngưỡng IQR [Q25 - 1.5*IQR, Q75 + 1.5*IQR]", f"[{lower_fence:.2f}, {upper_fence:.2f}] (Ngoại lệ: {outliers})"),
    ]
    return pd.DataFrame(rows, columns=["Chỉ tiêu phân phối đơn biến", "Giá trị"])


def compare_raw_vs_preprocessed(
    raw_df: pd.DataFrame,
    clean_df: pd.DataFrame,
    raw_value_col: str = "#Passengers",
    clean_value_col: str = "Passengers",
) -> pd.DataFrame:
    """Build a side-by-side structural and statistical comparison between raw and preprocessed data."""
    raw_vals = pd.to_numeric(raw_df[raw_value_col], errors="coerce")
    clean_vals = clean_df[clean_value_col].astype(float)

    rows = [
        (
            "Chỉ mục (Index)",
            f"{type(raw_df.index).__name__} (0..{len(raw_df) - 1})",
            f"{type(clean_df.index).__name__} ({clean_df.index.min():%Y-%m-%d} -> {clean_df.index.max():%Y-%m-%d})",
        ),
        (
            "Tần suất thời gian",
            "Chưa thiết lập (Month dạng văn bản)",
            f"{clean_df.index.freqstr} (Month Start cố định hàng tháng)",
        ),
        (
            "Trường dữ liệu",
            ", ".join(raw_df.columns),
            ", ".join(clean_df.columns),
        ),
        (
            "Số dòng quan sát",
            str(len(raw_df)),
            str(len(clean_df)),
        ),
        (
            "Giá trị khuyết / Mốc trùng lặp",
            f"Khuyết: {int(raw_df.isna().sum().sum())} | Trùng mốc: chưa kiểm định",
            f"Khuyết: {int(clean_df.isna().sum().sum())} | Trùng mốc: {int(clean_df.index.duplicated().sum())}",
        ),
        (
            "Bảo toàn thống kê (Mean / Std / Min–Max)",
            f"{raw_vals.mean():.2f} / {raw_vals.std(ddof=1):.2f} / {raw_vals.min():.0f}–{raw_vals.max():.0f}",
            f"{clean_vals.mean():.2f} / {clean_vals.std(ddof=1):.2f} / {clean_vals.min():.0f}–{clean_vals.max():.0f}",
        ),
    ]
    return pd.DataFrame(
        rows,
        columns=["Tiêu chí đối chiếu", "Dữ liệu gốc (Raw)", "Sau tiền xử lý (Cleaned + Normalized)"],
    )
