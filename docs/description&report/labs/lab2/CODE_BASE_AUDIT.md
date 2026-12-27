<h1 align="center">CODE BASE AUDIT — Lab 2 (LAB2-INF & LAB2-EX1)</h1>

<p align="center">
  <em>Kiểm định hạ tầng dùng chung, EDA dataset 1, artifact, output notebook và bộ kiểm thử 4 tầng.</em>
</p>

<p align="center">
  <img alt="status" src="https://img.shields.io/badge/status-PARTIAL_PASS-2e7d32"/>
  <img alt="tests" src="https://img.shields.io/badge/pytest-34%20passed-2e7d32"/>
  <img alt="python" src="https://img.shields.io/badge/python-3.11-1f4e79"/>
  <img alt="scope" src="https://img.shields.io/badge/scope-INF%20%2B%20EX1-c55a11"/>
</p>

---

- **Motivation/Background**: Trương Hoài Tú là người đầu tiên triển khai Lab 2, nhận `LAB2-INF` (hạ tầng dùng chung cho EX1–EX6) và `LAB2-EX1` (EDA dataset 1). Cần một bản audit đối chiếu yêu cầu plan, quy tắc nhóm, số liệu thực đo và trạng thái kiểm thử trước khi bàn giao cho các thành viên làm EX2–EX7.
- **Purpose**: Lưu vết bằng chứng về cấu trúc mã nguồn, hợp đồng module, nguồn dữ liệu, artifact sinh ra, kết quả thực thi notebook và kết quả chạy `pytest` toàn Lab 2.
- **Overview Pipeline**: Đọc `LAB2-PLAN.MD` + `PHASE_00`/`PHASE_01` + `LAB2_INF_EX1_PREPROCESS_PLAN.md` → kiểm mã nguồn trong [`src/lab/lab_2/src/`](../../../../src/lab/lab_2/src/) → thực thi [`01_eda_dataset1.ipynb`](../../../../src/lab/lab_2/notebook/01_eda_dataset1.ipynb) → đối chiếu [`results/exercise_1_eda/`](../../../../src/lab/lab_2/results/exercise_1_eda/) → chạy `python -m pytest src/lab/lab_2 -q`.
- **Detailed Plan**: §1 Đối chiếu yêu cầu · §2 Kiến trúc & hợp đồng module · §3 Dữ liệu & quản lý bí mật · §4 Artifact & notebook · §5 Số liệu kiểm chứng · §6 Kiểm thử 4 tầng · §7 Quy tắc & ghi chú kỹ thuật · §8 Phạm vi chưa thuộc audit.
- **Created**: `2026-12-27T16:20:00+07:00`
- **Last Updated**: `2026-12-27T16:18:00+07:00`

`[STATUS: COMPLETED for LAB2-INF + LAB2-EX1]`

---

## 1. ĐỐI CHIẾU YÊU CẦU

### 1.1 `LAB2-INF` (`PHASE_00_INFRASTRUCTURE.md`)

| Mã | Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---|---|
| `REQ-00-01` | Mọi tham số nằm trong `config/config.yaml`, không hardcode | `[PASS]` | [`config.yaml`](../../../../src/lab/lab_2/config/config.yaml), [`loader.py`](../../../../src/lab/lab_2/src/config_loader/loader.py), [`test_config.py`](../../../../src/lab/lab_2/config/__tests__/test_config.py) |
| `REQ-00-02` | Tải đúng link đề, cache `data/raw/`, lần sau đọc cache | `[PASS]` | [`acquisition.py`](../../../../src/lab/lab_2/src/data_loader/acquisition.py); seed từ [`Data.CSV`](../../../../src/lab/lab_2/data/Data.CSV) khi chưa có cache |
| `REQ-00-03` | `DatetimeIndex` freq `MS`, tăng dần, không trùng/thiếu | `[PASS]` | [`cleaning.py`](../../../../src/lab/lab_2/src/data_loader/cleaning.py), [`test_data_loader_validation.py`](../../../../src/lab/lab_2/src/__tests__/test_data_loader_validation.py) |
| `REQ-00-04` | MAE, RMSE, MAPE (`%`) đúng công thức, lỗi khi `y_true` có 0 | `[PASS]` | [`metrics/__init__.py`](../../../../src/lab/lab_2/src/metrics/__init__.py), [`test_metrics.py`](../../../../src/lab/lab_2/src/__tests__/test_metrics.py) |
| `REQ-00-05` | Lưu/tải PNG/CSV/`summary.json` qua `utils` vào `results/exercise_N_<tên>/` | `[PASS]` | [`utils/artifact_io.py`](../../../../src/lab/lab_2/utils/artifact_io.py), [`utils/__tests__/test_artifact_io.py`](../../../../src/lab/lab_2/utils/__tests__/test_artifact_io.py) |
| `REQ-00-06` | Unit test cho mỗi module, không cần mạng khi có cache | `[PASS]` | `config/__tests__/` (4) + `src/__tests__/` (14) |

### 1.2 `LAB2-EX1` (`PHASE_01_ARIMA_DATASET1.md`, Bài 1)

