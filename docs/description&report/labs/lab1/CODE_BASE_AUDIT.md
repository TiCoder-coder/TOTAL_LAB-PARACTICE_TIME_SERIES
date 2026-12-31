<h1 align="center">🧾 CODE BASE AUDIT — Lab 1 (Time Series Total Lab)</h1>

<p align="center">
  <em>Kiểm định kiến trúc, số liệu, artifact và output notebook cho Bài tập 1, 4 và 5.</em>
</p>

<p align="center">
  <img alt="status" src="https://img.shields.io/badge/status-COMPLETED-2e7d32"/>
  <img alt="tests" src="https://img.shields.io/badge/pytest-161%20passed-2e7d32"/>
  <img alt="python" src="https://img.shields.io/badge/python-3.10%2B-1f4e79"/>
  <img alt="architecture" src="https://img.shields.io/badge/architecture-Clean%20Architecture-c55a11"/>
</p>

---

<!-- ======================== HEADER ======================== -->

- **Motivation/Background**: Sau khi refactor Bài tập 1 từ script đơn khối sang kiến trúc phân tầng (`config/` + `src/` hạ tầng tái sử dụng + `notebook/01_acf_pacf.ipynb` trình bày bài tập + kiểm thử 4 tầng), cần kiểm định toàn bộ yêu cầu đề bài, tính chính xác số liệu và tính toàn vẹn của artifact. Bài tập 4 và Bài tập 5 sau đó được triển khai trên cùng kiến trúc nên được bổ sung vào báo cáo này.
- **Purpose**: Lưu vết bằng chứng đối chiếu yêu cầu đề bài, danh mục artifact, kết quả tái tính toán độc lập, output thực thi notebook và kết quả chạy bộ kiểm thử tự động 4 tầng cho Bài 1, Bài 4 và Bài 5.
- **Overview Pipeline**: Kiểm tra cấu hình [`config.yaml`](../../../../src/lab/lab_1/config/config.yaml) → kiểm chứng các module trong [`src/`](../../../../src/lab/lab_1/src/README.md) → thực thi notebook → đối chiếu artifact trong `results/` → chạy `pytest` trên cả 4 tầng `__tests__/` → đối chiếu với `REPORT.md` và `summary.json` tương ứng.
- **Detailed Plan**: §1 Đối chiếu yêu cầu đề bài & kế hoạch refactor; §2 Kiến trúc `src/` sau refactor; §3 Danh mục artifact chuẩn hóa; §4 Output thực thi notebook; §5 Kiểm chứng số liệu định lượng; §6 Kiểm chứng bộ test 4 tầng; §7 Ghi chú kỹ thuật; §8 Kiểm định Bài tập 4; §9 Kiểm định Bài tập 5.
- **Created**: `2026-12-10T22:08:00+07:00`
- **Last Updated**: `2026-12-23T14:32:00+07:00`

`[STATUS: COMPLETED]`

---

## 1. ĐỐI CHIẾU YÊU CẦU ĐỀ BÀI & TIÊU CHÍ REFACTOR

| # | Hạng mục kiểm tra | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Tải dữ liệu bằng Kaggle API (cơ chế cache-first) + hướng dẫn `.env` | `[PASS]` | [`src/data_loader/acquisition.py`](../../../../src/lab/lab_1/src/data_loader/acquisition.py), [`ENV_SETUP_GUIDE.md`](ENV_SETUP_GUIDE.md) |
| 2 | Cấu hình tham số tập trung, không hardcode trong code/notebook | `[PASS]` | [`config.yaml`](../../../../src/lab/lab_1/config/config.yaml), [`src/config_loader/loader.py`](../../../../src/lab/lab_1/src/config_loader/loader.py) |
| 3 | Tách `src/` thành thư viện hạ tầng tái sử dụng (không để script bài tập đơn khối) | `[PASS]` | 8 domain package, 69 file `.py` trong [`src/`](../../../../src/lab/lab_1/src/README.md) |
| 4 | Notebook mỏng trình bày bài tập (`head`, `info`, `describe`, `plot`, ACF/PACF 40 lags, kết luận) | `[PASS]` | [`01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) |
| 5 | Tính ACF và PACF đến đúng 40 lags (`method="ldb"`) | `[PASS]` | [`acf_pacf_40lags.csv`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv) (41 dòng, lag 0–40) |
| 6 | Trả lời đủ 3 câu hỏi kết luận định lượng | `[PASS]` | Mục 3 trong [`01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) và [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md) |
| 7 | Không nhân bản CSV dữ liệu trong `results/`; giữ nguyên `REPORT.md` | `[PASS]` | Dữ liệu chỉ lưu tại `data/raw/` và `data/processed/`; `REPORT.md` giữ nguyên SHA-256 gốc |

