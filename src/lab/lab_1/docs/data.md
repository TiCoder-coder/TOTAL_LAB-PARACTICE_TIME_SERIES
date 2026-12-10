# Lab 1 — Mô tả dữ liệu Air Passengers

- **Motivation/Background**: Bài tập 1 cần một chuỗi thời gian theo tháng có trend và mùa vụ để thực hành ACF/PACF; Air Passengers là dataset gợi ý trong đề bài Chương 2.
- **Purpose**: Ghi lại nguồn, cấu trúc, thống kê mô tả và các file dữ liệu/cấu hình liên quan của Lab 1.
- **Overview Pipeline**: Kaggle API (`kagglehub`) tải `AirPassengers.csv` → lưu nguyên vẹn vào `data/raw/` → làm sạch bằng pandas (chuẩn hóa về đầu tháng, kiểm tra trùng/thiếu) → lưu bản sạch tại `data/processed/`; đồng thời giữ bản sao nộp bài trong `results/exercise_1_acf_pacf/`.
- **Detailed Plan**: §1 Nguồn · §2 Cấu trúc gốc · §3 Xử lý làm sạch · §4 Thống kê mô tả · §5 Artifact dữ liệu.
- **References**: [Kaggle dataset](https://www.kaggle.com/datasets/chirag19/air-passengers), [`../src/exercise_1_acf_pacf.py`](../src/exercise_1_acf_pacf.py).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-10T22:22:00+07:00

[STATUS: ACTIVE]

---

## 1. Nguồn

| Mục | Giá trị |
|---|---|
| Dataset | `chirag19/air-passengers` — [kaggle.com](https://www.kaggle.com/datasets/chirag19/air-passengers) |
| Mô tả | Tổng số hành khách mỗi tháng của một hãng bay Hoa Kỳ |
| Khoảng thời gian | 1949-01 → 1960-12 |
| Số quan sát | 144 (theo tháng, không có khoảng trống) |
| File gốc | `AirPassengers.csv` |

## 2. Cấu trúc gốc

`AirPassengers.csv` gồm 2 cột:

| Cột | Kiểu | Ý nghĩa |
|---|---|---|
| `Month` | text `YYYY-MM` | Tháng quan sát |
| `#Passengers` | int | Số hành khách trong tháng |

`head()` 5 dòng đầu:

| Month | #Passengers |
|---|---:|
| 1949-01 | 112 |
| 1949-02 | 118 |
| 1949-03 | 132 |
| 1949-04 | 129 |
| 1949-05 | 121 |

## 3. Xử lý làm sạch

Trong [`../src/exercise_1_acf_pacf.py`](../src/exercise_1_acf_pacf.py) (`load_series`):

1. Đổi tên cột giá trị thành `Passengers`; `Month` → `DatetimeIndex`.
2. Ép kiểu số (`to_numeric`), sắp xếp theo thời gian.
3. Chuẩn hóa về **đầu tháng** (`MS`) để tránh lệch mốc thời gian.
4. Loại timestamp trùng (giữ bản ghi đầu) và `asfreq("MS")` để phát hiện khoảng trống.
5. Kết quả: **144 dòng, 0 missing**.

## 4. Thống kê mô tả

| Stat | Giá trị |
|---|---:|
| count | 144 |
| mean | 280.30 |
| std | 119.97 |
| min | 104 |
| 25% | 180.00 |
| 50% (median) | 265.50 |
| 75% | 360.50 |
| max | 622 |

## 5. Artifact dữ liệu

- Dữ liệu gốc: `data/raw/AirPassengers.csv` — bản sao nguyên vẹn từ Kaggle (SHA-256 `5F8B316B...EBC06`); xem file tương đương để nộp bài tại [`../results/exercise_1_acf_pacf/AirPassengers.csv`](../results/exercise_1_acf_pacf/AirPassengers.csv).
- Dữ liệu sạch: `data/processed/AirPassengers_clean.csv`; xem bản sao để nộp bài tại [`../results/exercise_1_acf_pacf/AirPassengers_clean.csv`](../results/exercise_1_acf_pacf/AirPassengers_clean.csv).

> Lưu ý Git: thư mục `data/` bị `.gitignore` bỏ qua nên chỉ tồn tại cục bộ; bản trong `results/` là bản được commit/nộp.
- Hình chuỗi thời gian: [`../results/exercise_1_acf_pacf/01_airpassengers_timeseries.png`](../results/exercise_1_acf_pacf/01_airpassengers_timeseries.png)
- Hướng dẫn tải dữ liệu (`.env`): [`huong_dan_cap_env.md`](huong_dan_cap_env.md)
