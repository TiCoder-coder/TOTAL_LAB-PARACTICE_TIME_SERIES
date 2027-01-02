# LAB2-EX5 — PRE-PROCESS PLAN (Plan Before Process)

- **Motivation/Background**: Bài 5 (`LAB2-EX5`) là bước chốt chuỗi phân tích ARIMA trên Dataset 1 (`a10.csv`): chia train/test theo thứ tự thời gian (80/20), thiết lập và fit mô hình ARIMA trên tập train, chẩn đoán phần dư, dự báo trên tập test và đánh giá bằng MAE/RMSE/MAPE. Rule 010–016 của [`rule_code.md`](../../../rule_for_human&AI/rule_code/rule_code.md) và [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) §1.6 yêu cầu lập pre-process plan, làm rõ mọi điểm chưa rõ / giả định và chờ Human duyệt trước khi triển khai code.
- **Purpose**: Map toàn bộ yêu cầu `REQ-01-09` đến `REQ-01-13`, 9 câu hỏi của `REQ-01-14` và yêu cầu chống data leakage ở [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) §2.1 sang package `arima_model`, mở rộng `diagnostics` và `visualization`, notebook `05_arima_forecast_evaluation.ipynb`, artifact `results/exercise_5_arima/` và bộ kiểm thử 4 tầng.
- **Overview Pipeline**: AUDIT (đọc rules, ADRs, plan, toàn bộ mã nguồn/notebook/test/artifact EX1–EX4) → ANALYSIS → lập plan này → STOP chờ Human verify & chốt D1–D6 → triển khai tuần tự trên nhánh `lab2.v7` → kiểm chứng 4 tầng & regression.
- **Detailed Plan**: §0 Audit & Context Read Manifest · §1 Scope, Ownership & Dependencies · §2 Requirement Mapping (Rule 014) · §3 Files dự kiến & ràng buộc kiến trúc · §4 Thứ tự thực thi tuần tự · §5 Chiến lược kiểm chứng, regression & tiêu chí nghiệm thu · §6 Rủi ro & điểm cần Human chốt (D1–D6) · §7 User Approval Gate.
- **References**: [`working_rule.md`](../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md), [`architecture_rule.md`](../../../rule_for_human&AI/architecture_rule/architecture_rule.md), [`rule_code.md`](../../../rule_for_human&AI/rule_code/rule_code.md), [`CODEBASE_AUDIT.md`](../../../../.agents/rules/CODEBASE_AUDIT.md), [`MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`NOTEBOOK_HEADER_CONVENTION.md`](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`COMMIT_CONVENTION.md`](../../../../.agents/rules/COMMIT_CONVENTION.md), [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_00_INFRASTRUCTURE.md`](../../plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md), [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`LAB2_EX4_PREPROCESS_PLAN.md`](LAB2_EX4_PREPROCESS_PLAN.md), [`REPORT.md` Bài 3](../../../../src/lab/lab_2/results/exercise_3_differencing/REPORT.md), [`REPORT.md` Bài 4](../../../../src/lab/lab_2/results/exercise_4_acf_pacf/REPORT.md), [`summary.json` Bài 4](../../../../src/lab/lab_2/results/exercise_4_acf_pacf/summary.json), [`config.yaml`](../../../../src/lab/lab_2/config/config.yaml).
- **Created**: `2026-12-28T21:20:00+07:00`
- **Last Updated**: `2026-12-28T21:51:00+07:00`

[STATUS: COMPLETED]

---

## 0. AUDIT & CONTEXT READ MANIFEST

### 0.1 Codebase Drift Audit Summary (Strictly Read-Only)

