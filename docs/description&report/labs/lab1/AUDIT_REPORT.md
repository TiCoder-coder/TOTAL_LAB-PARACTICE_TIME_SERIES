# AUDIT_REPORT — BÁO CÁO KIỂM ĐỊNH KIẾN TRÚC & SỐ LIỆU (LAB 1, BÀI TẬP 1, 4 & 5)

- **Motivation/Background**: Sau khi refactor Bài tập 1 từ script đơn khối sang kiến trúc phân tầng (`config/` + `src/` hạ tầng tái sử dụng + `notebook/01_acf_pacf.ipynb` trình bày bài tập + kiểm thử 4 tầng), cần kiểm định toàn bộ yêu cầu đề bài, tính chính xác số liệu và tính toàn vẹn của artifact. Bài tập 4 và Bài tập 5 sau đó được triển khai trên cùng kiến trúc nên được bổ sung vào báo cáo này.
- **Purpose**: Lưu vết bằng chứng đối chiếu yêu cầu đề bài, danh mục artifact, kết quả tái tính toán độc lập và kết quả chạy bộ kiểm thử tự động 4 tầng cho Bài 1, Bài 4 và Bài 5.
- **Overview Pipeline**: Kiểm tra cấu hình [`../../../../src/lab/lab_1/config/config.yaml`](../../../../src/lab/lab_1/config/config.yaml) → kiểm chứng các module trong [`../../../../src/lab/lab_1/src/`](../../../../src/lab/lab_1/src/README.md) → thực thi notebook → chạy `pytest` trên cả 4 tầng `__tests__/` → đối chiếu với `REPORT.md` và `summary.json` tương ứng.
- **Detailed Plan**: §1 Đối chiếu yêu cầu đề bài & kế hoạch refactor; §2 Danh mục artifact chuẩn hóa; §3 Kiểm chứng số liệu định lượng; §4 Kiểm chứng bộ test 4 tầng; §5 Ghi chú kỹ thuật; §6 Kiểm định Bài tập 4; §7 Kiểm định Bài tập 5.
- **References**: [`../../../../src/lab/lab_1/config/config.yaml`](../../../../src/lab/lab_1/config/config.yaml), [`../../../../src/lab/lab_1/src/autocorrelation.py`](../../../../src/lab/lab_1/src/autocorrelation.py), [`../../../../src/lab/lab_1/src/data_quality.py`](../../../../src/lab/lab_1/src/data_quality.py), [`../../../../src/lab/lab_1/src/visualization.py`](../../../../src/lab/lab_1/src/visualization.py), [`../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb), [`../../../../src/lab/lab_1/notebook/04_data_quality.ipynb`](../../../../src/lab/lab_1/notebook/04_data_quality.ipynb), [`../../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb`](../../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb), [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md), [`../../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md`](../../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md), [`../../../../src/lab/lab_1/results/exercise_5_visualization/REPORT.md`](../../../../src/lab/lab_1/results/exercise_5_visualization/REPORT.md).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-12T20:00:31+07:00

`[STATUS: COMPLETED]`

---

## 1. ĐỐI CHIẾU YÊU CẦU ĐỀ BÀI & TIÊU CHÍ REFACTOR

| # | Hạng mục kiểm tra | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Tải dữ liệu bằng Kaggle API (cơ chế cache-first) + hướng dẫn `.env` | `[PASS]` | [`../../../../src/lab/lab_1/src/data_loader.py`](../../../../src/lab/lab_1/src/data_loader.py), [`ENV_SETUP_GUIDE.md`](ENV_SETUP_GUIDE.md) |
| 2 | Cấu hình tham số tập trung, không hardcode trong code/notebook | `[PASS]` | [`../../../../src/lab/lab_1/config/config.yaml`](../../../../src/lab/lab_1/config/config.yaml), [`../../../../src/lab/lab_1/src/config_loader.py`](../../../../src/lab/lab_1/src/config_loader.py) |
| 3 | Tách `src/` thành thư viện hạ tầng tái sử dụng (không để script bài tập đơn khối) | `[PASS]` | 5 module đơn nhiệm trong [`../../../../src/lab/lab_1/src/`](../../../../src/lab/lab_1/src/README.md) |
| 4 | Notebook mỏng trình bày bài tập (`head`, `info`, `describe`, `plot`, ACF/PACF 40 lags, kết luận) | `[PASS]` | [`../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) |
| 5 | Tính ACF và PACF đến đúng 40 lags (`method="ldb"`) | `[PASS]` | [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv) (41 dòng, lag 0–40) |
| 6 | Trả lời đủ 3 câu hỏi kết luận định lượng | `[PASS]` | Mục 3 trong [`../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) và [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md) |
| 7 | Không nhân bản CSV dữ liệu trong `results/`; giữ nguyên `REPORT.md` | `[PASS]` | Dữ liệu chỉ lưu tại `data/raw/` và `data/processed/`; `REPORT.md` giữ nguyên SHA-256 gốc |

## 2. DANH MỤC ARTIFACT SAU REFACTOR

| Thành phần | Đường dẫn |
|---|---|
| Cấu hình trung tâm | [`../../../../src/lab/lab_1/config/config.yaml`](../../../../src/lab/lab_1/config/config.yaml) |
| Hạ tầng cấu hình & dữ liệu | [`../../../../src/lab/lab_1/src/config_loader.py`](../../../../src/lab/lab_1/src/config_loader.py), [`../../../../src/lab/lab_1/src/data_loader.py`](../../../../src/lab/lab_1/src/data_loader.py) |
| Hạ tầng tính toán & trực quan hóa | [`../../../../src/lab/lab_1/src/autocorrelation.py`](../../../../src/lab/lab_1/src/autocorrelation.py), [`../../../../src/lab/lab_1/src/visualization.py`](../../../../src/lab/lab_1/src/visualization.py), [`../../../../src/lab/lab_1/src/artifact_io.py`](../../../../src/lab/lab_1/src/artifact_io.py) |
| Notebook trình bày Bài tập 1 | [`../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) |
| Biểu đồ xuất chuẩn hóa | [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/01_airpassengers_timeseries.png`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/01_airpassengers_timeseries.png), [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/02_acf_pacf_40lags.png`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/02_acf_pacf_40lags.png) |
| Bảng số liệu & JSON tổng hợp | [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv), [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/summary.json`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/summary.json) |
| Báo cáo kết luận gốc (giữ nguyên) | [`../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md) |

