"""Univariate distribution metrics and raw-vs-cleaned structural comparison tables."""

from __future__ import annotations

import numpy as np
import pandas as pd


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
