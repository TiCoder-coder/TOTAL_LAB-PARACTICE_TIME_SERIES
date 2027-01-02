<h1 align="center">CODE BASE AUDIT — Lab 2 (LAB2-INF, LAB2-EX1 & LAB2-EX2)</h1>

<p align="center">
  <em>Kiểm định hạ tầng dùng chung, EDA dataset 1, kiểm định ADF trên chuỗi gốc, artifact, output notebook và bộ kiểm thử 4 tầng.</em>
</p>

<p align="center">
  <img alt="status" src="https://img.shields.io/badge/status-PARTIAL_PASS-2e7d32"/>
  <img alt="tests" src="https://img.shields.io/badge/pytest-44%20passed%2C%201%20env--dependent%20fail-ef6c00"/>
  <img alt="python" src="https://img.shields.io/badge/python-3.13-1f4e79"/>
  <img alt="scope" src="https://img.shields.io/badge/scope-INF%20%2B%20EX1%20%2B%20EX2-c55a11"/>
</p>

---

- **Motivation/Background**: Trương Hoài Tú triển khai `LAB2-INF` (hạ tầng dùng chung cho EX1–EX6) và `LAB2-EX1` (EDA dataset 1); `LAB2-EX2` (kiểm định ADF trên chuỗi gốc) được triển khai tiếp theo. Cần một bản audit đối chiếu yêu cầu plan, quy tắc nhóm, số liệu thực đo và trạng thái kiểm thử trước khi bàn giao cho các thành viên làm EX3–EX7.
- **Purpose**: Lưu vết bằng chứng về cấu trúc mã nguồn, hợp đồng module, nguồn dữ liệu, artifact sinh ra, kết quả thực thi notebook và kết quả chạy `pytest` toàn Lab 2.
- **Overview Pipeline**: Đọc `LAB2-PLAN.MD` + `PHASE_00`/`PHASE_01` + `LAB2_INF_EX1_PREPROCESS_PLAN.md` + `LAB2_EX2_PREPROCESS_PLAN.md` + `chapter3_part1.pdf` → kiểm mã nguồn trong [`src/lab/lab_2/src/`](../../../../src/lab/lab_2/src/) → thực thi [`01_eda_dataset1.ipynb`](../../../../src/lab/lab_2/notebook/01_eda_dataset1.ipynb) và [`02_adf_original_series.ipynb`](../../../../src/lab/lab_2/notebook/02_adf_original_series.ipynb) → đối chiếu [`results/exercise_1_eda/`](../../../../src/lab/lab_2/results/exercise_1_eda/) và [`results/exercise_2_adf_original/`](../../../../src/lab/lab_2/results/exercise_2_adf_original/) → chạy `python -m pytest src/lab/lab_2 -q`.
- **Detailed Plan**: §1 Đối chiếu yêu cầu · §2 Kiến trúc & hợp đồng module · §3 Dữ liệu & quản lý bí mật · §4 Artifact & notebook · §5 Số liệu kiểm chứng · §6 Kiểm thử 4 tầng · §7 Quy tắc & ghi chú kỹ thuật · §8 Phạm vi chưa thuộc audit.
- **Created**: `2026-12-27T16:20:00+07:00`
- **Last Updated**: `2026-12-27T17:40:00+07:00`

`[STATUS: COMPLETED for LAB2-INF + LAB2-EX1 + LAB2-EX2]`

---

## 1. ĐỐI CHIẾU YÊU CẦU

### 1.1 `LAB2-INF` (`PHASE_00_INFRASTRUCTURE.md`)

| Mã | Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---|---|
| `REQ-00-01` | Mọi tham số nằm trong `config/config.yaml`, không hardcode | `[PASS]` | [`config.yaml`](../../../../src/lab/lab_2/config/config.yaml), [`loader.py`](../../../../src/lab/lab_2/src/config_loader/loader.py), [`test_config.py`](../../../../src/lab/lab_2/config/__tests__/test_config.py) |
| `REQ-00-02` | Tải đúng link đề, cache `data/raw/`, lần sau đọc cache | `[PASS]` | [`acquisition.py`](../../../../src/lab/lab_2/src/data_loader/acquisition.py); seed từ `data/Data.CSV` khi chưa có cache |
| `REQ-00-03` | `DatetimeIndex` freq `MS`, tăng dần, không trùng/thiếu | `[PASS]` | [`cleaning.py`](../../../../src/lab/lab_2/src/data_loader/cleaning.py), [`test_data_loader_validation.py`](../../../../src/lab/lab_2/src/__tests__/test_data_loader_validation.py) |
| `REQ-00-04` | MAE, RMSE, MAPE (`%`) đúng công thức, lỗi khi `y_true` có 0 | `[PASS]` | [`metrics/__init__.py`](../../../../src/lab/lab_2/src/metrics/__init__.py), [`test_metrics.py`](../../../../src/lab/lab_2/src/__tests__/test_metrics.py) |
| `REQ-00-05` | Lưu/tải PNG/CSV/`summary.json` qua `utils` vào `results/exercise_N_<tên>/` | `[PASS]` | [`utils/artifact_io.py`](../../../../src/lab/lab_2/utils/artifact_io.py), [`utils/__tests__/test_artifact_io.py`](../../../../src/lab/lab_2/utils/__tests__/test_artifact_io.py) |
| `REQ-00-06` | Unit test cho mỗi module, không cần mạng khi có cache | `[PASS]` | `config/__tests__/` (4) + `src/__tests__/` (19) |