## 3. SỐ LIỆU ĐỊNH LƯỢNG ĐÃ KIỂM CHỨNG

Tái tính toán từ chuỗi sạch `AirPassengers_clean.csv` (`n = 144`, ngưỡng tin cậy 95% `±1.96 / sqrt(144) = ±0.1633`):

| Chỉ số | Giá trị kiểm chứng | Khớp `summary.json` & `REPORT.md` |
|---|---:|---|
| `ACF(1)` | `0.9480` | `[PASS]` |
| `PACF(1)` | `0.9480` | `[PASS]` |
| `ACF(12)` | `0.7604` | `[PASS]` |
| `PACF(12)` | `-0.1354` | `[PASS]` |
| `PACF(13)` | `-0.5397` | `[PASS]` |
| `ACF(24)` | `0.5322` | `[PASS]` |
| `ACF(36)` | `0.3370` | `[PASS]` |
| `ACF(40)` | `0.1722` | `[PASS]` |
| Số lag ACF vượt ngưỡng 95% | `40 / 40` | `[PASS]` |
| Số lag PACF vượt ngưỡng 95% | `6 / 40` (`1, 2, 9, 10, 11, 13`) | `[PASS]` |
| Đỉnh cục bộ mùa vụ trên ACF | `Lag 12, 24, 36` đều lớn hơn hai lag lân cận | `[PASS]` |

## 4. HỆ THỐNG KIỂM THỬ TỰ ĐỘNG 4 TẦNG

- Tầng cấu hình: [`../../../../src/lab/lab_1/config/__tests__/test_config.py`](../../../../src/lab/lab_1/config/__tests__/test_config.py)
- Tầng module hạ tầng `src/`: [`../../../../src/lab/lab_1/src/__tests__/`](../../../../src/lab/lab_1/src/__tests__/README.md)
- Tầng thực thi notebook: [`../../../../src/lab/lab_1/notebook/__tests__/test_notebooks_smoke.py`](../../../../src/lab/lab_1/notebook/__tests__/test_notebooks_smoke.py)
- Tầng bàn giao tích hợp Lab 1: [`../../../../src/lab/lab_1/__tests__/test_lab1_deliverables.py`](../../../../src/lab/lab_1/__tests__/test_lab1_deliverables.py)

Chạy toàn bộ kiểm thử của Lab 1 từ thư mục gốc repository:

