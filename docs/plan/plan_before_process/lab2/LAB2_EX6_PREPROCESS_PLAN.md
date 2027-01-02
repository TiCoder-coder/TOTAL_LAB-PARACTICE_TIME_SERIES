# LAB2-EX6 — PRE-PROCESS PLAN (Cập nhật: Chia 80/20 & Hoàn thiện SARIMA + So sánh ARIMA)

- **Motivation/Background**: Human cập nhật yêu cầu cho bài nâng cao (`LAB2-EX6` trên `AirPassengers.csv`, 144 quan sát 1949–1960, `s = 12`): chuyển cách chia train/test sang **tỷ lệ 80/20** (`split.test_ratio = 0.2` → `train` 115 tháng `1949-01`..`1958-07`, `test` 29 tháng `1958-08`..`1960-12`), chốt tham số **`SARIMA(1, 1, 1)(1, 1, 1)[12]`**, mô hình đối chứng **`ARIMA(1, 1, 1)`**, và đồng bộ lại `LAB2-PLAN.MD` + `PHASE_02_SARIMA_ADVANCED.md` theo quy tắc No Silent Drift.
- **Purpose**: Map toàn bộ yêu cầu `REQ-02-01` → `REQ-02-07` của [`PHASE_02_SARIMA_ADVANCED.md`](../../plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md) sang module trong `src/lab/lab_2/src/` (`sarima_model`, `visualization.plot_model_comparison`), notebook `06_sarima_advanced.ipynb`, artifact trong `results/exercise_6_sarima_advanced/`, `REPORT.md` và bộ kiểm thử để Human duyệt trước khi triển khai (Rule 010–016 của [`rule_code.md`](../../../rule_for_human&AI/rule_code/rule_code.md)).
- **Overview Pipeline**: AUDIT → cập nhật plan này → STOP chờ Human duyệt → cập nhật `LAB2-PLAN.MD` & `PHASE_02_SARIMA_ADVANCED.md` sang 80/20 → triển khai tuần tự (`sarima_model` → `plot_model_comparison` → unit test → chạy lại full `06_sarima_advanced.ipynb` trên 80/20 → `REPORT.md` → smoke & deliverables tests + regression) → báo cáo kết quả.
- **Detailed Plan**: §0 Audit & Context Read Manifest · §1 Scope, Ownership & Dependencies · §2 Requirement Mapping (Rule 014) · §3 Files dự kiến & ràng buộc kiến trúc · §4 Thứ tự thực thi tuần tự · §5 Chiến lược kiểm chứng & tiêu chí nghiệm thu · §6 Rủi ro & điều kiện dừng · §7 User Approval Gate.
- **References**: [`working_rule.md`](../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md), [`architecture_rule.md`](../../../rule_for_human&AI/architecture_rule/architecture_rule.md), [`rule_code.md`](../../../rule_for_human&AI/rule_code/rule_code.md), [`MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`NOTEBOOK_HEADER_CONVENTION.md`](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_02_SARIMA_ADVANCED.md`](../../plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md), [`config.yaml`](../../../../src/lab/lab_2/config/config.yaml).
- **Created**: `2026-12-28T22:15:00+07:00`
- **Last Updated**: `2026-12-29T12:28:00+07:00`

`[STATUS: COMPLETED]`

---

## 0. AUDIT & CONTEXT READ MANIFEST

### 0.1 Codebase State Summary

- **Branch**: `lab2.v8`
- **Đã có từ Giai đoạn 1**: `split_by_date` (`arima_model/split.py`), `seasonal_lag_summary` (`diagnostics/seasonal.py`), `plot_train_test_series` & `plot_stl_decomposition` (`visualization/sarima.py`), `test_sarima_stage1.py`, `06_sarima_advanced.ipynb` (đang chạy theo mốc cũ `1960-01-01`).
- **Đã có từ EX5**: `fit_arima`, `forecast_arima`, `split_train_test` (`arima_model`), `residual_diagnostics` (`diagnostics`), `plot_residual_diagnostics`, `plot_forecast` (`visualization`), `compute_metrics` (`metrics`).
- **Chưa có cho Giai đoạn 2**: package `src/sarima_model/` (`fit_sarima`, `forecast_sarima`, `compare_models`), `plot_model_comparison` trong `src/visualization/`, phần 4–7 trong `06_sarima_advanced.ipynb`, `results/exercise_6_sarima_advanced/REPORT.md`, `test_sarima_model.py`, `test_06_sarima_smoke.py`, `test_lab2_ex6_deliverables.py`.