### 1.2 `LAB2-EX1` (`PHASE_01_ARIMA_DATASET1.md`, Bài 1)

| Mã | Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---|---|
| `REQ-01-01` | Load dataset 1 bằng `data_loader` | `[PASS]` | [`01_eda_dataset1.ipynb`](../../../../src/lab/lab_2/notebook/01_eda_dataset1.ipynb) ô 2 |
| `REQ-01-02` | `date` thành `DatetimeIndex` | `[PASS]` | ô 2, 4; [`cleaning.py`](../../../../src/lab/lab_2/src/data_loader/cleaning.py) |
| `REQ-01-03` | Vẽ đồ thị chuỗi thời gian | `[PASS]` | [`01_original_series.png`](../../../../src/lab/lab_2/results/exercise_1_eda/01_original_series.png), [`visualization/__init__.py`](../../../../src/lab/lab_2/src/visualization/__init__.py) |
| `REQ-01-14` (Bài 1) | Trả lời 3 câu hỏi bằng số liệu thật | `[PASS]` | ô 13 notebook, §3 [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_1_eda/REPORT.md) |

### 1.3 `LAB2-EX2` (`PHASE_01_ARIMA_DATASET1.md`, Bài 2 — Kiểm định ADF trên chuỗi gốc)

Đối chiếu đề Bài 2, [`PHASE_01_ARIMA_DATASET1.md`](../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) §1.2/§2.1/§2.5 và tài liệu `chapter3_part1.pdf` (Chương 3, mục "Kiểm định ADF", tr. 15):

| Mã | Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---|---|
| `REQ-01-04` | Chạy ADF trên **chuỗi gốc** (chưa sai phân), báo ADF statistic, p-value, kết luận dừng/không dừng | `[PASS]` | [`adf.py`](../../../../src/lab/lab_2/src/stationarity/adf.py), [`02_adf_original_series.ipynb`](../../../../src/lab/lab_2/notebook/02_adf_original_series.ipynb) ô 2/4, [`adf_result.csv`](../../../../src/lab/lab_2/results/exercise_2_adf_original/adf_result.csv), [`summary.json`](../../../../src/lab/lab_2/results/exercise_2_adf_original/summary.json) |
| Hợp đồng `stationarity.run_adf` | Trả `statistic`, `p_value`, `used_lag`, `n_obs`, `critical_values`, `is_stationary`, `regression`, `autolag`, `null_hypothesis`; tham số lấy từ `adf.*` | `[PASS]` | [`adf.py`](../../../../src/lab/lab_2/src/stationarity/adf.py), [`validation.py`](../../../../src/lab/lab_2/src/stationarity/validation.py), [`test_stationarity.py`](../../../../src/lab/lab_2/src/__tests__/test_stationarity.py) (random walk → không dừng; white noise → dừng; edge case) |
| `REQ-01-14` (Bài 2 Q1–Q3) | (1) H₀ của ADF; (2) p-value cho biết điều gì; (3) Chuỗi có dừng không — trả lời bằng số liệu thật + 5W1H | `[PASS]` | ô 7 notebook, §2–3 [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_2_adf_original/REPORT.md) |
| Đầu ra `exercise_2_adf_original/` | Bảng `.csv`, `summary.json` (đủ khóa), `REPORT.md` | `[PASS]` | [`test_lab2_ex2_deliverables.py`](../../../../src/lab/lab_2/__tests__/test_lab2_ex2_deliverables.py), [`test_02_adf_original_series_smoke.py`](../../../../src/lab/lab_2/notebook/__tests__/test_02_adf_original_series_smoke.py) |