---

## 2. KIẾN TRÚC `src/` SAU REFACTOR

8 module đơn khối (≈ 2 000 dòng) đã được tách thành 8 package, mỗi file một nhiệm vụ. Mỗi package có `__init__.py` re-export đúng API cũ, `README.md` mô tả và `__tests__/` riêng.

| Package | Số file `.py` | File con | API public giữ nguyên |
|---|---:|---|---|
| ⚙️ `config_loader/` | 5 | `paths.py`, `environment.py`, `loader.py` | 4 hàm |
| 💾 `artifact_io/` | 4 | `directories.py`, `figures.py`, `tables.py` | 4 hàm |
| 📥 `data_loader/` | 4 | `acquisition.py`, `cleaning.py`, `profiling.py` | 6 hàm |
| 🧼 `data_quality/` | 7 | `validation.py`, `missing.py`, `imputation.py`, `rolling.py`, `detection.py`, `treatment.py` | 12 hàm |
| 〽️ `autocorrelation/` | 4 | `table.py`, `seasonal.py`, `summary.py` | 4 hàm |
| 🔊 `white_noise/` | 4 | `simulation.py`, `diagnostics.py`, `comparison.py` | 4 hàm |
| 🔍 `decomposition/` | 12 | `validation.py`, `strengths.py`, `residuals.py`, `components.py`, `methods/{stl,classical}.py`, `summary/{trend,seasonal,method,report}.py` | 6 hàm |
| 🎨 `visualization/` | 9 | `style.py`, `distribution.py`, `timeseries.py`, `acf.py`, `white_noise.py`, `decomposition.py`, `data_quality.py`, `seasonality.py` | 18 hàm |

**Tổng:** 69 file `.py`, 4 068 dòng (bao gồm 14 thư mục `__tests__/` và 24 file `.md`).

<details>
<summary><strong>🌳 Cây thư mục rút gọn</strong></summary>

```text
src/
├── __init__.py          # facade cấp cao nhất
├── README.md
├── __tests__/           # test tích hợp theo domain
├── config_loader/       # ⚙️
├── artifact_io/         # 💾
├── data_loader/         # 📥
├── data_quality/        # 🧼
├── autocorrelation/     # 〽️
├── white_noise/         # 🔊
├── decomposition/       # 🔍
│   ├── methods/         #    stl.py, classical.py
│   └── summary/         #    trend.py, seasonal.py, method.py, report.py
└── visualization/       # 🎨
```
</details>

---

## 3. DANH MỤC ARTIFACT SAU REFACTOR