- **Branch / Revision**: `lab2.v6` (`HEAD: 1136bb0`)
- **Working Tree**: `Clean` trước khi tạo file plan này.
- **Findings**:
  - FOLDER_STRUCTURE alignment: `src/lab/lab_2/` đã hoàn tất `LAB2-INF` và `LAB2-EX1`..`LAB2-EX4` (`config_loader`, `data_loader`, `metrics`, `stationarity`, `diagnostics`, `visualization`, `utils`, notebook `01`..`04`, `results/exercise_1_eda`..`exercise_4_acf_pacf`). Chưa có `arima_model`, `residual_diagnostics`, `plot_residual_diagnostics`, `plot_forecast`, notebook `05`, `results/exercise_5_arima/`.
  - Package imports: các notebook và test dùng pattern `sys.path.insert(0, str(LAB_DIR / "src"))` và `sys.path.insert(0, str(LAB_DIR))`; không dùng cross-lab import.
  - Claimed artifacts: toàn bộ artifact được khai báo trong `summary.json` của EX1–EX4 đều tồn tại trên đĩa.
  - **Pre-existing Finding #1 (Test bug có sẵn trên `lab2.v6`)**: [`test_metrics_contract.py`](../../../../src/lab/lab_2/src/metrics/__tests__/test_metrics_contract.py) assert `mae == 5/3` và `rmse == sqrt(3)` cho `y_true=[10, 20, 30]`, `y_pred=[8, 22, 27]`, trong khi giá trị đúng theo công thức là `mae = 7/3` và `rmse = sqrt(17/3)` (commit `3c10051` đã ghi nhận: *"Pre-existing failure in test_metrics_contract.py is unrelated"*). Không tự ý sửa nếu chưa có xác nhận của Human (Rule 069).
  - **Pre-existing Finding #2 (Dữ liệu gitignored trên bản clone mới)**: `data/` bị `.gitignore` nên `src/lab/lab_2/data/raw/a10.csv` và `src/lab/lab_1/data/raw/AirPassengers.csv` chưa có trên máy sau khi clone. `a10.csv` sẽ được `data_loader` tự tải cache-first từ URL đề; thiếu `AirPassengers.csv` không chặn Bài 5 nhưng sẽ làm 2 test của `dataset2` fail nếu chạy toàn bộ suite `pytest src/lab/lab_2`.
  - **Pre-existing Finding #3 (Môi trường Python local)**: Python 3.12 hệ thống chưa cài các thư viện trong [`requirements.txt`](../../../../src/lab/lab_2/requirements.txt) (`statsmodels`, `nbformat`, `nbconvert`, `ipykernel`). Cần tạo `.venv` cục bộ (đã nằm trong `.gitignore`).
  - **Pre-existing Finding #4 (Bậc `d` chưa chốt ở EX3)**: [`summary.json` Bài 3](../../../../src/lab/lab_2/results/exercise_3_differencing/summary.json) đặt `decision_status = "inconclusive"`, `candidate_d = [1, 2]`, `adf_only_d = 2`. [`REPORT.md` Bài 4](../../../../src/lab/lab_2/results/exercise_4_acf_pacf/REPORT.md) chọn `d = 1` dựa trên KPSS và dấu hiệu sai phân thừa ở `d = 2`, đồng thời lưu ý EX3/EX4 chạy trên toàn chuỗi 204 điểm nên Bài 5 phải chạy lại bước chọn ứng viên trên tập train.
- **Verdict**: `DRIFT / PRE-EXISTING FINDINGS DETECTED - WAITING HUMAN ALIGNMENT (D1–D6)`

### 0.2 Context Read Manifest (Rule 044 & Rule 113–115)