**Verdict Bài 2**: `[PASS]` — đúng lý thuyết Chương 3, đúng hợp đồng module, đúng artifact, số liệu kiểm chứng độc lập khớp 100% (xem §5.2). Biểu đồ là tùy chọn theo `PHASE_01` §2.5 nên không bắt buộc; kết luận không dừng nhất quán với EDA Bài 1.

---

## 2. KIẾN TRÚC & HỢP ĐỒNG MODULE

6 package trong `src/` + 1 package `utils/` (tổng 14 file `.py`, không comment/docstring theo Rule 034–036):

| Package | File | Hàm public |
|---|---|---|
| `config_loader` | `__init__.py`, `paths.py`, `environment.py`, `loader.py` | `get_lab_dir`, `resolve_lab_paths`, `load_env`, `load_config`, `validate_config` |
| `data_loader` | `__init__.py`, `acquisition.py`, `cleaning.py` | `load_series`, `load_raw_dataframe`, `ensure_raw_dataset`, `clean_series` |
| `stationarity` | `__init__.py`, `adf.py`, `validation.py` | `run_adf(series, alpha, regression, autolag, maxlag) -> dict` |
| `metrics` | `__init__.py` | `compute_metrics` → `{"mae", "rmse", "mape"}` |
| `visualization` | `__init__.py` | `plot_series`, `plot_rolling_statistics`, `plot_monthly_profile` → `Figure` |
| `utils` | `__init__.py`, `artifact_io.py` | `ensure_exercise_output_dir`, `save_figure`, `save_dataframe_csv`, `save_summary_json` (mọi thao tác lưu/tải artifact) |

**Luồng dữ liệu:**

```text
config/config.yaml ─► config_loader ─► data_loader (Data.CSV → data/raw/a10.csv | URL)
                                     ─► notebook/01_eda_dataset1.ipynb
                                     │   ├► visualization → utils.artifact_io (3 PNG)
                                     │   └► pandas groupby/rolling → utils.artifact_io (3 CSV, summary.json)
                                     └► notebook/02_adf_original_series.ipynb
                                         └► stationarity.run_adf → utils.artifact_io (adf_result.csv, summary.json)
metrics sẵn sàng cho EX5/EX6; stationarity.difference_series/select_differencing_order thuộc EX3
```

---

## 3. DỮ LIỆU & QUẢN LÝ BÍ MẬT

| Tệp | Vai trò | Kích thước | SHA-256 (16 ký tự đầu) |
|---|---|---:|---|
| `data/Data.CSV` | Seed do Human cung cấp (`a10.csv`) — **vắng mặt trên máy audit hiện tại** (gitignored) | — | audit gốc: `c97916dcaa0b0944` |
| `data/raw/a10.csv` | Cache dataset 1 (`a10.csv` theo URL đề), 4 668 B, 204 quan sát | 4 668 B | `4baa700091ba43f5` |
| `data/raw/airline-passengers.csv` | Cache dataset 2 (144 quan sát) | 2 180 B | `8cb51be753a718d9` |
| `.env` | `LAB2_ENV=local`, `LAB2_CONFIG=config/config.yaml`, bị gitignore | 46 B | — |
| `.env.example` | Template được commit | 48 B | — |

Cơ chế cache-first: `data/raw/<filename>` tồn tại → đọc ngay; ngược lại seed từ `data/Data.CSV` (chỉ dataset 1) → nếu vẫn thiếu tải URL với `User-Agent`, ghi vào `<filename>.part` rồi `os.replace` sau khi retry/timeout từ config; lỗi để lại thông báo rõ ràng, không tạo file rỗng.

**Drift môi trường đã ghi nhận**: trên máy này `data/Data.CSV` không tồn tại nhưng `data/raw/a10.csv` đã có (tải từ URL đề), nên 1 test cũ so sánh byte-for-byte với `Data.CSV` fail do thiếu file local, không phải lỗi code (xem §6).

---

## 4. ARTIFACT & OUTPUT NOTEBOOK

### 4.1 Tồn kho `results/exercise_1_eda/`

| Loại | Tệp | Kích thước |
|---|---|---:|
| PNG (3) | `01_original_series.png`, `02_rolling_statistics.png`, `03_monthly_profile.png` | 84 163 / 102 611 / 25 163 B |
| CSV (3) | `eda_descriptive_stats.csv`, `monthly_profile.csv`, `yearly_mean.csv` | 163 / 489 / 423 B |
| JSON (1) | `summary.json` | 990 B |
| MD (1) | `REPORT.md` (5W1H + 3 câu hỏi) | 9 598 B |

