# Lab 1 — Thư mục cấu hình (`config/`)

- **Motivation/Background**: `config/` lưu trữ tập trung toàn bộ tham số nghiệp vụ và đường dẫn tương đối của Lab 1 nhằm loại bỏ hardcode trong mã nguồn và notebook.
- **Purpose**: Quản lý [`config.yaml`](config.yaml) làm nguồn tham số duy nhất, kèm liên kết tới hướng dẫn `.env`.
- **Overview Pipeline**: [`config.yaml`](config.yaml) được đọc và kiểm tra hợp lệ bởi [`../src/config_loader/__init__.py`](../src/config_loader/__init__.py); thông tin xác thực Kaggle API đặt riêng tại `src/lab/lab_1/.env` theo [`ENV_SETUP_GUIDE.md`](../../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md).
- **Detailed Plan**: Xem bảng khóa cấu hình; kiểm thử tại [`__tests__/test_config.py`](__tests__/test_config.py).
- **References**: [`config.yaml`](config.yaml), [`../src/config_loader/__init__.py`](../src/config_loader/__init__.py), [`ENV_SETUP_GUIDE.md`](../../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T18:32:00+07:00

---

## 1. TRÁCH NHIỆM

Một file YAML duy nhất chứa mọi tham số cho 6 bài tập: dataset, đường dẫn, ACF/PACF, white noise, decomposition, data quality, visualization. Không giá trị nghiệp vụ nào được phép hardcode ngoài đây.

## 2. NHÓM KHÓA CẤU HÌNH

| Nhóm | Khóa tiêu biểu | Giá trị hiện tại |
|---|---|---|
| `dataset` | `kaggle_slug`, `raw_filename`, `clean_filename`, `freq`, `index_column`, `value_column` | `chirag19/air-passengers`, `AirPassengers.csv`, `MS`, `Month`, `Passengers` |
| `paths` | `raw_dir`, `processed_dir`, `results_dir` | `data/raw`, `data/processed`, `results` |
| `acf_pacf` | `max_lags`, `alpha`, `z_critical_95`, `pacf_method`, `seasonal_period`, `highlight_lags` | 40, 0.05, 1.96, `ldb`, 12 |
| `white_noise` | `n_samples`, `random_seed`, `mean`, `std`, `ljung_box_lags` | 1000, 42, 0.0, 1.0, `[10, 20, 40]` |
| `decomposition` | `seasonal_period`, `stl_robust`, `stl_include_log`, `classical_model` | 12, `true`, `true`, `multiplicative` |
| `data_quality` | `random_seed`, `missing_ratio`, `preserve_boundaries`, `interpolation_method`, `rolling_window`, `rolling_ddof`, `zscore_threshold`, `iqr_multiplier`, `outlier_count`, `outlier_magnitude_std` | 42, 0.08, `true`, `time`, 12, 1, 2.5, 1.5, 3, 5.0 |
| `visualization` | `dpi`, `rolling_window`, `figsize_*` | 150, 12 |

## 3. RÀNG BUỘC

- `pacf_method` phải là `ldb` (Yule–Walker suy biến trên chuỗi này).
- `freq` phải khớp `date_format` (`%Y-%m` → `MS`).
- `alpha` và `z_critical_95` phải nhất quán với ngưỡng kiểm định 95%.
- Thay đổi giá trị ở đây ảnh hưởng toàn bộ artifact → phải chạy lại test 4 tầng.