```bash
pytest src/lab/lab_1 -q
```

## 5. GHI CHÚ KỸ THUẬT

- **Lý do dùng `method="ldb"` cho PACF**: Phương pháp Yule–Walker mặc định của `statsmodels` bị suy biến số học ở độ trễ lớn trên chuỗi ngắn có xu hướng mạnh (`PACF(39) = 37.1`, vi phạm miền giá trị `[-1, 1]`). Phương pháp Levinson–Durbin (`ldb`) giữ toàn bộ hệ số ổn định trong `[-1, 1]` và được bảo vệ bằng điều kiện kiểm tra trong [`../../../../src/lab/lab_1/src/autocorrelation.py`](../../../../src/lab/lab_1/src/autocorrelation.py).
- **Bảo mật thông tin xác thực**: `src/lab/lab_1/.env` bị `.gitignore` chặn; repository chỉ lưu mẫu [`../../../../src/lab/lab_1/.env.example`](../../../../src/lab/lab_1/.env.example).

---

## 6. KIỂM ĐỊNH BÀI TẬP 4 (DATA QUALITY)

### 6.1 Đối chiếu yêu cầu đề bài

| # | Yêu cầu | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Tạo dữ liệu thiếu (`NaN`) giả lập | `[PASS]` | `simulate_missing_values` trong [`../../../../src/lab/lab_1/src/data_quality.py`](../../../../src/lab/lab_1/src/data_quality.py); 12 vị trí, seed 42 |
| 2 | Kiểm tra missing bằng `isna().sum()` | `[PASS]` | `summarize_missing_values`; mục 5 của [`../../../../src/lab/lab_1/notebook/04_data_quality.ipynb`](../../../../src/lab/lab_1/notebook/04_data_quality.ipynb) |
| 3 | Xử lý bằng Forward-fill | `[PASS]` | `impute_forward_fill`; mục 6 notebook |
| 4 | Xử lý bằng Interpolation | `[PASS]` | `impute_interpolation` (`method="time"`, `limit_area="inside"`); mục 7 notebook |
| 5 | Rolling mean/variance | `[PASS]` | `compute_rolling_statistics`; mục 9 notebook |
| 6 | Phát hiện outliers bằng Z-score | `[PASS]` | `detect_zscore_outliers` (bổ sung `detect_iqr_outliers`); mục 10 notebook |
| 7 | Vẽ trước và sau khi xử lý | `[PASS]` | 7 figure trong [`../../../../src/lab/lab_1/results/exercise_4_data_quality/`](../../../../src/lab/lab_1/results/exercise_4_data_quality/) |

### 6.2 Số liệu đã kiểm chứng (từ `summary.json`)

| Chỉ số | Giá trị |
|---|---:|
| Quan sát gốc / khuyết gốc | 144 / 0 |
| Khuyết giả lập | 12 (8.33%) |
| Forward-fill: MAE / RMSE | 19.50 / 27.32 |
| Interpolation: MAE / RMSE | 16.56 / 21.09 |
| Recovery coverage (cả hai) | 1.0 |
| Rolling variance (đầu / cuối) | 188.24 / 6043.06 |
| Outlier candidates (rolling / Z-score / IQR) | 6 / 2 / 0 |
| Anomaly inject phát hiện bởi 3 detector | 3/3 mỗi detector |
| MAE vs ground truth trước / sau treatment | 12.50 / 0.82 |

### 6.3 Kiểm chứng kiểm thử

- Unit test module: [`../../../../src/lab/lab_1/src/__tests__/test_data_quality.py`](../../../../src/lab/lab_1/src/__tests__/test_data_quality.py) — 28 test.
- Smoke test notebook: [`../../../../src/lab/lab_1/notebook/__tests__/test_04_data_quality_smoke.py`](../../../../src/lab/lab_1/notebook/__tests__/test_04_data_quality_smoke.py) — 5 test.
- Integration test: [`../../../../src/lab/lab_1/__tests__/test_exercise_4_deliverables.py`](../../../../src/lab/lab_1/__tests__/test_exercise_4_deliverables.py) — 12 test.
- Notebook thực thi lại từ kernel sạch cho `summary.json` **giống hệt** (deterministic).

---

## 7. KIỂM ĐỊNH BÀI TẬP 5 (VISUALIZATION)

### 7.1 Đối chiếu yêu cầu đề bài