---

## 1. SCOPE, OWNERSHIP & DEPENDENCIES

- **Phase ID**: `LAB2-EX6` (Hoàn thiện toàn bộ `REQ-02-01` → `REQ-02-07` theo chuẩn 80/20).
- **Tham số & quy ước đã chốt với Human**:
  - Chia dữ liệu: `split_train_test(series, test_ratio=config["split"]["test_ratio"])` (`0.2`) → `train` = **115 tháng** (`1949-01-01` → `1958-07-01`), `test` = **29 tháng** (`1958-08-01` → `1960-12-01`), giữ thứ tự thời gian, không shuffle.
  - Mô hình SARIMA: `order = (1, 1, 1)`, `seasonal_order = (1, 1, 1, 12)`.
  - Mô hình ARIMA đối chứng: `order = (1, 1, 1)`.
  - Cập nhật tài liệu `LAB2-PLAN.MD` và `PHASE_02_SARIMA_ADVANCED.md` từ mốc `1960-01-01` sang tỷ lệ `80/20` (115/29).
- **Ngoài phạm vi**: Biến đổi log/Box-Cox, auto-ARIMA, báo cáo tổng hợp `LAB2-EX7`.

---

## 2. REQUIREMENT MAPPING (Rule 014)

| Req ID | Yêu cầu (đã cập nhật 80/20) | Bước | Module / File | Kiểm thử | Đầu ra chứng minh |
|---|---|---|---|---|---|
| Doc Sync | Cập nhật `LAB2-PLAN.MD` & `PHASE_02_SARIMA_ADVANCED.md` sang chia 80/20 (115/29) | B1 | `LAB2-PLAN.MD`, `PHASE_02_SARIMA_ADVANCED.md` | Review diff | 2 file `.md` cập nhật timestamp & nội dung |
| `REQ-02-01` | Chia 80/20 ngay từ đầu; vẽ line plot (`train` 115 nét liền, `test` 29 nét đứt) + STL Decomposition trên `train` | B5 | `arima_model.split_train_test`, `visualization.plot_train_test_series`, `visualization.plot_stl_decomposition` | `test_06_sarima_smoke.py`, `test_lab2_ex6_deliverables.py` | `01_train_test_series.png`, `02_stl_decomposition_train.png` |
| `REQ-02-02` | ADF trên chuỗi `train` gốc (115 điểm) | B5 | `stationarity.run_adf` | `test_stationarity.py`, `test_lab2_ex6_deliverables.py` | `adf_results.csv`, `summary.json` |
| `REQ-02-03` | Sai phân `d=1` và `d=1, D=1, s=12` trên `train` (còn 102 điểm); vẽ chuỗi sau sai phân & chạy ADF | B5 | `stationarity.difference_series`, `stationarity.run_adf`, `visualization.plot_series` | `test_stationarity.py`, `test_lab2_ex6_deliverables.py` | `03_differenced_series_train.png`, `adf_results.csv`, `summary.json` |
| `REQ-02-04` | Vẽ ACF/PACF (`nlags=40`) trên `train` sau sai phân (`n=102`); xuất bảng lag thấp & `seasonal_lag_summary` | B5 | `diagnostics.acf_pacf_table`, `diagnostics.seasonal_lag_summary`, `visualization.plot_acf_pacf` | `test_sarima_stage1.py`, `test_lab2_ex6_deliverables.py` | `04_acf_pacf_train_diff.png`, `acf_pacf_train_diff.csv`, `seasonal_lag_summary.csv` |
| `REQ-02-05` | Fit `SARIMA(1,1,1)(1,1,1)[12]` trên `train` (115 điểm); ghi AIC, BIC, `converged`, `warnings`; chẩn đoán phần dư (`skip_first = 13`, Ljung-Box `[10, 20]`) | B2, B5 | `sarima_model.fit_sarima`, `diagnostics.residual_diagnostics`, `visualization.plot_residual_diagnostics` | `test_sarima_model.py`, `test_lab2_ex6_deliverables.py` | `05_sarima_residual_diagnostics.png`, `residual_diagnostics.csv`, `summary.json` |
| `REQ-02-06` | Forecast 1 lần 29 tháng (`steps=29`, index khớp `test`); tính MAE, RMSE, MAPE | B2, B5 | `sarima_model.forecast_sarima`, `metrics.compute_metrics` | `test_sarima_model.py`, `test_lab2_ex6_deliverables.py` | `forecast_vs_actual.csv`, `model_comparison.csv`, `summary.json` |
| `REQ-02-07` | Fit `ARIMA(1,1,1)` trên `train` (115 điểm), forecast 29 tháng; dùng `compare_models` lập bảng so sánh & `plot_model_comparison` vẽ Train/Test/ARIMA/SARIMA | B2, B3, B5 | `arima_model.fit_arima`, `arima_model.forecast_arima`, `sarima_model.compare_models`, `visualization.plot_model_comparison` | `test_sarima_model.py`, `test_lab2_ex6_deliverables.py` | `06_model_comparison_forecast.png`, `model_comparison.csv`, `REPORT.md` |