| Mã | Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---|---|
| `REQ-01-01` | Load dataset 1 bằng `data_loader` | `[PASS]` | [`01_eda_dataset1.ipynb`](../../../../src/lab/lab_2/notebook/01_eda_dataset1.ipynb) ô 2 |
| `REQ-01-02` | `date` thành `DatetimeIndex` | `[PASS]` | ô 2, 4; [`cleaning.py`](../../../../src/lab/lab_2/src/data_loader/cleaning.py) |
| `REQ-01-03` | Vẽ đồ thị chuỗi thời gian | `[PASS]` | [`01_original_series.png`](../../../../src/lab/lab_2/results/exercise_1_eda/01_original_series.png), [`visualization/__init__.py`](../../../../src/lab/lab_2/src/visualization/__init__.py) |
| `REQ-01-14` (Bài 1) | Trả lời 3 câu hỏi bằng số liệu thật | `[PASS]` | ô 13 notebook, §3 [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_1_eda/REPORT.md) |

---

## 2. KIẾN TRÚC & HỢP ĐỒNG MODULE

5 package trong `src/` + 1 package `utils/` (tổng 11 file `.py`, không comment/docstring theo Rule 034–036):

| Package | File | Hàm public |
|---|---|---|
| `config_loader` | `__init__.py`, `paths.py`, `environment.py`, `loader.py` | `get_lab_dir`, `resolve_lab_paths`, `load_env`, `load_config`, `validate_config` |
| `data_loader` | `__init__.py`, `acquisition.py`, `cleaning.py` | `load_series`, `load_raw_dataframe`, `ensure_raw_dataset`, `clean_series` |
| `metrics` | `__init__.py` | `compute_metrics` → `{"mae", "rmse", "mape"}` |
| `visualization` | `__init__.py` | `plot_series`, `plot_rolling_statistics`, `plot_monthly_profile` → `Figure` |
| `utils` | `__init__.py`, `artifact_io.py` | `ensure_exercise_output_dir`, `save_figure`, `save_dataframe_csv`, `save_summary_json` (mọi thao tác lưu/tải artifact) |

**Luồng dữ liệu:**

```text
config/config.yaml ─► config_loader ─► data_loader (Data.CSV → data/raw/a10.csv | URL)
                                     ─► notebook/01_eda_dataset1.ipynb
                                         ├► visualization → utils.artifact_io (3 PNG)
                                         └► pandas groupby/rolling → utils.artifact_io (3 CSV, summary.json)
metrics sẵn sàng cho EX5/EX6
```

---

## 3. DỮ LIỆU & QUẢN LÝ BÍ MẬT

| Tệp | Vai trò | Kích thước | SHA-256 (16 ký tự đầu) |
|---|---|---:|---|
| `data/Data.CSV` | Seed do Human cung cấp (`a10.csv`) | 4 668 B | `c97916dcaa0b0944` |
| `data/raw/a10.csv` | Cache dataset 1, byte-for-byte = `Data.CSV` | 4 668 B | `c97916dcaa0b0944` |
| `data/raw/airline-passengers.csv` | Cache dataset 2 (144 quan sát) | 2 180 B | `8cb51be753a718d9` |
| `.env` | `LAB2_ENV=local`, bị gitignore | 48 B | — |
| `.env.example` | Template được commit | 48 B | — |

Cơ chế cache-first: `data/raw/<filename>` tồn tại → đọc ngay; ngược lại seed từ `data/Data.CSV` (chỉ dataset 1) → nếu vẫn thiếu tải URL với `User-Agent`, ghi vào `<filename>.part` rồi `os.replace` sau khi retry/timeout từ config; lỗi để lại thông báo rõ ràng, không tạo file rỗng.

---

## 4. ARTIFACT & OUTPUT NOTEBOOK

### 4.1 Tồn kho `results/exercise_1_eda/`

| Loại | Tệp | Kích thước |
|---|---|---:|
| PNG (3) | `01_original_series.png`, `02_rolling_statistics.png`, `03_monthly_profile.png` | 84 163 / 102 611 / 25 163 B |
| CSV (3) | `eda_descriptive_stats.csv`, `monthly_profile.csv`, `yearly_mean.csv` | 163 / 489 / 423 B |
| JSON (1) | `summary.json` | 990 B |
| MD (1) | `REPORT.md` (5W1H + 3 câu hỏi) | 9 605 B |

### 4.2 Trạng thái thực thi notebook

| Notebook | Cell tổng | Code cell | Đã chạy | Lỗi | Ảnh `image/png` inline |
|---|---:|---:|---:|---:|---:|
| `01_eda_dataset1.ipynb` | 14 | 6 | 6 | 0 | 3 |

Khớp 3 PNG lưu đĩa; chạy sạch bằng `nbconvert --execute --inplace`; không có đường dẫn máy cá nhân trong output.

---

## 5. SỐ LIỆU KIỂM CHỨNG (từ `summary.json`)

