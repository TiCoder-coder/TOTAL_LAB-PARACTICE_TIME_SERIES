# LAB2-EX2 — PRE-PROCESS PLAN (Plan Before Process)

- **Motivation/Background**: [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) §1.6 yêu cầu làm rõ các điểm chưa rõ trước khi triển khai; Rule 010–016 của [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md) yêu cầu map từng yêu cầu sang bước, module, test và output. Bài 2 (kiểm định ADF trên chuỗi gốc) do một thành viên phụ trách riêng, cần bản plan đối chiếu với hạ tầng `LAB2-INF`/`LAB2-EX1` đã nghiệm thu để tránh đụng module và giữ nguyên phân công.
- **Purpose**: Map `REQ-01-04` và 3 câu hỏi Bài 2 sang module `stationarity.run_adf`, notebook `02_adf_original_series`, artifact `results/exercise_2_adf_original/` và bộ kiểm thử; ghi nhận kiểm chứng as-built sau khi triển khai và các điểm cần Human chốt.
- **Overview Pipeline**: AUDIT (rules → plan overview/detail → PDF Chương 3 → hạ tầng EX1/INF → dữ liệu) → ANALYSIS → DOCUMENT (plan này) → triển khai → VERIFY (notebook, pytest, đối chiếu số liệu độc lập) → cập nhật [`CODE_BASE_AUDIT.md`](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md).
- **Detailed Plan**: §0 Audit & Context Manifest; §1 Scope & Ownership; §2 Requirement Mapping (Rule 014); §3 Files; §4 Execution Order; §5 Validation & Regression; §6 Rủi ro / Điểm chưa rõ; §7 Trạng thái & User Approval Gate.
- **References**: [`working_rule.md`](../../../../docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md), [`architecture_rule.md`](../../../../docs/rule_for_human&AI/architecture_rule/architecture_rule.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md), [`CODEBASE_AUDIT.md`](../../../../.agents/rules/CODEBASE_AUDIT.md), [`MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`NOTEBOOK_HEADER_CONVENTION.md`](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`LAB2_INF_EX1_PREPROCESS_PLAN.md`](LAB2_INF_EX1_PREPROCESS_PLAN.md), [`CODE_BASE_AUDIT.md` Lab 2](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md), `chapter3_part1.pdf` (Chương 3, tr. 3 & 15).
- **Created**: `2026-12-27T17:25:00+07:00`
- **Last Updated**: `2026-12-27T17:40:00+07:00`

[STATUS: COMPLETED (as-built plan, đối chiếu kết quả đã triển khai)]

---

## 0. AUDIT & CONTEXT MANIFEST

### 0.1 Codebase Drift Audit Summary (Strictly Read-Only)

- **Branch / Revision**: `lab2.v3` (HEAD: `ae1922a Update EX1 Lab2`).
- **Working Tree trước khi triển khai EX2**: sạch (chỉ các file gitignored: `.env`, `data/raw/`); `LAB2-INF` + `LAB2-EX1` đã nghiệm thu ([`CODE_BASE_AUDIT.md`](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md)).
- **Findings**:
  - FOLDER_STRUCTURE: `src/lab/lab_2/` đã có đủ hạ tầng (`config/config.yaml`, `config_loader`, `data_loader`, `metrics`, `visualization`, `utils`, `01_eda_dataset1.ipynb`, `results/exercise_1_eda/`); chưa có `stationarity`, notebook `02`, `results/exercise_2_adf_original/` → đúng trạng thái `2/8` của [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
  - Package imports: notebook EX1 nạp `sys.path` tới `lab_2/src` và `lab_2`, **không** dùng namespace `src.lab.lab_2`; EX2 kế thừa đúng pattern này.
  - Dữ liệu: `data/raw/a10.csv` (4 668 B, 204 quan sát) có sẵn; `data/Data.CSV` **vắng mặt** trên máy này (gitignored) → drift môi trường làm 1 test cũ so sánh byte-for-byte fail; không chạm raw data.
  - `.env` nằm đúng tại `src/lab/lab_2/.env` (46 B, `LAB2_ENV=local`, `LAB2_CONFIG=config/config.yaml`), bị gitignore; `.env.example` được commit.
  - Naming & Convention: `stationarity` là package con của `src/`, notebook `02_adf_original_series.ipynb`, thư mục `results/exercise_2_adf_original/` khớp §1.5/§2.5 của [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md).
- **Verdict**: `NO STRUCTURAL DRIFT — 1 ENV-DEPENDENT FINDING (Data.CSV vắng mặt)`.

### 0.2 Context Read Manifest (Rule 044)

| # | File | Type | Lý do | Trạng thái |
|---:|---|---|---|---|
| 1 | `.agents/rules/AGENT_AI.md`, `CODEBASE_AUDIT.md`, `MD_CONVENTION.md`, `NAMING_CONVENTION.md`, `NOTEBOOK_HEADER_CONVENTION.md`, `RESULTS_REPORTING.md` | `.md` | Quy tắc nền tảng, header, 5W1H | Đã đọc |
| 2 | `working_rule.md`, `architecture_rule.md`, `rule_code.md` | `.md` | Governance & Rule 010–016, 034–036 | Đã đọc |
| 3 | [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) | `.md` | Acceptance baseline `REQ-01-04`, hợp đồng `run_adf`, §2.5 | Đã đọc |
| 4 | [`LAB2_INF_EX1_PREPROCESS_PLAN.md`](LAB2_INF_EX1_PREPROCESS_PLAN.md), [`CODE_BASE_AUDIT.md`](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md) | `.md` | Pattern plan & audit đã nghiệm thu | Đã đọc |
| 5 | `chapter3_part1.pdf` (và bản `chapter3_part1_1.pdf`, nội dung trùng) | `.pdf` | Định nghĩa tính dừng (tr. 3), bảng công cụ statsmodels (tr. 7), quy trình Box-Jenkins (tr. 10), **Kiểm định ADF (tr. 15)** | Đã đọc |
| 6 | `config/config.yaml`, `src/config_loader/*`, `src/data_loader/*`, `utils/artifact_io.py`, `01_eda_dataset1.ipynb`, `results/exercise_1_eda/REPORT.md` | reference | Hạ tầng dùng chung & pattern notebook/báo cáo | Đã đọc |

---

## 1. SCOPE & OWNERSHIP

- **Phase ID**: `LAB2-EX2` (Bài 2 của `PHASE-01`), mã yêu cầu `REQ-01-04` + 3 câu hỏi Bài 2 (`REQ-01-14`).
- **Phạm vi**: kiểm định ADF **trên chuỗi gốc chưa sai phân** của dataset 1 (`a10.csv`, 204 quan sát); báo ADF statistic, p-value, giá trị tới hạn, kết luận dừng/không dừng; trả lời H₀, ý nghĩa p-value, chuỗi có dừng không.
- **Không thuộc scope**: sai phân bậc 1 / ADF lần 2 / xác định `d` (`LAB2-EX3`); `difference_series`, `select_differencing_order`; ACF/PACF (`EX4`); ARIMA (`EX5`); SARIMA (`EX6`); báo cáo tổng hợp (`EX7`); không sửa `.gitignore`, không sửa file Lab 1, không đụng `config.yaml` hay module INF.
- **Upstream health**: `LAB2-INF` + `LAB2-EX1` đã `[PASS]` → `UPSTREAM_REQUIRED_PHASES_HEALTHY = TRUE`.

---

## 2. REQUIREMENT MAPPING (Rule 014)

| Req ID | Yêu cầu Phase detail / đề | Bước | Module / File | Test / Check | Output chứng minh |
|---|---|---|---|---|---|
| `REQ-01-04` | Chạy ADF trên chuỗi gốc; báo ADF statistic, p-value, kết luận dừng/không dừng | B2 | `src/stationarity/adf.py` (`run_adf`), `notebook/02_adf_original_series.ipynb` ô 2/4 | `src/__tests__/test_stationarity.py` (random walk → `False`, white noise → `True`, tham số & edge case); `notebook/__tests__/test_02_adf_original_series_smoke.py` | `adf_result.csv`, `summary.json` |
| Hợp đồng §2.1 | `run_adf` trả `statistic`, `p_value`, `used_lag`, `n_obs`, `critical_values`, `is_stationary`, `regression`, `autolag`, `null_hypothesis`; tham số từ `config["adf"]` | B1–B2 | `adf.py`, `validation.py`, `__init__.py`, `config/config.yaml` | `test_stationarity.py`, `test_lab2_ex2_deliverables.py` | `summary.json` đủ khóa |
| `REQ-01-14` (Bài 2 Q1) | H₀ của ADF là gì? | B3 | notebook ô 7 + `REPORT.md` §3 | 5W1H & thuật ngữ `unit root` | `REPORT.md` |
| `REQ-01-14` (Bài 2 Q2) | p-value cho biết điều gì? | B3 | notebook ô 7 + `REPORT.md` §3 | giải thích xác suất dưới H₀, ngưỡng `alpha = 0.05` | `REPORT.md` |
| `REQ-01-14` (Bài 2 Q3) | Chuỗi có dừng không? | B3 | notebook ô 7 + `REPORT.md` §2–3 | `p_value > alpha`, `statistic > critical_values["5%"]`, `is_stationary = False`, đối chiếu EDA Bài 1 | `summary.json`, `REPORT.md` |
| §2.5 / `RESULTS_REPORTING` | Bảng `.csv`, `summary.json`, `REPORT.md` có 5W1H | B4 | `utils/artifact_io.py`, `results/exercise_2_adf_original/REPORT.md` | `__tests__/test_lab2_ex2_deliverables.py`, `test_lab2_code_style.py` | đủ artifact, không comment/docstring |

---

## 3. FILES (đã tạo / cập nhật)

**Tạo mới trong `src/lab/lab_2/`:**
- `src/stationarity/__init__.py`, `adf.py`, `validation.py`
- `src/__tests__/test_stationarity.py`
- `notebook/02_adf_original_series.ipynb` (8 cell: 5 markdown + 3 code, đã execute)
- `notebook/__tests__/test_02_adf_original_series_smoke.py`
- `__tests__/test_lab2_ex2_deliverables.py`
- `results/exercise_2_adf_original/` (`adf_result.csv`, `summary.json`, `REPORT.md`)

**Cập nhật docs:**
- [`CODE_BASE_AUDIT.md`](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md): bổ sung §1.3 EX2, §2 package `stationarity`, §3 drift `Data.CSV`, §4.2/§4.3 artifact & notebook, §5.2 số liệu, §6 số test, §7 lưu ý `statsmodels 0.15.0`.
- Plan này (`docs/plan/plan_before_process/lab2/LAB2_EX2_PREPROCESS_PLAN.md`).

**Tuyệt đối không thay đổi:** `.gitignore`, `config/config.yaml`, `data/raw/*`, module INF/EX1, notebook/results của bài khác.

---

## 4. EXECUTION ORDER (Tuần tự, Rule 020–022)

1. **B1** — `stationarity` (`validation.py` → `adf.py` → `__init__.py`): chuẩn hóa đầu vào, gọi `adfuller(..., result_object=False)`, trả dict đúng hợp đồng §2.1.
2. **B2** — `notebook/02_adf_original_series.ipynb`: 5-field header + References; nạp config & `dataset1` qua INF; chạy `run_adf` với `config["adf"]`; hiển thị bảng kết quả.
3. **B3** — Viết `REPORT.md` (lý thuyết Chương 3 tr. 15 + 5W1H + 3 câu hỏi) và cell markdown trả lời trong notebook.
4. **B4** — Xuất `adf_result.csv` + `summary.json` qua `utils.artifact_io`.
5. **B5** — Thêm 3 file test (`test_stationarity.py`, `test_02_adf_original_series_smoke.py`, `test_lab2_ex2_deliverables.py`); chạy `nbconvert --execute --inplace` và `pytest`.
6. **B6** — Kiểm chứng độc lập số liệu, cập nhật [`CODE_BASE_AUDIT.md`](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md), báo cáo Human.

---

## 5. VALIDATION & REGRESSION STRATEGY

- **Thực thi notebook**: `python -m nbconvert --to notebook --execute --inplace src/lab/lab_2/notebook/02_adf_original_series.ipynb` → 3 code cell, `execution_count` 1–3, 0 lỗi.
- **Kiểm chứng độc lập**: chạy lại `run_adf(load_series(config, "dataset1"), ...)` đối chiếu `summary.json` → khớp 100%: `statistic = 3.1451856893067345`, `p_value = 1.0`, `used_lag = 15`, `n_obs = 188`, `critical_values = {-3.465620, -2.877040, -2.575032}`, `is_stationary = False`.
- **Test**: `python -m pytest src/lab/lab_2 -q` → **44 passed, 1 failed** (failure duy nhất: `test_dataset1_cache_created_from_data_csv` do thiếu `data/Data.CSV` gitignored; không liên quan EX2). Bộ test EX2 + style + notebook smoke riêng: **27 passed**.
- **Style & quy tắc**: `test_lab2_code_style.py` quét 17 file `.py` (AST + comment) → pass; không hardcode tham số ADF; 5W1H đầy đủ.
- **Regression**: EX1/INF unchanged (`git status` chỉ hiện file EX2 + 2 docs); Lab 1 không bị đụng.

---

## 6. KNOWN RISKS & ĐIỂM CẦN HUMAN QUYẾT ĐỊNH (Theo §1.6 của Phase detail)

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

| # | Điểm chưa rõ / Giả định | Phương án đã áp dụng (Recommended) | Phương án khác / Ghi chú |
|---|---|---|---|
| D1 | Đề không nêu rõ `regression`, `autolag`, `maxlag`, `alpha` của ADF. | Dùng `config["adf"]`: `alpha = 0.05`, `regression = "c"` (hệ số chặn, không trend), `autolag = "AIC"`, `maxlag = null`; ghi rõ vào `summary.json` + `REPORT.md` theo edge case §4 của Phase detail. | Đổi `regression = "ct"` nếu muốn kiểm định có trend xác định; phải ghi lại tham số và kiểm lại kết luận. Chưa có yêu cầu đổi từ Human. |
| D2 | `chapter3_part1.pdf` nêu `p-value ≤ 0.05` → dừng, còn `PHASE_01` §2.1 dùng `p_value < alpha`. | Áp dụng `p_value < alpha` theo hợp đồng module; ở dataset này `p_value = 1.0` nên **không có sự khác biệt** giữa `<` và `≤`. | Không cần đổi; đã ghi ngưỡng rõ trong notebook & báo cáo. |
| D3 | `PHASE_01` §2.5 ghi biểu đồ Bài 2 là "(không bắt buộc)"; PDF tr. 15 khuyến nghị đối chiếu thêm line plot/ACF-PACF. | Không sinh PNG riêng cho EX2; đối chiếu kết luận với biểu đồ đã có của Bài 1 ([`01_original_series.png`](../../../../src/lab/lab_2/results/exercise_1_eda/01_original_series.png)) và `ACF(1) = 0.9289` trong `REPORT.md`. | Có thể thêm PNG đối chiếu nếu Human yêu cầu (vượt tối thiểu §2.5). |
| D4 | `data/Data.CSV` vắng mặt trên máy này làm 1 test cũ của `data_loader` fail. | Giữ nguyên cache `data/raw/a10.csv` tải từ URL đề; ghi rõ drift vào §3 & §6 của [`CODE_BASE_AUDIT.md`](../../../description&report/labs/lab2/CODE_BASE_AUDIT.md); **không** sửa test hay raw data. | Cung cấp lại `Data.CSV` (gitignored) nếu cần `45/45 passed`; Human quyết định. |
| D5 | Ghi `author` trong `summary.json` thế nào khi EX2 chưa phân người cụ thể trong [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3.1? | Tạm ghi `"Lab 2 - LAB2-EX2"`; khi Human chốt tên thành viên thì điền lại vào `summary.json`, notebook header và `REPORT.md`. | Điền tên ngay nếu Human cung cấp. |

---

## 7. TRẠNG THÁI & USER APPROVAL GATE

- **Trạng thái**: `[COMPLETED]` — triển khai, kiểm thử và audit đã hoàn tất; các quyết định D1–D5 áp dụng theo phương án đề xuất (không có thay đổi làm sai lệch yêu cầu đề).
- **Chờ Human**: xác nhận D1 (tham số ADF), D4 (có cần bổ sung `Data.CSV` để bộ test đạt 45/45 hay không), D5 (tên người phụ trách để điền vào [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3/§3.1 và artifact EX2).