### Hợp đồng hàm mới (khớp `PHASE_02` §2.1 & chuẩn `arima_model`)

1. `sarima_model.fit_sarima(train: pd.Series, order: tuple[int, int, int], seasonal_order: tuple[int, int, int, int]) -> dict[str, Any]`
   - Validate `train` qua `validate_series_for_arima`, `order` (3 int `>= 0`), `seasonal_order` (4 int: `P, D, Q >= 0`, `s >= 1`).
   - Fit `statsmodels.tsa.statespace.sarimax.SARIMAX(train, order=order, seasonal_order=seasonal_order).fit(disp=False)` trong `warnings.catch_warnings(record=True)`.
   - Trả `dict`: `order`, `seasonal_order`, `aic`, `bic`, `converged` (`bool(res.mle_retvals.get("converged", False))`), `warnings` (`list[str]`), `resid` (`pd.Series`), `result`.
2. `sarima_model.forecast_sarima(fit: dict[str, Any], steps: int, index: pd.Index) -> pd.Series`
   - Validate `steps >= 1`, `len(index) == steps`; gọi `fit["result"].forecast(steps=steps)`, gán `index`, tên `"forecast"`, `float64`, kiểm không `NaN`.
3. `sarima_model.compare_models(rows: dict[str, dict[str, float]]) -> pd.DataFrame`
   - Tạo DataFrame gồm `model`, `mae`, `rmse`, `mape` (+ các cột phụ nếu có như `aic`, `bic`, `converged`), sắp xếp theo `rmse` tăng dần.
4. `visualization.plot_model_comparison(train: pd.Series, test: pd.Series, forecasts: dict[str, pd.Series], title: str = "SARIMA vs ARIMA Forecast Comparison", figsize: tuple[float, float] = (11.0, 4.5)) -> Figure`
   - Vẽ `train` (nét liền), `test` (nét đứt thực tế), và các đường dự báo trong `forecasts` (màu/nét phân biệt rõ), vạch dọc tại `test.index[0]`.

---

## 3. FILES DỰ KIẾN TẠO / SỬA & RÀNG BUỘC KIẾN TRÚC

### 3.1 Tạo mới / sửa trong `src/lab/lab_2/` & `docs/plan/`

- `docs/plan/plan_overview/lab2/LAB2-PLAN.MD` & `docs/plan/plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md`: cập nhật cách chia `80/20` (115/29).
- `src/sarima_model/__init__.py`, `modeling.py`, `comparison.py`, `README.md`.
- `src/visualization/sarima.py` & `__init__.py`: bổ sung `plot_model_comparison`.
- `src/__tests__/test_sarima_model.py`: unit test cho `fit_sarima`, `forecast_sarima`, `compare_models`, `plot_model_comparison`.
- `notebook/06_sarima_advanced.ipynb`: thực thi trọn bộ 7 bước trên 80/20.
- `notebook/__tests__/test_06_sarima_smoke.py` & `__tests__/test_lab2_ex6_deliverables.py`.
- `results/exercise_6_sarima_advanced/`: 6 biểu đồ `.png`, 5 bảng `.csv` (`adf_results.csv`, `acf_pacf_train_diff.csv`, `seasonal_lag_summary.csv`, `residual_diagnostics.csv`, `forecast_vs_actual.csv`, `model_comparison.csv`), `summary.json`, `REPORT.md`, `README.md`.

