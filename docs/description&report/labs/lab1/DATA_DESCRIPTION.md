# DATA_DESCRIPTION — MÔ TẢ DỮ LIỆU AIR PASSENGERS (LAB 1)

- **Motivation/Background**: Toàn bộ 6 bài tập của Lab 1 sử dụng chung một chuỗi thời gian theo tháng có cả xu hướng (trend) và mùa vụ (seasonality) để đảm bảo tính thống nhất khi phân tích và tổng hợp báo cáo.
- **Purpose**: Ghi nhận nguồn gốc, schema dữ liệu gốc, quy trình làm sạch chuẩn hóa và thống kê mô tả cơ bản (`describe()`) của tập dữ liệu `AirPassengers`.
- **Overview Pipeline**: Module [`../../../../src/lab/lab_1/src/data_loader/__init__.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py) kiểm tra cache cục bộ tại `data/raw/AirPassengers.csv` trước khi gọi Kaggle API (`kagglehub`) → chuẩn hóa `DatetimeIndex` đầu tháng (`MS`) → xuất chuỗi sạch dùng chung tại `data/processed/AirPassengers_clean.csv`.
- **Detailed Plan**: §1 Nguồn dữ liệu; §2 Cấu trúc gốc; §3 Quy trình làm sạch & chuẩn hóa; §4 Thống kê mô tả (`describe()`); §5 Vị trí lưu trữ artifact dữ liệu.
- **References**: [Kaggle — Air Passengers (`chirag19/air-passengers`)](https://www.kaggle.com/datasets/chirag19/air-passengers), [`../../../../src/lab/lab_1/config/config.yaml`](../../../../src/lab/lab_1/config/config.yaml), [`../../../../src/lab/lab_1/src/data_loader/__init__.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py), [`ENV_SETUP_GUIDE.md`](ENV_SETUP_GUIDE.md).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-11T20:00:00+07:00

`[STATUS: ACTIVE]`

---

## 1. NGUỒN DỮ LIỆU

| Hạng mục | Giá trị |
|---|---|
| **Dataset Slug (Kaggle)** | `chirag19/air-passengers` — [kaggle.com/datasets/chirag19/air-passengers](https://www.kaggle.com/datasets/chirag19/air-passengers) |
| **Ý nghĩa nghiệp vụ** | Tổng số lượng hành khách hàng không quốc tế mỗi tháng |
| **Phạm vi thời gian** | `1949-01` đến `1960-12` |
| **Số quan sát** | `144` quan sát theo tháng, liên tục không có khoảng trống |
| **Tên file gốc** | `AirPassengers.csv` |

## 2. CẤU TRÚC DỮ LIỆU GỐC

File `AirPassengers.csv` gồm 2 cột:

| Cột | Kiểu gốc | Ý nghĩa |
|---|---|---|
| `Month` | Chuỗi `YYYY-MM` | Mốc tháng quan sát |
| `#Passengers` | Số nguyên (`int`) | Số lượng hành khách trong tháng |

5 dòng đầu (`head(5)`):

| Month | #Passengers |
|---|---:|
| 1949-01 | 112 |
| 1949-02 | 118 |
| 1949-03 | 132 |
| 1949-04 | 129 |
| 1949-05 | 121 |

## 3. QUY TRÌNH LÀM SẠCH & CHUẨN HÓA (`clean_air_passengers`)

Trong [`../../../../src/lab/lab_1/src/data_loader/__init__.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py), dữ liệu gốc được chuẩn hóa dựa trên cấu hình [`../../../../src/lab/lab_1/config/config.yaml`](../../../../src/lab/lab_1/config/config.yaml):

1. Đổi tên cột giá trị từ `#Passengers` sang `Passengers` và chuyển cột `Month` sang `DatetimeIndex` theo định dạng `%Y-%m`.
2. Ép kiểu số (`pd.to_numeric(..., errors="coerce")`) và sắp xếp tăng dần theo thời gian.
3. Chuẩn hóa mốc thời gian về **đầu tháng** (`to_period("M").to_timestamp(how="start")`).
4. Loại mốc thời gian trùng lặp (giữ bản ghi đầu) và áp tần suất `.asfreq("MS")` để phát hiện khoảng trống nếu có.
5. Kết quả: **144 dòng, tần suất `MS`, 0 giá trị khuyết (`missing = 0`)**.

## 4. THỐNG KÊ MÔ TẢ (`describe()`)

| Chỉ tiêu | Giá trị |
|---|---:|
| `count` | `144` |
| `mean` | `280.30` |
| `std` | `119.97` |
| `min` | `104.00` |
| `25%` | `180.00` |
| `50% (median)` | `265.50` |
| `75%` | `360.50` |
| `max` | `622.00` |

## 5. VỊ TRÍ LƯU TRỮ ARTIFACT DỮ LIỆU

- **Dữ liệu gốc (bất biến, read-only)**: `src/lab/lab_1/data/raw/AirPassengers.csv`
- **Dữ liệu sạch dùng chung cho Bài 1–5**: `src/lab/lab_1/data/processed/AirPassengers_clean.csv`
- **Quy tắc Git**: Thư mục `data/` được `.gitignore` bỏ qua (chỉ giữ `.gitkeep`), không sao chép CSV dữ liệu vào `results/`.
- **Biểu đồ chuỗi thời gian Bài 1**: [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/01_airpassengers_timeseries.png`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/01_airpassengers_timeseries.png)
