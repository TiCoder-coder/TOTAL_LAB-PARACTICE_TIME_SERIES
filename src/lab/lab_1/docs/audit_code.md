# Lab 1 — Audit code Bài tập 1 (ACF/PACF)

- **Motivation/Background**: Trước khi nộp bài cần một bản kiểm tra lại toàn bộ artifact của Lab 1 so với yêu cầu đề bài.
- **Purpose**: Ghi lại kết quả audit (đối chiếu yêu cầu, chạy lại script/notebook/test, kiểm tra số liệu) và các lưu ý còn mở.
- **Overview Pipeline**: Đọc script/notebook/REPORT → chạy lại audit độc lập (recompute ACF/PACF từ dữ liệu sạch) → chạy pytest → so khớp `summary.json`, CSV, REPORT.
- **Detailed Plan**: §1 Checklist yêu cầu · §2 Artifact · §3 Số liệu đã kiểm chứng · §4 Kết quả test · §5 Lưu ý & trạng thái.
- **References**: [`../src/exercise_1_acf_pacf.py`](../src/exercise_1_acf_pacf.py), [`../notebook/lab1_exercise1_acf_pacf.ipynb`](../notebook/lab1_exercise1_acf_pacf.ipynb), [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-10T22:22:00+07:00

[STATUS: COMPLETED]

---

## 1. Checklist so với đề bài

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---:|---|
| 1a | Tải dữ liệu bằng Kaggle API | ✅ | `kagglehub.dataset_download("chirag19/air-passengers")` |
| 1b | Hướng dẫn cấp `.env` | ✅ | [`huong_dan_cap_env.md`](huong_dan_cap_env.md) |
| 1c | Xem trước `head()` | ✅ | Notebook cell 4; script in `head(5)` |
| 1d | Xem trước `info()` | ✅ | Notebook cell 5; `df.info()` |
| 1e | Vẽ chuỗi (`plot`) | ✅ | `01_airpassengers_timeseries.png` + hình inline |
| 2 | Tính ACF đến 40 lags | ✅ | Bảng 41 dòng (lag 0–40) trong `acf_pacf_40lags.csv` |
| 2 | Tính PACF đến 40 lags | ✅ | `pacf(..., method="ldb")` + `02_acf_pacf_40lags.png` |
| 3 | Kết luận tự tương quan mạnh? | ✅ | ACF(1)=PACF(1)=0.948 > ±0.163 |
| 3 | Kết luận xu hướng/mùa vụ? | ✅ | Trend (ACF giảm chậm) + mùa vụ 12 (đỉnh lag 12/24/36) |
| 3 | Lag quan trọng nhất? | ✅ | Lag 1 |

## 2. Artifact

| Loại | Đường dẫn |
|---|---|
| Script | [`../src/exercise_1_acf_pacf.py`](../src/exercise_1_acf_pacf.py) |
| Notebook (đã chạy) | [`../notebook/lab1_exercise1_acf_pacf.ipynb`](../notebook/lab1_exercise1_acf_pacf.ipynb) |
| Báo cáo | [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md) |
| Dữ liệu gốc (cục bộ) | `data/raw/AirPassengers.csv` |
| Dữ liệu sạch (cục bộ) | `data/processed/AirPassengers_clean.csv` |
| Dữ liệu sạch (nộp bài) | [`../results/exercise_1_acf_pacf/AirPassengers_clean.csv`](../results/exercise_1_acf_pacf/AirPassengers_clean.csv) |
| Bảng ACF/PACF | [`../results/exercise_1_acf_pacf/acf_pacf_40lags.csv`](../results/exercise_1_acf_pacf/acf_pacf_40lags.csv) |
| Tóm tắt JSON | [`../results/exercise_1_acf_pacf/summary.json`](../results/exercise_1_acf_pacf/summary.json) |
| Test | [`../__tests__/test_exercise_1_acf_pacf.py`](../__tests__/test_exercise_1_acf_pacf.py) |

## 3. Số liệu đã kiểm chứng (recompute độc lập)

Recompute từ `AirPassengers_clean.csv` (n=144, ngưỡng 95% ±0.1633):

| Chỉ số | Giá trị | Khớp `summary.json`? |
|---|---:|---:|
| ACF(1) | 0.9480 | ✅ |
| PACF(1) | 0.9480 | ✅ |
| ACF(12) | 0.7604 | ✅ |
| ACF(24) | 0.5322 | ✅ |
| ACF(36) | 0.3370 | ✅ |
| Số lag ACF có ý nghĩa | 40/40 | ✅ |
| Số lag PACF có ý nghĩa | 6/40 (lag 1, 2, 9, 10, 11, 13) | ✅ |

Kiểm tra thêm: đỉnh cục bộ tại lag 12/24/36 đều là đỉnh thật (lớn hơn hai lag kề).

## 4. Kết quả test

```
python -m pytest src/lab/lab_1/__tests__/test_exercise_1_acf_pacf.py -q
5 passed
```

Notebook: 12 cells, 6 code cells đã thực thi, không có lỗi, có 2 hình PNG inline.

## 5. Lưu ý & trạng thái

- **PACF dùng `method="ldb"`** (Levinson–Durbin) thay vì mặc định Yule-Walker: mặc định cho PACF(39)=37.1 (vô nghĩa vì PACF ∈ [-1, 1]). Script có assert `|PACF| ≤ 1` và assert không NaN/inf.
- `.env` tại `src/lab/lab_1/.env` bị `.gitignore` bỏ qua (`!!`), không lộ token lên Git.
- Các file mới của Lab 1 chưa commit — cần commit trước deadline **21h ngày 11/12/2026**.