### 3.2 Files tuyệt đối KHÔNG thay đổi

- Toàn bộ `.agents/`, `docs/rule_for_human&AI/`, `src/lab/lab_1/`, và toàn bộ notebook/kết quả/module EX1–EX5.
- `config/config.yaml` (dùng `split.test_ratio: 0.2`, `seasonal.period: 12`, `seasonal.d: 1`, `seasonal.D: 1` có sẵn).

### 3.3 Ràng buộc bắt buộc

- `test_lab2_code_style.py`: 0 comment `#`, 0 docstring, 0 emoji/icon trong toàn bộ file `.py`.
- `RESULTS_REPORTING.md`: mọi bảng số liệu kèm khối 5W1H, số liệu trong `REPORT.md` khớp 100% `summary.json`/CSV.

---

## 4. THỨ TỰ THỰC THI TUẦN TỰ (Rule 020–022)

1. **B1 (Doc Sync)**: Cập nhật `LAB2-PLAN.MD` và `PHASE_02_SARIMA_ADVANCED.md` sang `80/20` (115/29).
2. **B2 (`sarima_model`)**: Tạo `src/sarima_model/` (`modeling.py`, `comparison.py`, `__init__.py`, `README.md`).
3. **B3 (`visualization.plot_model_comparison`)**: Bổ sung `plot_model_comparison` vào `src/visualization/sarima.py` và export ở `visualization/__init__.py`.
4. **B4 (Unit tests & code style)**: Tạo `src/__tests__/test_sarima_model.py`, chạy `pytest` + `test_lab2_code_style.py`.
5. **B5 (Notebook `06_sarima_advanced.ipynb`)**: Cập nhật và thực thi trọn bộ notebook (chia 80/20, chạy lại Giai đoạn 1 trên 115 train + Giai đoạn 2 `SARIMA(1,1,1)(1,1,1)[12]` vs `ARIMA(1,1,1)` trên 29 test).
6. **B6 (`REPORT.md`, Smoke & Deliverables tests, Regression)**: Viết `results/exercise_6_sarima_advanced/REPORT.md` + `README.md`, tạo `test_06_sarima_smoke.py` và `test_lab2_ex6_deliverables.py`, chạy toàn bộ kiểm thử EX6 + regression EX1–EX5.

---

## 5. TIÊU CHÍ NGHIỆM THU

- `split_train_test(series, 0.2)` chia đúng `115` train (`1949-01`..`1958-07`) / `29` test (`1958-08`..`1960-12`).
- `06_sarima_advanced.ipynb` chạy sạch lỗi từ đầu đến cuối.
- Có đầy đủ 6 biểu đồ `.png`, các bảng `.csv`, `summary.json`, `REPORT.md` (5W1H + đối chiếu `SARIMA(1,1,1)(1,1,1)[12]` vs `ARIMA(1,1,1)`).
- Toàn bộ unit test, smoke test, deliverables test và `test_lab2_code_style.py` pass 100%.

---

## 6. RỦI RO & ĐIỀU KIỆN DỪNG

- `SARIMA(1,1,1)(1,1,1)[12]` trên 115 điểm có thể phát sinh cảnh báo hội tụ từ `SARIMAX`: ghi nhận trung thực `converged` và `warnings` vào `summary.json` và `REPORT.md`, không tắt cảnh báo.

---

## 7. USER APPROVAL GATE

- Trạng thái hiện tại: **`WAITING_FOR_USER_APPROVAL`** (Rule 015–016 của `rule_code.md`).
- Chờ Human duyệt plan này để bắt đầu thực thi từ B1.