| # | Yêu cầu | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Vẽ line chart toàn bộ chuỗi | `[PASS]` | `plot_full_timeseries_line`; `01_full_timeseries_line.png`; mục 4 notebook |
| 2 | Rolling mean (`window=12`) và rolling std | `[PASS]` | `plot_rolling_mean_std`; `02_rolling_mean_std_w12.png`; `rolling_statistics_w12.csv`; mục 5 notebook |
| 3 | Seasonal plot theo tháng | `[PASS]` | `plot_seasonal_by_month`; `03_monthly_seasonal_plot.png`; mục 6 notebook |
| 4 | Heatmap seasonality (`month × year`) | `[PASS]` | `plot_seasonality_heatmap`; `04_seasonality_heatmap_month_year.png`; `seasonality_pivot_month_year.csv`; mục 7 notebook |
| 5 | Kết luận xu hướng, mùa vụ, bất thường | `[PASS]` | Mục 10 notebook; `summary.json`; `REPORT.md` |

### 7.2 Số liệu đã kiểm chứng (từ `summary.json`)

| Chỉ số | Giá trị |
|---|---:|
| Quan sát gốc / khuyết gốc | 144 / 0 |
| Trung bình năm đầu → cuối | 126.67 → 476.17 |
| Tỷ số tăng trưởng | 3.7592 |
| Tháng đỉnh / đáy (trung bình) | 7 (351.33) / 11 (232.83) |
| Biên độ mùa vụ (đỉnh/đáy) | 1.5089 |
| Rolling mean (đầu → cuối) | 126.67 → 476.17 |
| Rolling std (đầu → cuối, max) | 13.72 → 77.74 (max 84.62) |
| Z-score candidate (ngưỡng 2.5) | 2 (1960-07, 1960-08) |

### 7.3 Kiểm chứng kiểm thử

- Unit test module: [`../../../../src/lab/lab_1/src/__tests__/test_visualization.py`](../../../../src/lab/lab_1/src/__tests__/test_visualization.py) — thêm `test_exercise_5_visualization_builders`.
- Smoke test notebook: [`../../../../src/lab/lab_1/notebook/__tests__/test_05_visualization_smoke.py`](../../../../src/lab/lab_1/notebook/__tests__/test_05_visualization_smoke.py) — 5 test.
- Integration test: [`../../../../src/lab/lab_1/__tests__/test_exercise_5_deliverables.py`](../../../../src/lab/lab_1/__tests__/test_exercise_5_deliverables.py) — 11 test.
- Kết quả chạy: `18 passed` (Bài 5) và `3 passed` (config regression sau khi thêm `anomaly_zscore_threshold`).
- Notebook executed sạch: 8 code cell, 0 lỗi, 4 ảnh `image/png` inline.

### 7.4 Ghi chú kỹ thuật

- Bốn hàm vẽ Bài 5 từng bị định nghĩa trùng lặp hai lần trong `src/visualization.py`; bản trùng đã được xóa, giữ một định nghĩa duy nhất, chữ ký hàm không đổi.
- Ngưỡng z-score được đưa vào `config.yaml` (`visualization.anomaly_zscore_threshold`) thay vì hardcode.
- Các điểm bị z-score gắn cờ là *candidate* do trend, không phải lỗi dữ liệu đã xác minh; heatmap mỗi ô chỉ chứa một quan sát.

---

## 8. KIỂM ĐỊNH BÀI TẬP 6 & HOÀN TẤT LAB 1 (`LAB1-REPORT.MD`)

| # | Hạng mục kiểm tra | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Tổng hợp đầy đủ 7 mục báo cáo (Mục 1–7) | `[PASS]` | [`../../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD`](../../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) |
| 2 | Chuẩn hóa luồng Raw → Univariate → Cleaning + Normalization → So sánh ở Mục 1 | `[PASS]` | Mục 1.1–1.3 trong `LAB1-REPORT.MD` & [`01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) |
| 3 | Tách sạch `raw_df` khỏi Bài 2–5 (nạp trực tiếp chuỗi đã tiền xử lý) | `[PASS]` | [`02_white_noise.ipynb`](../../../../src/lab/lab_1/notebook/02_white_noise.ipynb) → [`05_time_series_data_visualization.ipynb`](../../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb) |
| 4 | Toàn bộ bộ kiểm thử tự động 4 tầng của Lab 1 | `[PASS]` | `pytest src/lab/lab_1 -q` đạt **96 passed**; 0 broken links, 0 emojis |