| Chỉ số | Giá trị | Kiểm chứng |
|---|---:|---|
| `n_obs` / `start` / `end` / `freq` | `204` / `1991-07-01` / `2008-06-01` / `MS` | `[PASS]` khớp `Data.CSV` |
| `mean` / `std` / `min` / `median` / `max` | `10.6944` / `5.9570` / `2.81452` / `9.3193` / `29.6654` | `[PASS]` khớp `eda_descriptive_stats.csv` |
| `first_12m_mean` → `last_12m_mean` | `3.4945` → `23.1710` | `[PASS]` (~6.63 lần) |
| `rolling_std_first_valid` → `rolling_std_last` (`w=12`) | `0.6300` → `2.9587` | `[PASS]` (~4.70 lần) |
| `acf_lag_1` / `acf_lag_12` | `0.9289` / `0.9829` | `[PASS]` |
| `monthly_mean_peak_month` / `peak` | `1` / `14.1715` | `[PASS]` khớp `monthly_profile.csv` |
| `monthly_mean_trough_month` / `trough` | `2` / `8.6128` | `[PASS]` khớp `monthly_profile.csv` |
| `monthly_peak_trough_ratio` | `1.6454` | `[PASS]` |

**Kiểm chứng độc lập `compute_metrics`** trên `y_true = [10, 20, 0]` không được phép (ném `ValueError`); trên `y_true = [10, 20, 30]`, `y_pred = [12, 16, 27]` → MAE `3.0000`, RMSE `sqrt(29/3) = 3.1091`, MAPE `12.5926%` — khớp [`test_metrics.py`](../../../../src/lab/lab_2/src/__tests__/test_metrics.py).

---

## 6. KIỂM THỬ TỰ ĐỘNG 4 TẦNG

Lệnh từ gốc repo: `python -m pytest src/lab/lab_2 -q` → **35 passed**.

| Tầng | Thư mục | Số test | Phạm vi |
|---|---|---:|---|
| Cấu hình | [`config/__tests__/test_config.py`](../../../../src/lab/lab_2/config/__tests__/test_config.py) | 4 | schema, khóa thiếu, resolve path/.env |
| Module `src/` | [`src/__tests__/`](../../../../src/lab/lab_2/src/__tests__/) | 13 | cache-first/seed/URL, 204/144, trùng/thiếu/NaN, metrics |
| Lưu/tải `utils/` | [`utils/__tests__/test_artifact_io.py`](../../../../src/lab/lab_2/utils/__tests__/test_artifact_io.py) | 1 | PNG/CSV/`summary.json` qua `utils.artifact_io` |
| Notebook smoke | [`notebook/__tests__/test_01_eda_dataset1_smoke.py`](../../../../src/lab/lab_2/notebook/__tests__/test_01_eda_dataset1_smoke.py) | 1 | 5-field header, execution_count, không lỗi |
| Bàn giao & style | [`__tests__/`](../../../../src/lab/lab_2/__tests__/) | 16 | hợp đồng artifact/5W1H/summary.json + Rule 034–036 (11 file AST, 4 file quét comment, 1 contract) |

> Tầng bàn giao gồm `test_lab2_ex1_deliverables.py` (1 test hợp đồng đầy đủ) và `test_lab2_code_style.py` (15 test parametrized). Bộ test được thiết kế mở rộng: khi EX2–EX6 hoàn thành, thêm file test vào từng tầng tương ứng.

---

## 7. QUY TẮC & GHI CHÚ KỸ THUẬT

- **Tuân thủ quy tắc**: plan before process lập và được Human duyệt trước khi code ([`LAB2_INF_EX1_PREPROCESS_PLAN.md`](../../../plan/plan_before_process/lab2/LAB2_INF_EX1_PREPROCESS_PLAN.md)); code không comment/docstring/icon (Rule 034–036); báo cáo kết quả kèm 5W1H ([`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md)); notebook có 5-field header + `References & Consumed Artifacts`; không hardcode tham số.
- **Phân ranh giới EX1 / EX2**: EDA chỉ đánh giá sơ bộ khả năng dừng bằng rolling statistics và `ACF(1)`; không gọi `adfuller` để giữ nguyên phân công `stationarity.run_adf` cho `LAB2-EX2`.
- **Xử lý lỗi đã gặp**: (1) `pd.DataFrame(summary, index=["value"]).T` lỗi khi `summary` chứa danh sách `artifacts` → đổi sang `pd.Series(summary, name="value").to_frame()`; (2) bộ kiểm style nhầm hex color `"#1f4e79"` thành comment → tách phần string literal trước khi kiểm `#`; (3) link trong markdown cell 11 trỏ sai tới `02_adf_original_series.ipynb` → sửa tới `LAB2-PLAN.MD` và chạy lại notebook.
- **Bảo mật**: `.env` bị gitignore; chỉ commit `.env.example` với giá trị không nhạy cảm `LAB2_ENV=local`.

---

## 8. PHẠM VI CHƯA THUỘC AUDIT

`LAB2-EX2`–`LAB2-EX7` (ADF, sai phân, ACF/PACF, ARIMA, SARIMA, báo cáo tổng hợp) chưa triển khai; các module `stationarity`, `diagnostics`, `arima_model`, `sarima_model`, notebook `02`–`06`, thư mục `results/exercise_2_*`–`exercise_7_*` sẽ được audit riêng khi hoàn thành.