### 4.2 Tồn kho `results/exercise_2_adf_original/`

| Loại | Tệp | Kích thước |
|---|---|---:|
| CSV (1) | `adf_result.csv` (12 dòng metric + giải thích) | 790 B |
| JSON (1) | `summary.json` (`statistic`, `p_value`, `used_lag`, `n_obs_adf`, `critical_values`, `is_stationary`, `alpha`, `regression`, `autolag`, `maxlag`, `null_hypothesis`) | 757 B |
| MD (1) | `REPORT.md` (cơ sở lý thuyết Chương 3 + 5W1H + 3 câu hỏi) | 7 881 B |

### 4.3 Trạng thái thực thi notebook

| Notebook | Cell tổng | Code cell | Đã chạy | Lỗi | Ảnh `image/png` inline |
|---|---:|---:|---:|---:|---:|
| `01_eda_dataset1.ipynb` | 14 | 6 | 6 | 0 | 3 |
| `02_adf_original_series.ipynb` | 8 | 3 | 3 | 0 | 0 (không bắt buộc theo `PHASE_01` §2.5) |

Cả hai chạy sạch bằng `nbconvert --execute --inplace`; cell đầu đủ 5-field header + `References & Consumed Artifacts`; không có đường dẫn máy cá nhân trong output.

---

## 5. SỐ LIỆU KIỂM CHỨNG (từ `summary.json`)

### 5.1 Bài 1 — EDA

| Chỉ số | Giá trị | Kiểm chứng |
|---|---:|---|
| `n_obs` / `start` / `end` / `freq` | `204` / `1991-07-01` / `2008-06-01` / `MS` | `[PASS]` khớp `a10.csv` |
| `mean` / `std` / `min` / `median` / `max` | `10.6944` / `5.9570` / `2.81452` / `9.3193` / `29.6654` | `[PASS]` khớp `eda_descriptive_stats.csv` |
| `first_12m_mean` → `last_12m_mean` | `3.4945` → `23.1710` | `[PASS]` (~6.63 lần) |
| `rolling_std_first_valid` → `rolling_std_last` (`w=12`) | `0.6300` → `2.9587` | `[PASS]` (~4.70 lần) |
| `acf_lag_1` / `acf_lag_12` | `0.9289` / `0.9829` | `[PASS]` |
| `monthly_mean_peak_month` / `peak` | `1` / `14.1715` | `[PASS]` khớp `monthly_profile.csv` |
| `monthly_mean_trough_month` / `trough` | `2` / `8.6128` | `[PASS]` khớp `monthly_profile.csv` |
| `monthly_peak_trough_ratio` | `1.6454` | `[PASS]` |

**Kiểm chứng độc lập `compute_metrics`** trên `y_true = [10, 20, 0]` không được phép (ném `ValueError`); trên `y_true = [10, 20, 30]`, `y_pred = [12, 16, 27]` → MAE `3.0000`, RMSE `sqrt(29/3) = 3.1091`, MAPE `12.5926%` — khớp [`test_metrics.py`](../../../../src/lab/lab_2/src/__tests__/test_metrics.py).

### 5.2 Bài 2 — ADF chuỗi gốc (kiểm chứng độc lập)

Chạy lại `run_adf` trực tiếp từ `data_loader.load_series(config, "dataset1")` và đối chiếu [`summary.json`](../../../../src/lab/lab_2/results/exercise_2_adf_original/summary.json) → **khớp 100%** (`statistic`, `p_value`, `used_lag`, `n_obs`):

| Chỉ số | Giá trị | Kiểm chứng theo Chương 3 tr. 15 |
|---|---:|---|
| `ADF statistic` | `3.145186` | `[PASS]` lớn hơn mọi critical value → không bác bỏ H₀ |
| `p_value` | `1.000000` | `[PASS]` `> alpha = 0.05` → **không dừng** (có nghiệm đơn vị) |
| `used_lag` / `n_obs_adf` | `15` / `188` | `[PASS]` `autolag = "AIC"` bỏ 16 điểm đầu |
| `critical_values` 1% / 5% / 10% | `-3.465620` / `-2.877040` / `-2.575032` | `[PASS]` khớp `adfuller` |
| `is_stationary` | `False` | `[PASS]` khớp `p_value < alpha` và EDA Bài 1 |

---

## 6. KIỂM THỬ TỰ ĐỘNG 4 TẦNG