| Thành phần | Đường dẫn |
|---|---|
| Cấu hình trung tâm | [`config.yaml`](../../../../src/lab/lab_1/config/config.yaml) |
| Hạ tầng cấu hình & dữ liệu | [`src/config_loader/`](../../../../src/lab/lab_1/src/config_loader/README.md), [`src/data_loader/`](../../../../src/lab/lab_1/src/data_loader/README.md) |
| Hạ tầng tính toán & trực quan hóa | [`src/autocorrelation/`](../../../../src/lab/lab_1/src/autocorrelation/README.md), [`src/visualization/`](../../../../src/lab/lab_1/src/visualization/README.md), [`src/artifact_io/`](../../../../src/lab/lab_1/src/artifact_io/README.md) |
| Dữ liệu thô / đã làm sạch | `data/raw/AirPassengers.csv` (SHA-256 `5f8b316b…07ebc06`), `data/processed/AirPassengers_clean.csv` (SHA-256 `613af7b2…10a7960`) |
| Notebook trình bày | [`01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb), [`02_white_noise.ipynb`](../../../../src/lab/lab_1/notebook/02_white_noise.ipynb), [`03_decomposition.ipynb`](../../../../src/lab/lab_1/notebook/03_decomposition.ipynb), [`04_data_quality.ipynb`](../../../../src/lab/lab_1/notebook/04_data_quality.ipynb), [`05_time_series_data_visualization.ipynb`](../../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb) |
| Biểu đồ & bảng Bài 1 | [`results/exercise_1_acf_pacf/`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/) |
| Báo cáo kết luận gốc | [`results/exercise_1_acf_pacf/REPORT.md`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md) |

### 3.1 Tồn kho artifact theo bài tập

| Bài tập | Thư mục | PNG | CSV | JSON | MD |
|---|---|---:|---:|---:|---:|
| 1 — ACF/PACF | `results/exercise_1_acf_pacf/` | 3 | 1 | 1 | 1 |
| 2 — White noise | `results/exercise_2_white_noise/` | 3 | 1 | 1 | 1 |
| 3 — Decomposition | `results/exercise_3_decomposition/` | 3 | 1 | 1 | 1 |
| 4 — Data quality | `results/exercise_4_data_quality/` | 7 | 5 | 1 | 1 |
| 5 — Visualization | `results/exercise_5_visualization/` | 4 | 2 | 1 | 1 |
| 6 — Final report | `results/exercise_6_final_report/` | 0 | 0 | 0 | 1 |
| **Tổng** | | **20** | **10** | **5** | **6** |

Mọi PNG được lưu qua `artifact_io.save_figure` (dpi cố định, `bbox_inches="tight"`), mọi bảng qua `save_dataframe_csv`, mọi summary qua `save_summary_json`.

---

## 4. OUTPUT THỰC THI NOTEBOOK

Đếm trực tiếp từ JSON của notebook đã lưu (code cell / cell đã chạy / lỗi / ảnh inline):

| Notebook | Code cell | Đã chạy | Lỗi | Ảnh `image/png` inline | Trạng thái |
|---|---:|---:|---:|---:|---|
| `01_acf_pacf.ipynb` | 7 | 7 | 0 | 3 | `[PASS]` |
| `02_white_noise.ipynb` | 6 | 6 | 0 | 3 | `[PASS]` |
| `03_decomposition.ipynb` | 4 | 4 | 0 | 3 | `[PASS]` |
| `04_data_quality.ipynb` | 14 | 14 | 0 | 7 | `[PASS]` |
| `05_time_series_data_visualization.ipynb` | 8 | 8 | 0 | 4 | `[PASS]` |

**Nhận định:** 39 code cell đã chạy, **0 lỗi**, **20 ảnh inline** — khớp đúng 20 PNG lưu trong `results/`. Notebook 04 được chạy lại độc lập từ kernel sạch để xác minh tính deterministic: `summary.json` sinh ra **giống hệt** bản đã commit (chỉ sai khác số lẻ floating-point cuối cùng ở `rolling_variance_last_valid`, được khôi phục về bản gốc).

---

## 5. SỐ LIỆU ĐỊNH LƯỢNG ĐÃ KIỂM CHỨNG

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

---

## 6. HỆ THỐNG KIỂM THỬ TỰ ĐỘNG 4 TẦNG

- Tầng cấu hình: [`config/__tests__/test_config.py`](../../../../src/lab/lab_1/config/__tests__/test_config.py) — 3 test.
- Tầng module hạ tầng `src/`: [`src/__tests__/`](../../../../src/lab/lab_1/src/__tests__/README.md) + [`src/<domain>/__tests__/`](../../../../src/lab/lab_1/src/README.md) — 113 test.
- Tầng thực thi notebook: [`notebook/__tests__/`](../../../../src/lab/lab_1/notebook/__tests__/) — 16 test.
- Tầng bàn giao tích hợp Lab 1: [`__tests__/`](../../../../src/lab/lab_1/__tests__/) — 29 test.

Chạy toàn bộ kiểm thử của Lab 1 từ thư mục gốc repository:

```bash
python3 -m pytest src/lab/lab_1 -q
# 161 passed in 3.98s
```

<details>
<summary><strong>📊 Phân bố 161 test theo file</strong></summary>

| File test | Số test |
|---|---:|
| `src/__tests__/test_data_quality.py` | 28 |
| `src/__tests__/test_src_package_structure.py` | 17 |
| `__tests__/test_exercise_4_deliverables.py` | 12 |
| `__tests__/test_exercise_5_deliverables.py` | 11 |
| `src/decomposition/__tests__/test_decomposition_structure.py` | 8 |
| `src/data_quality/__tests__/test_data_quality_modules.py` | 6 |
| `src/decomposition/methods/__tests__/test_methods.py` | 5 |
| `src/data_loader/__tests__/test_data_loader_modules.py` | 5 |
| `src/config_loader/__tests__/test_config_loader_modules.py` | 5 |
| `src/__tests__/test_white_noise.py` | 5 |
| `notebook/__tests__/test_05_visualization_smoke.py` | 5 |
| `notebook/__tests__/test_04_data_quality_smoke.py` | 5 |
| `src/white_noise/__tests__/test_white_noise_modules.py` | 4 |
| `src/visualization/__tests__/test_visualization_modules.py` | 4 |
| `src/decomposition/summary/__tests__/test_summary.py` | 4 |
| `src/autocorrelation/__tests__/test_autocorrelation_modules.py` | 4 |
| `src/__tests__/test_decomposition.py` | 4 |
| `src/__tests__/test_config_loader.py` | 4 |
| `src/artifact_io/__tests__/test_artifact_io_modules.py` | 3 |
| `src/__tests__/test_data_loader.py` | 3 |
| `config/__tests__/test_config.py` | 3 |
| `src/__tests__/test_visualization.py` | 2 |
| `notebook/__tests__/test_notebooks_smoke.py` | 2 |
| `notebook/__tests__/test_03_decomposition_smoke.py` | 2 |
| `notebook/__tests__/test_02_white_noise_smoke.py` | 2 |
| `__tests__/test_lab1_deliverables.py` | 2 |
| `__tests__/test_exercise_3_deliverables.py` | 2 |
| `__tests__/test_exercise_2_deliverables.py` | 2 |
| `src/__tests__/test_autocorrelation.py` | 1 |
| `src/__tests__/test_artifact_io.py` | 1 |
| **Tổng** | **161** |

</details>

---

## 7. GHI CHÚ KỸ THUẬT

- **Lý do dùng `method="ldb"` cho PACF**: Phương pháp Yule–Walker mặc định của `statsmodels` bị suy biến số học ở độ trễ lớn trên chuỗi ngắn có xu hướng mạnh (`PACF(39) = 37.1`, vi phạm miền giá trị `[-1, 1]`). Phương pháp Levinson–Durbin (`ldb`) giữ toàn bộ hệ số ổn định trong `[-1, 1]` và được bảo vệ bằng điều kiện kiểm tra trong [`src/autocorrelation/table.py`](../../../../src/lab/lab_1/src/autocorrelation/table.py).
- **Bảo mật thông tin xác thực**: `src/lab/lab_1/.env` bị `.gitignore` chặn; repository chỉ lưu mẫu `src/lab/lab_1/.env.example`.
- **Backward compatibility**: sau khi tách package, 5 notebook và toàn bộ test cũ chạy mà **không sửa một dòng import nào**. `_download_from_kaggle` được re-export ở `data_loader/__init__.py` để `monkeypatch` trong test vẫn hoạt động.
- **Backend guard**: [`visualization/style.py`](../../../../src/lab/lab_1/src/visualization/style.py) được import đầu tiên trong `visualization/__init__.py`, đảm bảo `matplotlib.use("Agg")` chạy trước mọi `pyplot` import khi không ở trong ipykernel.

---

## 8. KIỂM ĐỊNH BÀI TẬP 4 (DATA QUALITY)

### 8.1 Đối chiếu yêu cầu đề bài

| # | Yêu cầu | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Tạo dữ liệu thiếu (`NaN`) giả lập | `[PASS]` | `simulate_missing_values` trong [`src/data_quality/missing.py`](../../../../src/lab/lab_1/src/data_quality/missing.py); 12 vị trí, seed 42 |
| 2 | Kiểm tra missing bằng `isna().sum()` | `[PASS]` | `summarize_missing_values`; mục 5 của [`04_data_quality.ipynb`](../../../../src/lab/lab_1/notebook/04_data_quality.ipynb) |
| 3 | Xử lý bằng Forward-fill | `[PASS]` | `impute_forward_fill` trong [`imputation.py`](../../../../src/lab/lab_1/src/data_quality/imputation.py); mục 6 notebook |
| 4 | Xử lý bằng Interpolation | `[PASS]` | `impute_interpolation` (`method="time"`, `limit_area="inside"`); mục 7 notebook |
| 5 | Rolling mean/variance | `[PASS]` | `compute_rolling_statistics` trong [`rolling.py`](../../../../src/lab/lab_1/src/data_quality/rolling.py); mục 9 notebook |
| 6 | Phát hiện outliers bằng Z-score | `[PASS]` | `detect_zscore_outliers` (bổ sung `detect_rolling_outliers`, `detect_iqr_outliers`) trong [`detection.py`](../../../../src/lab/lab_1/src/data_quality/detection.py); mục 10 notebook |
| 7 | Vẽ trước và sau khi xử lý | `[PASS]` | 7 figure trong [`results/exercise_4_data_quality/`](../../../../src/lab/lab_1/results/exercise_4_data_quality/) |

### 8.2 Số liệu đã kiểm chứng (từ `summary.json`)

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

### 8.3 Artifact & output

| Loại | Chi tiết |
|---|---|
| PNG (7) | `00_baseline_timeseries`, `01_original_and_missing_series`, `02_imputation_comparison`, `03_imputation_error_comparison`, `04_rolling_statistics`, `05_outlier_detection`, `06_before_after_treatment` |
| CSV (5) | `imputation_metrics.csv`, `missing_value_comparison.csv`, `outlier_diagnostics.csv`, `rolling_statistics.csv`, `treatment_comparison.csv` |
| JSON (1) | `summary.json` |
| Notebook | 14 code cell đã chạy, 0 lỗi, 7 ảnh inline |

### 8.4 Kiểm chứng kiểm thử

- Unit test package: [`src/data_quality/__tests__/test_data_quality_modules.py`](../../../../src/lab/lab_1/src/data_quality/__tests__/test_data_quality_modules.py) (6) + [`src/__tests__/test_data_quality.py`](../../../../src/lab/lab_1/src/__tests__/test_data_quality.py) (28).
- Smoke test notebook: [`notebook/__tests__/test_04_data_quality_smoke.py`](../../../../src/lab/lab_1/notebook/__tests__/test_04_data_quality_smoke.py) — 5 test.
- Integration test: [`__tests__/test_exercise_4_deliverables.py`](../../../../src/lab/lab_1/__tests__/test_exercise_4_deliverables.py) — 12 test.

---

## 9. KIỂM ĐỊNH BÀI TẬP 5 (VISUALIZATION)

### 9.1 Đối chiếu yêu cầu đề bài

| # | Yêu cầu | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Vẽ line chart toàn bộ chuỗi | `[PASS]` | `plot_full_timeseries_line` trong [`timeseries.py`](../../../../src/lab/lab_1/src/visualization/timeseries.py); `01_full_timeseries_line.png`; mục 4 notebook |
| 2 | Rolling mean (`window=12`) và rolling std | `[PASS]` | `plot_rolling_mean_std`; `02_rolling_mean_std_w12.png`; `rolling_statistics_w12.csv`; mục 5 notebook |
| 3 | Seasonal plot theo tháng | `[PASS]` | `plot_seasonal_by_month` trong [`seasonality.py`](../../../../src/lab/lab_1/src/visualization/seasonality.py); `03_monthly_seasonal_plot.png`; mục 6 notebook |
| 4 | Heatmap seasonality (`month × year`) | `[PASS]` | `plot_seasonality_heatmap`; `04_seasonality_heatmap_month_year.png`; `seasonality_pivot_month_year.csv`; mục 7 notebook |
| 5 | Kết luận xu hướng, mùa vụ, bất thường | `[PASS]` | Mục 10 notebook; `summary.json`; `REPORT.md` |

### 9.2 Số liệu đã kiểm chứng (từ `summary.json`)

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

### 9.3 Artifact & output

| Loại | Chi tiết |
|---|---|
| PNG (4) | `01_full_timeseries_line`, `02_rolling_mean_std_w12`, `03_monthly_seasonal_plot`, `04_seasonality_heatmap_month_year` |
| CSV (2) | `rolling_statistics_w12.csv`, `seasonality_pivot_month_year.csv` |
| JSON (1) | `summary.json` |
| Notebook | 8 code cell đã chạy, 0 lỗi, 4 ảnh inline |

### 9.4 Kiểm chứng kiểm thử

- Unit test package: [`src/visualization/__tests__/test_visualization_modules.py`](../../../../src/lab/lab_1/src/visualization/__tests__/test_visualization_modules.py) (4) + [`src/__tests__/test_visualization.py`](../../../../src/lab/lab_1/src/__tests__/test_visualization.py) (2).
- Smoke test notebook: [`notebook/__tests__/test_05_visualization_smoke.py`](../../../../src/lab/lab_1/notebook/__tests__/test_05_visualization_smoke.py) — 5 test.
- Integration test: [`__tests__/test_exercise_5_deliverables.py`](../../../../src/lab/lab_1/__tests__/test_exercise_5_deliverables.py) — 11 test.

### 9.5 Ghi chú kỹ thuật

- Bốn hàm vẽ Bài 5 từng bị định nghĩa trùng lặp hai lần trong `visualization.py`; bản trùng đã được xóa, giữ một định nghĩa duy nhất, chữ ký hàm không đổi.
- Ngưỡng z-score được đưa vào `config.yaml` (`visualization.anomaly_zscore_threshold`) thay vì hardcode.
- Các điểm bị z-score gắn cờ là *candidate* do trend, không phải lỗi dữ liệu đã xác minh; heatmap mỗi ô chỉ chứa một quan sát.

---

## 10. KIỂM ĐỊNH BÀI TẬP 6 & HOÀN TẤT LAB 1 (`LAB1-REPORT.MD`)

| # | Hạng mục kiểm tra | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Tổng hợp đầy đủ 7 mục báo cáo (Mục 1–7) | `[PASS]` | [`LAB1-REPORT.MD`](../../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) |
| 2 | Chuẩn hóa luồng Raw → Univariate → Cleaning + Normalization → So sánh ở Mục 1 | `[PASS]` | Mục 1.1–1.3 trong `LAB1-REPORT.MD` & [`01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) |
| 3 | Tách sạch `raw_df` khỏi Bài 2–5 (nạp trực tiếp chuỗi đã tiền xử lý) | `[PASS]` | [`02_white_noise.ipynb`](../../../../src/lab/lab_1/notebook/02_white_noise.ipynb) → [`05_time_series_data_visualization.ipynb`](../../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb) |
| 4 | Toàn bộ bộ kiểm thử tự động 4 tầng của Lab 1 | `[PASS]` | `python3 -m pytest src/lab/lab_1 -q` đạt **161 passed** |