| # | Nguồn đã đọc | Loại | Trạng thái | Hợp đồng / ràng buộc rút ra |
|---:|---|---|---|---|
| 1 | [`.agents/rules/`](../../../../.agents/rules/AGENT_AI.md) (`AGENT_AI`, `CODEBASE_AUDIT`, `COMMIT_CONVENTION`, `MD_CONVENTION`, `NAMING_CONVENTION`, `NOTEBOOK_HEADER_CONVENTION`, `RESULTS_REPORTING`, `SIGNATURE`) | `.md` | Đã đọc | 6-stage workflow, header 7-field, 5W1H bắt buộc, 5-field notebook header, `Companion-Doc:` trailer |
| 2 | [`working_rule.md`](../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md), [`architecture_rule.md`](../../../rule_for_human&AI/architecture_rule/architecture_rule.md), [`flow_to_code_architecture.md`](../../../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md), [`rule_code.md`](../../../rule_for_human&AI/rule_code/rule_code.md), [`ADR-001..004`](../../../architecture/adr/README.md) | `.md` | Đã đọc | Pre-process plan trước code, chờ approval, tuần tự, không comment/docstring/icon (Rule 034–036), Test firewall (Rule 075–076) |
| 3 | [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_00_INFRASTRUCTURE.md`](../../plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md), [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`PHASE_02_SARIMA_ADVANCED.md`](../../plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md), [`PHASE_03_FINAL_REPORT.md`](../../plan_detail/lab2/PHASE_03_FINAL_REPORT.md) | `.md` | Đã đọc | `REQ-01-09`..`14`, 9 câu hỏi Bài 5, hợp đồng `arima_model`/`diagnostics`/`visualization`, bước chọn ứng viên lại trên train |
| 4 | [`LAB2_INF_EX1_PREPROCESS_PLAN.md`](LAB2_INF_EX1_PREPROCESS_PLAN.md), [`LAB2_EX2_PREPROCESS_PLAN.md`](LAB2_EX2_PREPROCESS_PLAN.md), [`LAB2_EX4_PREPROCESS_PLAN.md`](LAB2_EX4_PREPROCESS_PLAN.md), [`CODE_BASE_AUDIT.md`](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md) | `.md` | Đã đọc | Pattern tổ chức module, test, `REPORT.md`, commit của nhóm |
| 5 | Toàn bộ [`src/lab/lab_2/config/config.yaml`](../../../../src/lab/lab_2/config/config.yaml), `src/*`, `utils/*`, `notebook/01..04`, `results/exercise_1..4`, toàn bộ `__tests__/` | `.yaml`, `.py`, `.ipynb`, `.json`, `.csv`, `.md` | Đã đọc | `test_lab2_code_style.py` quét AST cấm docstring & `#`; `visualization.theme` chuẩn màu; `utils.artifact_io` chuẩn lưu file |

Xác nhận cổng đọc:
- `WORKING_RULE_READ = true`
- `ARCHITECTURE_RULE_READ = true`
- `RULE_CODE_READ = true`
- `PHASE_DETAIL_READ_COMPLETE = true`
- `RELATED_FILE_READ_COMPLETE = true`

---

## 1. SCOPE, OWNERSHIP & DEPENDENCIES

- **Phase ID**: `LAB2-EX5` (Bài 5 của `PHASE-01`), người phụ trách: **Hoàng Văn Hưng**.
- **Nhánh**: `lab2.v7`, tách từ `lab2.v6` (`1136bb0`).
- **Mục tiêu**: Xây dựng đầy đủ pipeline ARIMA trên Dataset 1 (`a10.csv`, 204 quan sát): chia train/test 80/20 không shuffle → lặp lại kiểm tra dừng & ACF/PACF chọn ứng viên trên train → fit các mô hình ARIMA trên train và ghi AIC/BIC/hội tụ → chẩn đoán phần dư (vẽ theo thời gian & ACF, kiểm tra mean ≈ 0 và Ljung-Box) → dự báo 1 lần trên toàn bộ tập test và vẽ Train/Test/Forecast → đánh giá MAE, RMSE, MAPE → trả lời đủ 9 câu hỏi Bài 5 bằng số liệu thực đo kèm 5W1H.
- **Upstream dependencies (đã hoàn tất)**:
  - `LAB2-INF`: [`config_loader`](../../../../src/lab/lab_2/src/config_loader/__init__.py), [`data_loader`](../../../../src/lab/lab_2/src/data_loader/__init__.py), [`metrics`](../../../../src/lab/lab_2/src/metrics/__init__.py), [`utils.artifact_io`](../../../../src/lab/lab_2/utils/artifact_io.py), [`visualization.theme`](../../../../src/lab/lab_2/src/visualization/theme.py), [`visualization.tables`](../../../../src/lab/lab_2/src/visualization/tables.py).
  - `LAB2-EX3`: [`stationarity.difference_series`](../../../../src/lab/lab_2/src/stationarity/differencing.py), [`stationarity.assessment.assess_differencing`](../../../../src/lab/lab_2/src/stationarity/assessment.py).
  - `LAB2-EX4`: [`diagnostics.acf_pacf_table`](../../../../src/lab/lab_2/src/diagnostics/acf_pacf.py), [`diagnostics.find_cutoff_lag`](../../../../src/lab/lab_2/src/diagnostics/acf_pacf.py), [`diagnostics.differencing_checks`](../../../../src/lab/lab_2/src/diagnostics/differencing_checks.py), [`summary.json` Bài 4](../../../../src/lab/lab_2/results/exercise_4_acf_pacf/summary.json).
- **Downstream dependencies**:
  - `LAB2-EX6` ([`PHASE_02_SARIMA_ADVANCED.md`](../../plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md)): sẽ tái sử dụng `arima_model` (`fit_arima`, `forecast_arima`) và `diagnostics.residual_diagnostics` trên Dataset 2 → giao diện hàm phải bám sát hợp đồng §2.2–§2.3 của `PHASE_01`, không hardcode tham số của Dataset 1.
  - `LAB2-EX7` ([`PHASE_03_FINAL_REPORT.md`](../../plan_detail/lab2/PHASE_03_FINAL_REPORT.md)): đọc `results/exercise_5_arima/summary.json`, `.csv`, `.png`, `REPORT.md`.
- **Ngoài phạm vi**: SARIMA và Dataset 2 (`LAB2-EX6`), biến đổi log/Box-Cox trên mô hình chính, auto-ARIMA, báo cáo tổng hợp (`LAB2-EX7`), sửa artifact/code của EX1–EX4.
- **Điều kiện tiên quyết (Preconditions)**: Human chốt D1–D6 và duyệt plan; môi trường `.venv` cài đủ [`requirements.txt`](../../../../src/lab/lab_2/requirements.txt) + `ipykernel`; cache `a10.csv` nạp thành công 204 quan sát.

---

## 2. REQUIREMENT MAPPING (Rule 014)

| Req ID | Yêu cầu từ đề & `PHASE_01` | Bước | Module / File | Kiểm thử | Đầu ra chứng minh |
|---|---|---|---|---|---|
| `PHASE_01` §2.1 (anti-leakage) | Chạy lại bước kiểm tra dừng & chọn ứng viên trên tập `train` trước khi đánh giá trên `test` | B1, B4 | `stationarity.assessment`, `diagnostics`, `visualization.plot_acf_pacf`, notebook ô chọn ứng viên trên train | `test_05_arima_smoke.py`, `test_lab2_ex5_deliverables.py` | `00_train_acf_pacf.png`, `train_acf_pacf_table.csv`, khóa `train_selection` trong `summary.json` |
| `REQ-01-09` | Chia train 80% / test 20%, giữ thứ tự thời gian, không shuffle (`204 -> 163 train, 41 test`) | B1, B4 | `arima_model.split_train_test` | `test_arima_model.py` | `summary.json` (`train_size=163`, `test_size=41`, mốc ngày) |
| `REQ-01-10` | Đề xuất và fit các mô hình ARIMA trên `train` (chuỗi gốc, không sai phân thủ công); ghi AIC, BIC, `converged`, `trend` | B1, B4 | `arima_model.fit_arima` | `test_arima_model.py`, `test_lab2_ex5_deliverables.py` | `model_comparison_aic_bic.csv`, `summary.json` |
| `REQ-01-11` | Chẩn đoán phần dư: vẽ residuals theo thời gian + ACF residuals (bỏ `skip_first = d` điểm đầu); kiểm tra mean ≈ 0 và tự tương quan (Ljung-Box tại lags `[10, 20]`) | B2, B3, B4 | `diagnostics.residual_diagnostics`, `visualization.plot_residual_diagnostics` | `test_diagnostics.py`, `test_arima_model.py`, `test_lab2_ex5_deliverables.py` | `01_residual_diagnostics.png`, `residual_diagnostics.csv`, `summary.json` |
| `REQ-01-12` | Dự báo một lần trên toàn bộ tập `test` (`steps = 41`, giữ đúng index `test`); vẽ Train, Test (thực tế), Forecast | B1, B3, B4 | `arima_model.forecast_arima`, `visualization.plot_forecast` | `test_arima_model.py`, `test_lab2_ex5_deliverables.py` | `02_train_test_forecast.png`, `forecast_vs_actual.csv` |
| `REQ-01-13` | Đánh giá ARIMA bằng MAE, RMSE, MAPE (qua `metrics.compute_metrics`) | B4 | `metrics.compute_metrics`, notebook | `test_lab2_ex5_deliverables.py` | `evaluation_metrics.csv`, `summary.json` |
| `REQ-01-14` (9 câu hỏi Bài 5) | Trả lời đủ 9 câu hỏi bằng số liệu thực đo kèm 5W1H | B5 | `05_arima_forecast_evaluation.ipynb`, `REPORT.md` | `test_lab2_ex5_deliverables.py` | `REPORT.md`, notebook markdown |

### Hợp đồng chi tiết từng hàm (khớp `PHASE_01` §2.2–§2.4 & sẵn sàng cho `PHASE_02`)

1. `arima_model.split_train_test(series: pd.Series, test_ratio: float) -> tuple[pd.Series, pd.Series]`
   - Validate `series` là `pd.Series` không rỗng, không `NaN`, index tăng đơn điệu; `0 < test_ratio < 1`.
   - `n_train = math.floor(len(series) * (1 - test_ratio))`; validate `n_train >= 1` và `n_train < len(series)`.
   - Trả `(series.iloc[:n_train].copy(), series.iloc[n_train:].copy())`, không shuffle.
2. `arima_model.fit_arima(train: pd.Series, order: tuple[int, int, int]) -> dict[str, Any]`
   - Validate `train` là `pd.Series` không `NaN`, `order` gồm 3 số nguyên không âm `(p, d, q)`.
   - Fit `statsmodels.tsa.arima.model.ARIMA(train, order=order).fit()` trực tiếp trên chuỗi gốc `train`; bắt cảnh báo bằng `warnings.catch_warnings(record=True)` để ghi lại danh sách cảnh báo vào dict kết quả mà không âm thầm giấu cảnh báo.
   - Trả `dict` gồm: `order` (`tuple[int, int, int]`), `aic` (`float`), `bic` (`float`), `converged` (`bool`, lấy từ `bool(res.mle_retvals.get("converged", False))`), `trend` (`"c"` nếu `d == 0` ngược lại `"n"`), `warnings` (`list[str]`), `resid` (`pd.Series`), `result` (`ARIMAResults`).
3. `arima_model.forecast_arima(fit: dict[str, Any], steps: int, index: pd.Index) -> pd.Series`
   - Validate `steps >= 1` và `len(index) == steps`.
   - Gọi `fit["result"].forecast(steps=steps)`, gán `index = index`, đặt tên `"forecast"`, ép kiểu `float64`, kiểm không có `NaN`.
4. `diagnostics.residual_diagnostics(resid: pd.Series, skip_first: int = 0, ljung_box_lags: Sequence[int] = (10, 20), alpha: float = 0.05, model_df: int = 0) -> dict[str, Any]`
   - Validate `skip_first >= 0`, `skip_first < len(resid)`, `0 < alpha < 1`, `model_df >= 0`, mọi lag hợp lệ (`max(lags) < len(trimmed)` và nếu `model_df > 0` thì mỗi lag `> model_df`).
   - Bỏ `skip_first` phần dư đầu tiên (`trimmed = resid.iloc[skip_first:].astype(float)`).
   - Tính `mean`, `std`, bảng `acorr_ljungbox(trimmed, lags=list(ljung_box_lags), model_df=model_df)`, trả `dict`:
     `skip_first`, `n_obs`, `mean`, `std`, `alpha`, `model_df`, `ljung_box` (`{int(lag): {"lb_stat": float, "lb_pvalue": float}}`), `is_white_noise` (`all(v["lb_pvalue"] >= alpha for v in ljung_box.values())`).
5. `visualization.plot_residual_diagnostics(resid: pd.Series, nlags: int, alpha: float = 0.05, skip_first: int = 0, figsize: tuple[float, float] = (11.0, 4.5), title_suffix: str = "") -> Figure`
   - Bỏ `skip_first` điểm đầu; 2 panel cạnh nhau (trái: residuals theo thời gian + đường 0 + đường mean; phải: ACF phần dư từ lag 1 đến `nlags` kèm dải tin cậy ±z/√n, không vẽ lag 0). Dùng theme chung `CHART_STYLE`, `NAVY`, `BLUE`, `SKY`, `finish_axes`.
6. `visualization.plot_forecast(train: pd.Series, test: pd.Series, forecast: pd.Series, title: str = "ARIMA Forecast vs Actual", figsize: tuple[float, float] = (11.0, 4.5)) -> Figure`
   - Vẽ 3 đường phân biệt rõ: Train, Test (thực tế), Forecast; vạch dọc đánh dấu ranh giới train/test; dùng theme chung Lab 2.

---

## 3. FILES DỰ KIẾN TẠO / SỬA & RÀNG BUỘC KIẾN TRÚC

### 3.1 Tạo mới trong `src/lab/lab_2/`

- `src/arima_model/__init__.py`, `split.py`, `modeling.py`, `validation.py`, `README.md`
- `src/diagnostics/residuals.py`
- `src/visualization/arima.py`
- `src/__tests__/test_arima_model.py`
- `notebook/05_arima_forecast_evaluation.ipynb`
- `notebook/__tests__/test_05_arima_smoke.py`
- `__tests__/test_lab2_ex5_deliverables.py`
- `results/exercise_5_arima/`: `README.md`, `00_train_acf_pacf.png`, `01_residual_diagnostics.png`, `02_train_test_forecast.png`, `train_acf_pacf_table.csv`, `model_comparison_aic_bic.csv`, `residual_diagnostics.csv`, `forecast_vs_actual.csv`, `evaluation_metrics.csv`, `summary.json`, `REPORT.md`

### 3.2 Sửa tối thiểu file dùng chung (giảm nguy cơ conflict khi merge)

- [`src/lab/lab_2/src/diagnostics/__init__.py`](../../../../src/lab/lab_2/src/diagnostics/__init__.py): export thêm `residual_diagnostics`.
- [`src/lab/lab_2/src/diagnostics/README.md`](../../../../src/lab/lab_2/src/diagnostics/README.md): cập nhật dòng mô tả `residual_diagnostics`.
- [`src/lab/lab_2/src/visualization/__init__.py`](../../../../src/lab/lab_2/src/visualization/__init__.py): export thêm `plot_forecast`, `plot_residual_diagnostics`.

### 3.3 Files tuyệt đối KHÔNG thay đổi

- Toàn bộ `.agents/`, `docs/rule_for_human&AI/`, `.gitignore`, `src/lab/lab_1/`.
- Toàn bộ module, notebook, kết quả và test của EX1–EX4 (`config_loader`, `data_loader`, `metrics`, `stationarity`, `diagnostics/acf_pacf.py`, `visualization/plots.py`, `visualization/acf_pacf.py`, `01`..`04` notebooks, `results/exercise_1..4`).
- [`test_metrics_contract.py`](../../../../src/lab/lab_2/src/metrics/__tests__/test_metrics_contract.py) (trừ khi Human chỉ đạo rõ trong D5).
- [`config.yaml`](../../../../src/lab/lab_2/config/config.yaml) (trừ khi Human chọn thêm khóa mới trong D6).

### 3.4 Ràng buộc kiến trúc & quy tắc bắt buộc

- **Rule 034–036, 112 (`I-08`)**: 0 comment `#`, 0 docstring, 0 emoji/icon trong toàn bộ file `.py` (bị kiểm bởi [`test_lab2_code_style.py`](../../../../src/lab/lab_2/__tests__/test_lab2_code_style.py)).
- **ADR-001 (`I-02`, `I-03`)**: mọi tham số (`test_ratio`, `d`, `nlags`, `alpha`, `arima.candidates`, `ljung_box_lags`, `dpi`, `figsize_series`) đọc từ [`config.yaml`](../../../../src/lab/lab_2/config/config.yaml).
- **ADR-002 (`I-04`, `I-05`)**: logic tái sử dụng nằm trong `src/`; notebook chỉ là lớp trình bày mỏng.
- **Rule 075–076 (Test Firewall)**: chỉ dùng `train` (163 điểm) cho bước chọn ứng viên và fit/chọn mô hình; tập `test` (41 điểm) chỉ mở một lần ở bước dự báo & đánh giá cuối.
- **`RESULTS_REPORTING.md` (`I-11`)**: mọi bảng số liệu kèm khối 5W1H; mọi số liệu trong `REPORT.md` và notebook khớp 100% `summary.json`/CSV.

---

## 4. THỨ TỰ THỰC THI TUẦN TỰ (Rule 020–022)

Thực hiện nghiêm ngặt từng bước, hoàn thành và kiểm chứng bước trước mới sang bước sau:

1. **B0 (Môi trường & nhánh)**: Tạo nhánh `lab2.v7` từ `lab2.v6` (hoặc thực hiện sau khi hoàn tất theo lựa chọn D6); thiết lập `.venv` cục bộ với [`requirements.txt`](../../../../src/lab/lab_2/requirements.txt) + `ipykernel`.
2. **B1 (`arima_model`)**: Tạo `src/arima_model/` (`validation.py`, `split.py`, `modeling.py`, `__init__.py`, `README.md`) + `src/__tests__/test_arima_model.py` → chạy `pytest` cho `test_arima_model.py` và `test_lab2_code_style.py`.
3. **B2 (`diagnostics.residual_diagnostics`)**: Tạo `src/diagnostics/residuals.py`, export ở `diagnostics/__init__.py`, bổ sung unit test vào `src/__tests__/test_diagnostics.py` → chạy `pytest`.
4. **B3 (`visualization.arima`)**: Tạo `src/visualization/arima.py` (`plot_residual_diagnostics`, `plot_forecast`), export ở `visualization/__init__.py`, bổ sung test hình vẽ → chạy `pytest`.
5. **B4 (Notebook `05_arima_forecast_evaluation.ipynb`)**: Tạo notebook mỏng đủ 5-field header + `## References & Consumed Artifacts`, chạy `nbconvert --to notebook --execute --inplace` để sinh toàn bộ PNG/CSV/`summary.json` vào `results/exercise_5_arima/`.
6. **B5 (`REPORT.md` & `README.md`)**: Viết `results/exercise_5_arima/REPORT.md` (header 7-field, 5W1H, đối chiếu 100% số liệu thực đo, trả lời đủ 9 câu hỏi Bài 5) và `results/exercise_5_arima/README.md`.
7. **B6 (Smoke test, Deliverables test & Regression)**: Tạo `notebook/__tests__/test_05_arima_smoke.py` và `__tests__/test_lab2_ex5_deliverables.py`; chạy toàn bộ kiểm thử EX5, style audit và regression check EX1–EX4.
8. **B7 (Báo cáo & bàn giao)**: Cập nhật trạng thái plan thành `[STATUS: COMPLETED]`, báo cáo kết quả theo template Rule 26 của [`working_rule.md`](../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md) và chờ xác nhận commit/push.

---

## 5. VALIDATION, REGRESSION & ACCEPTANCE CRITERIA

- **Unit & contract**:
  - `split_train_test`: `204 -> 163 train + 41 test`, giữ nguyên thứ tự thời gian, không trùng ngày, báo lỗi khi `test_ratio` sai hoặc series có `NaN`.
  - `fit_arima`: trả đủ khóa (`order`, `aic`, `bic`, `converged`, `trend`, `resid`, `result`), khớp `statsmodels.ARIMA` trên dữ liệu tổng hợp.
  - `forecast_arima`: đúng độ dài `steps`, `index.equals(test.index)`.
  - `residual_diagnostics`: nhiễu trắng cho `is_white_noise = True`; chuỗi tự tương quan AR(1) mạnh cho `is_white_noise = False`; bỏ đúng `skip_first` điểm đầu.
  - `plot_residual_diagnostics` & `plot_forecast`: trả về `Figure`, đúng số trục, ACF phần dư không vẽ lag 0.
- **Notebook smoke**: 0 lỗi thực thi, 0 stderr, đủ 5-field header + `References`, mọi code cell có `execution_count`.
- **Deliverables**: đủ PNG, CSV, `summary.json`, `REPORT.md`; số trong `REPORT.md` khớp chính xác `summary.json` và CSV; kiểm đủ 9 câu hỏi và 5W1H; không có đường dẫn máy cá nhân trong output.
- **Code style**: `test_lab2_code_style.py` pass 100% trên toàn bộ `.py`.
- **Regression**: toàn bộ test của EX1–EX4 (trừ các finding pre-existing đã ghi nhận ở §0.1 nếu không sửa) tiếp tục pass; `git diff` chỉ chạm file trong §3.
- **Điều kiện dừng / rollback (Stop conditions)**: sai lệch hợp đồng downstream, mô hình lỗi không giải thích được, style test fail, hoặc cần mở rộng scope ngoài §3 → dừng và báo Human (Rule 062, 064).

---

## 6. RỦI RO & QUYẾT ĐỊNH ĐÃ CHỐT VỚI HUMAN

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

| # | Điểm cần chốt | Quyết định đã chốt (Hoàng Văn Hưng, 2026-12-28) |
|---|---|---|
| **D1** | Tên `Author` cho Bài 5 | **Hoàng Văn Hưng** (ghi thống nhất ở notebook header, `summary.json`, `REPORT.md` và plan này). |
| **D2** | Tập mô hình ứng viên ARIMA (`d = 1`) | **2B — bám sát đề trong ảnh**: chạy lại kiểm tra dừng & ACF/PACF trên tập `train` (163 điểm) để kiểm chứng `d = 1` không rò rỉ `test`; fit đúng **2 mô hình** trong `config["arima"]["candidates"]` là `ARIMA(1,1,1)` và `ARIMA(2,1,1)` (đều nằm trong tập bàn giao của Bài 4), chọn mô hình tốt nhất dựa trên `train` (AIC/BIC + hội tụ) để chẩn đoán phần dư và dự báo chính trên `test`. |
| **D3** | `model_df` trong `residual_diagnostics` | Giữ chữ ký tương thích ngược `residual_diagnostics(resid, skip_first=0, ljung_box_lags=(10, 20), alpha=0.05, model_df=0)` và truyền `model_df = p + q` trong notebook Bài 5, ghi rõ `model_df` vào `summary.json` và `REPORT.md`. |
| **D4** | Phần dư còn mùa vụ 12 tháng | Báo cáo trung thực số đo thực tế, giữ đúng phạm vi ARIMA không mùa vụ (không tự thêm SARIMA/log), giải thích rõ nguyên nhân mùa vụ và hướng điều chỉnh sang `SARIMA(p,d,q)(P,D,Q)12` ở câu hỏi (5) để bàn giao cho Bài 6. |
| **D5** | Môi trường local & file của author khác | Tạo `.venv` cục bộ (gitignored) cài `requirements.txt` + `ipykernel`; **không chạm** `test_metrics_contract.py` hay bất kỳ file nào của các author khác. |
| **D6** | Nhánh `lab2.v7`, commit & push | Giữ nguyên `config.yaml` và `LAB2-PLAN.MD` (chỉ thêm export tối thiểu ở `diagnostics/__init__.py`, `diagnostics/README.md`, `visualization/__init__.py`); kiểm thử pass hoàn toàn ở local rồi tạo commit kèm trailer `Companion-Doc:` và đẩy lên nhánh `lab2.v7`. |

---

## 7. USER APPROVAL GATE

- **Trạng thái**: `COMPLETED` — Hoàng Văn Hưng đã xác nhận D1–D6 và cho phép triển khai ngày 2026-12-28; toàn bộ B0–B7 đã hoàn tất và kiểm chứng đầy đủ trên nhánh `lab2.v7`.
- **Quy trình thực thi**: Tuần tự B0 → B7, verify sau từng bước, không thêm comment/docstring/icon vào mã nguồn Python.