Lệnh từ gốc repo: `python -m pytest src/lab/lab_2 -q` → **44 passed, 1 failed (phụ thuộc môi trường)**.

| Tầng | Thư mục | Số test | Phạm vi |
|---|---|---:|---|
| Cấu hình | [`config/__tests__/test_config.py`](../../../../src/lab/lab_2/config/__tests__/test_config.py) | 4 | schema, khóa thiếu, resolve path/.env |
| Module `src/` | [`src/__tests__/`](../../../../src/lab/lab_2/src/__tests__/) | 19 | cache-first/seed/URL, 204/144, trùng/thiếu/NaN, metrics, `stationarity.run_adf` (4 test) |
| Lưu/tải `utils/` | [`utils/__tests__/test_artifact_io.py`](../../../../src/lab/lab_2/utils/__tests__/test_artifact_io.py) | 1 | PNG/CSV/`summary.json` qua `utils.artifact_io` |
| Notebook smoke | [`notebook/__tests__/`](../../../../src/lab/lab_2/notebook/__tests__/) | 2 | 5-field header, execution_count, không lỗi (EX1 + EX2) |
| Bàn giao & style | [`__tests__/`](../../../../src/lab/lab_2/__tests__/) | 19 | hợp đồng artifact/5W1H/summary.json của EX1 + EX2 + Rule 034–036 (17 file AST) |

**Chi tiết 1 failure duy nhất**: `src/__tests__/test_data_loader.py::test_dataset1_cache_created_from_data_csv` → `FileNotFoundError: src/lab/lab_2/data/Data.CSV`. Đây là file seed gitignored vắng mặt trên máy này; `data/raw/a10.csv` đã có từ URL đề nên ADF/EDA vẫn chạy đúng. Không phải lỗi do EX2; chỉ khắc phục bằng cách cung cấp lại `Data.CSV` (không commit) hoặc sửa test để bỏ qua khi không có seed.

---

## 7. QUY TẮC & GHI CHÚ KỸ THUYẾT

- **Tuân thủ quy tắc**: plan before process lập trước khi code ([`LAB2_INF_EX1_PREPROCESS_PLAN.md`](../../../plan/plan_before_process/lab2/LAB2_INF_EX1_PREPROCESS_PLAN.md), [`LAB2_EX2_PREPROCESS_PLAN.md`](../../../plan/plan_before_process/lab2/LAB2_EX2_PREPROCESS_PLAN.md)); code không comment/docstring/icon (Rule 034–036); báo cáo kết quả kèm 5W1H ([`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md)); notebook có 5-field header + `References & Consumed Artifacts`; không hardcode tham số.
- **Phân ranh giới EX1 / EX2 / EX3**: EDA chỉ đánh giá sơ bộ bằng rolling statistics và `ACF(1)`; EX2 chạy ADF trên **chuỗi gốc** và không sai phân; sai phân bậc 1 + ADF lần 2 + xác định `d` thuộc `LAB2-EX3`.
- **Lưu ý `statsmodels 0.15.0`**: `adfuller` phát `FutureWarning` về kiểu trả về trong tương lai; `run_adf` truyền `result_object=False` để giữ hợp đồng tuple và không sinh cảnh báo.
- **Xử lý lỗi đã gặp**: (1) `pd.DataFrame(summary, index=["value"]).T` lỗi khi `summary` chứa danh sách `artifacts` → đổi sang `pd.Series(summary, name="value").to_frame()`; (2) bộ kiểm style nhầm hex color `"#1f4e79"` thành comment → tách phần string literal trước khi kiểm `#`; (3) link trong markdown cell 11 của notebook EX1 trỏ sai tới `02_adf_original_series.ipynb` → sửa tới `LAB2-PLAN.MD` và chạy lại notebook; (4) `test_stationarity.py` chạy đơn lẻ cần tự thêm `src/` vào `sys.path` như các test module khác.
- **Bảo mật**: `.env` bị gitignore; chỉ commit `.env.example` với giá trị không nhạy cảm `LAB2_ENV=local`.

---

## 8. PHẠM VI CHƯA THUỘC AUDIT

`LAB2-EX3`–`LAB2-EX7` (sai phân & ADF lần 2, ACF/PACF, ARIMA, SARIMA, báo cáo tổng hợp) chưa triển khai; các hàm `stationarity.difference_series`, `stationarity.select_differencing_order`, module `diagnostics`, `arima_model`, `sarima_model`, notebook `03`–`06`, thư mục `results/exercise_3_*`–`exercise_7_*` sẽ được audit riêng khi hoàn thành.
