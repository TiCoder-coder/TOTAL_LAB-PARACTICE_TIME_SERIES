"""Cache-first dataset acquisition (KaggleHub download with local cache short-circuit)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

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
