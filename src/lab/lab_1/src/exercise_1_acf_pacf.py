"""Lab 1 - Bai tap 1: Tinh va phan tich ACF/PACF (Air Passengers).

Nguon du lieu : https://www.kaggle.com/datasets/chirag19/air-passengers
                (tong so hanh khach moi thang cua mot hang bay Hoa Ky, 1949-1960)

Script nay:
  1. Tai du lieu bang Kaggle API (`kagglehub`) - can thong tin dang nhap qua .env.
  2. Xem truoc du lieu (head / info / describe) va ve chuoi theo thoi gian.
  3. Tinh ACF va PACF den 40 lags (statsmodels).
  4. Luu bang ACF/PACF (CSV), bieu do (PNG) va tom tat ket luan (TXT/JSON).

Cach chay (tu thu muc goc repo):
    pip install -r src/lab/lab_1/requirements.txt
    python src/lab/lab_1/src/exercise_1_acf_pacf.py

Thong tin dang nhap Kaggle xem huong dan trong docs/huong_dan_cap_env.md.
File .env dung rieng cho Lab 1 dat tai: src/lab/lab_1/.env
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# --- Tim .env dung rieng cho Lab 1 ------------------------------------------
LAB_DIR = Path(__file__).resolve().parents[1]          # src/lab/lab_1/
try:
    from dotenv import load_dotenv

    load_dotenv(LAB_DIR / ".env")
except ImportError:
    pass  # khong co python-dotenv thi KaggleHub van doc bien moi truong he thong

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")  # chay CLI khong can man hinh; trong Jupyter giu backend inline de hien hinh
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.stattools import acf, pacf

KAGGLE_DATASET = "chirag19/air-passengers"
MAX_LAGS = 40
OUT_DIR = LAB_DIR / "results" / "exercise_1_acf_pacf"  # bang/hinh/tom tat + ban sao nop bai
RAW_DIR = LAB_DIR / "data" / "raw"          # data goc nguyen ven tu Kaggle
PROCESSED_DIR = LAB_DIR / "data" / "processed"  # data sach sau xu ly

# ---------------------------------------------------------------------------
# 1. Tai du lieu bang Kaggle API
# ---------------------------------------------------------------------------


def download_dataset() -> Path:
    """Tai AirPassengers.csv bang Kaggle API (kagglehub) va tra ve duong dan.

    KaggleHub lay credential tu bien moi truong:
      - KAGGLE_USERNAME + KAGGLE_KEY, hoac
      - KAGGLE_API_TOKEN (token moi cua Kaggle)
    Neu chua co .env, xem huong dan trong `docs/huong_dan_cap_env.md`.
    """
    try:
        import kagglehub
    except ImportError as exc:  # pragma: no cover
        raise SystemExit(
            "Chua cai kagglehub. Chay: pip install -r src/lab/lab_1/requirements.txt"
        ) from exc

    try:
        path = kagglehub.dataset_download(KAGGLE_DATASET)
    except Exception as exc:  # noqa: BLE001 - in ra huong dan de xu ly tiep
        raise SystemExit(
            "Tai du lieu tu Kaggle that bai.\n"
            f"  Loi: {exc}\n"
            "  -> Kiem tra file .env dung rieng cho Lab 1 (src/lab/lab_1/.env),\n"
            "     xem huong dan o docs/huong_dan_cap_env.md:\n"
            "     KAGGLE_USERNAME / KAGGLE_KEY  hoac  KAGGLE_API_TOKEN\n"
            "  -> Sau do chay lai script."
        ) from exc

    csv_files = list(Path(path).glob("*.csv"))
    if not csv_files:
        raise SystemExit(f"Khong tim thay file CSV nao trong thu muc da tai: {path}")
    # Dataset chirag19/air-passengers gom AirPassengers.csv (cot Month, #Passengers)
    target = next((p for p in csv_files if p.name.lower() == "airpassengers.csv"), csv_files[0])
    print(f"[OK] Da tai dataset '{KAGGLE_DATASET}' -> {target}")
    return target


def load_series(csv_path: Path) -> pd.DataFrame:
    """Doc CSV, lam sach va tra ve DataFrame cot [Month (datetime), Passengers]."""
    df = pd.read_csv(csv_path)
    print("\n--- head(5) ---")
    print(df.head().to_string(index=False))

    # Dataset AirPassengers.csv co 2 cot: Month, #Passengers
    df.columns = [c.strip() for c in df.columns]
    month_col = next(c for c in df.columns if "month" in c.lower() or "date" in c.lower())
    value_col = next(c for c in df.columns if c != month_col)

    df[month_col] = pd.to_datetime(df[month_col], format="%Y-%m")
    df[value_col] = pd.to_numeric(df[value_col], errors="coerce")
    df = df.rename(columns={value_col: "Passengers"}).sort_values(month_col)
    df = df.set_index(month_col)
    # Chuan hoa ve dau thang (MS) roi reindex de gap khoang trong neu co.
    # (Dung MS vi ngay goc trong CSV dang o dau thang, vd 1949-01-01;
    #  dung ME se khong khop moc thoi gian va lam mat toan bo du lieu.)
    df.index = df.index.to_period("M").to_timestamp(how="start")
    df = df[~df.index.duplicated(keep="first")].sort_index().asfreq("MS")
    df.index.name = "Month"
    return df


# ---------------------------------------------------------------------------
# 2 + 3. Xem truoc du lieu, tinh ACF/PACF den 40 lags, ket luan
# ---------------------------------------------------------------------------


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    csv_path = download_dataset()
    # Luu data goc nguyen ven vao data/raw, kem ban sao o results/ de nop bai
    # (thu muc data/ bi .gitignore bo qua nen khong commit duoc).
    raw_bytes = csv_path.read_bytes()
    (RAW_DIR / "AirPassengers.csv").write_bytes(raw_bytes)
    (OUT_DIR / "AirPassengers.csv").write_bytes(raw_bytes)

    df = load_series(csv_path)
    # Data sach: ban chinh o data/processed, ban sao o results/ de nop bai
    # (thu muc data/ bi .gitignore bo qua nen khong commit duoc).
    df.to_csv(PROCESSED_DIR / "AirPassengers_clean.csv")
    df.to_csv(OUT_DIR / "AirPassengers_clean.csv")

    print("\n--- info() ---")
    df.info()
    print("\n--- describe() ---")
    print(df["Passengers"].describe().round(2).to_string())
    print(f"\nSo quan sat: {len(df)}  |  {df.index.min():%Y-%m} -> {df.index.max():%Y-%m}")
    print(f"Missing values: {int(df['Passengers'].isna().sum())}")

    series = df["Passengers"].astype(float)
    n = len(series)

    # --- Bieu do chuoi theo thoi gian -------------------------------------
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(series.index, series.values, marker="o", markersize=3, linewidth=1.2)
    ax.set_title("Air Passengers (1949-1960): so hanh khach theo thang")
    ax.set_ylabel("Passengers"); ax.set_xlabel("Thoi gian")
    ax.grid(alpha=0.3); fig.tight_layout()
    fig.savefig(OUT_DIR / "01_airpassengers_timeseries.png", dpi=150)
    plt.close(fig)

    # --- ACF / PACF den 40 lags -------------------------------------------
    # fft=True chi dung khi chuoi du dai va khong co NaN; n=144 nen tinh truc tiep cung duoc.
    acf_values = acf(series, nlags=MAX_LAGS, fft=False)
    # method="ldb" (Levinson-Durbin, he so bi chan trong [-1, 1]): phuong phap
    # mac dinh Yule-Walker cua statsmodels no tung o lag lon voi chuoi ngan,
    # co trend manh nhu AirPassengers (PACF(39) = 37.1, vo nghia vi PACF phai
    # nam trong [-1, 1]). "ldb" cho ket qua on dinh va doc duoc.
    pacf_values = pacf(series, nlags=MAX_LAGS, method="ldb")
    assert np.all(np.isfinite(acf_values)) and np.all(np.isfinite(pacf_values)), "ACF/PACF chua NaN/inf"
    assert np.max(np.abs(pacf_values[1:])) <= 1.0 + 1e-9, "PACF vuot ngoai [-1, 1]: sai phuong phap tinh"

    # Nguong tin cay 95% xap xi cho white noise: +-1.96/sqrt(n)
    bound = 1.96 / np.sqrt(n)
    table = pd.DataFrame({
        "lag": np.arange(MAX_LAGS + 1),
        "ACF": np.round(acf_values, 4),
        "PACF": np.round(pacf_values, 4),
        "ACF_significant_95pct": np.abs(acf_values) > bound,
        "PACF_significant_95pct": np.abs(pacf_values) > bound,
    })
    table.to_csv(OUT_DIR / "acf_pacf_40lags.csv", index=False)
    print(f"\n--- ACF/PACF den {MAX_LAGS} lags (nguong 95%: +-{bound:.3f}) ---")
    print(table.to_string(index=False))

    fig, axes = plt.subplots(2, 1, figsize=(10, 7))
    plot_acf(series, lags=MAX_LAGS, ax=axes[0], fft=False)
    axes[0].set_title(f"ACF - Air Passengers (den {MAX_LAGS} lags)")
    plot_pacf(series, lags=MAX_LAGS, ax=axes[1], method="ldb")
    axes[1].set_title(f"PACF - Air Passengers (den {MAX_LAGS} lags)")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "02_acf_pacf_40lags.png", dpi=150)
    plt.close(fig)

    # --- Ket luan dinh luong ----------------------------------------------
    acf1, pacf1 = float(acf_values[1]), float(pacf_values[1])
    acf12, pacf12 = float(acf_values[12]), float(pacf_values[12])
    acf24, acf36 = float(acf_values[24]), float(acf_values[36])
    top_acf = sorted(
        ((int(k), float(v)) for k, v in enumerate(acf_values) if k > 0),
        key=lambda x: abs(x[1]), reverse=True,
    )[:5]
    top_pacf = sorted(
        ((int(k), float(v)) for k, v in enumerate(pacf_values) if k > 0),
        key=lambda x: abs(x[1]), reverse=True,
    )[:5]
    n_sig_acf = int((np.abs(acf_values[1:]) > bound).sum())
    n_sig_pacf = int((np.abs(pacf_values[1:]) > bound).sum())

    summary = {
        "dataset": KAGGLE_DATASET,
        "n_observations": n,
        "period": f"{df.index.min():%Y-%m} -> {df.index.max():%Y-%m}",
        "confidence_bound_95pct": round(float(bound), 4),
        "acf_lag1": round(acf1, 4),
        "pacf_lag1": round(pacf1, 4),
        "acf_lag12": round(acf12, 4),
        "pacf_lag12": round(pacf12, 4),
        "acf_lag24": round(acf24, 4),
        "acf_lag36": round(acf36, 4),
        "n_significant_acf_of_40": n_sig_acf,
        "n_significant_pacf_of_40": n_sig_pacf,
        "top5_abs_acf_lags": top_acf,
        "top5_abs_pacf_lags": top_pacf,
    }
    (OUT_DIR / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print("\n=== KET LUAN ===")
    print(f"* ACF(1) = {acf1:.3f}, PACF(1) = {pacf1:.3f} "
          f"(nguong 95% = {bound:.3f}) -> tu tuong quan RAT manh o lag 1.")
    print(f"* ACF giam chat cham (ACF(12)={acf12:.3f}, ACF(24)={acf24:.3f}, "
          f"ACF(36)={acf36:.3f}) + bieu do chuoi tang dan -> co XU HUONG (trend) tang.")
    print(f"* ACF co cac dinh tai lag 12/24/36 (boi so cua 12) -> co tinh MUA VU "
          f"voi chu ky 12 thang (du lieu theo thang).")
    print(f"* Lag quan trong nhat: ACF lon nhat (tru lag 0) tai lag {top_acf[0][0]} "
          f"(rho={top_acf[0][1]:.3f}); PACF lon nhat tai lag {top_pacf[0][0]} "
          f"(phi={top_pacf[0][1]:.3f}) -> lag 1 la lag truc tiep quan trong nhat.")
    print(f"* So lag co y nghia o nguong 95%: ACF {n_sig_acf}/40, PACF {n_sig_pacf}/40 "
          f"-> chuoi KHONG phai white noise.")
    print(f"\n[Hinh] {OUT_DIR / '01_airpassengers_timeseries.png'}")
    print(f"[Hinh] {OUT_DIR / '02_acf_pacf_40lags.png'}")
    print(f"[Bang] {OUT_DIR / 'acf_pacf_40lags.csv'}")
    print(f"[Tom tat] {OUT_DIR / 'summary.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
