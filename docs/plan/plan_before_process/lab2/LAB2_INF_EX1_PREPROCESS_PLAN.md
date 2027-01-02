# LAB2-INF & LAB2-EX1 — PRE-PROCESS PLAN (Plan Before Process)

- **Motivation/Background**: Rule 010–016 của [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md) cấm triển khai Phase khi chưa có pre-process plan được Human verify/approve. Lab 2 mới chỉ có plan overview và plan detail dạng nháp, chưa có code/hạ tầng.
- **Purpose**: Map toàn bộ yêu cầu của [`PHASE_00_INFRASTRUCTURE.md`](../../plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md) và phần Bài 1 của [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) sang bước, module, test và artifact; nêu rõ drift/phát hiện audit và các điểm cần Human chốt trước khi code.
- **Overview Pipeline**: AUDIT (đọc rules → architecture → plan overview/detail → PDF lý thuyết → dữ liệu → Lab 1 reference) → ANALYSIS → DOCUMENT (plan này) → dừng chờ Human verify/approve.
- **Detailed Plan**: §0 Audit & Context Manifest; §1 Scope & Ownership; §2 Requirement Mapping (Rule 014); §3 Files dự kiến; §4 Execution Order; §5 Validation & Regression; §6 Rủi ro / Điểm chưa rõ; §7 User Approval Gate.
- **References**: [`working_rule.md`](../../../../docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md), [`architecture_rule.md`](../../../../docs/rule_for_human&AI/architecture_rule/architecture_rule.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md), [`CODEBASE_AUDIT.md`](../../../../.agents/rules/CODEBASE_AUDIT.md), [`MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`NOTEBOOK_HEADER_CONVENTION.md`](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_00_INFRASTRUCTURE.md`](../../plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md), [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md).
- **Created**: 2026-12-27T15:45:00+07:00
- **Last Updated**: 2026-12-27T16:18:00+07:00

[STATUS: DRAFT]

---

## 0. AUDIT & CONTEXT MANIFEST

### 0.1 Codebase Drift Audit Summary (Strictly Read-Only)

- **Branch / Revision**: `lab2.v2` (HEAD: `04d3a02`)
- **Working Tree**: `1` unstaged file — `M .gitignore` (có sẵn trước phiên; **không chạm**). `src/lab/lab_2/data/` bị gitignore (`!!`), nên `Data.CSV` không được Git track.
- **Findings**:
  - FOLDER_STRUCTURE: `src/lab/lab_2/` mới có khung rỗng (`README.md`, `config/`, `data/`, `notebook/`, `src/`, `__tests__/`); chưa có `config.yaml`, `.env`, module, notebook, `results/`, `requirements.txt`. Phù hợp với trạng thái `0/8` của [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
  - Package imports: chưa có file `.py` nào trong `lab_2` → không có stale import. Lab 1 reference dùng `sys.path` để nạp `src/` trong notebook (không namespace `src.lab.lab_2`).
  - Claimed artifacts: plan overview ghi `0/8`; trên disk cũng chưa có artifact nào → **không có drift giữa claim và thực tế**.
  - Naming & Convention: khung thư mục hiện tại khớp [`NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md) và §4 của [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
  - **Critical discrepancy #1 — Dữ liệu vs Phase detail**: [`PHASE_00_INFRASTRUCTURE.md`](../../plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md) §2.1/§1.2 yêu cầu `data_loader` tải dataset 1 từ URL của đề về `data/raw/a10.csv` (204 quan sát, 1991-07-01 → 2008-06-01, cột `date,value`, `%Y-%m-%d`) và `load_series("dataset1")` đọc từ cache đó. Trên thực tế User cung cấp [`src/lab/lab_2/data/Data.CSV`](../../../../src/lab/lab_2/data/Data.CSV) — **chính xác là a10.csv** (204 dòng, 1991-07-01 → 2008-06-01, header `"date","value"`), nhưng nằm ở `data/Data.CSV` (không phải `data/raw/a10.csv`) và bị `.gitignore` bỏ qua. Nếu `data_loader` chỉ đọc `data/raw/a10.csv` và tải mạng, sẽ **bỏ qua file User đưa** và có thể fail khi không có mạng.
  - **Critical discrepancy #2 — `.env` vs `.gitignore`**: User yêu cầu tạo `.env` trong `src/lab/lab_2/`, nhưng `.gitignore` (đã modified sẵn) có `.env` ở dòng 22 và dòng 108 → `.env` bị gitignore, không thể commit. Không được tự ý đổi `.gitignore` (nằm ngoài scope, Rule 069).
  - **Critical discrepancy #3 — `.gitignore` `data/`**: mọi file dưới `src/lab/lab_2/data/` (kể cả `Data.CSV`, `raw/`, `processed/`) đều bị ignore bởi rule `data/` ở dòng 46. Theo ADR-005 cache-first, dữ liệu thô được phép gitignored; tuy nhiên cần xác nhận có cần giữ `Data.CSV` trong repo hay không.
- **Verdict**: `DRIFT DETECTED - BLOCKED` (3 điểm trên cần Human acknowledge / quyết định trước khi code — xem §6).

### 0.2 Context Read Manifest (Rule 044)

| # | File | Type | Lý do | Trạng thái |
|---:|---|---|---|---|
| 1 | `.agents/rules/AGENT_AI.md` | `.md` | Triết lý & 6-stage workflow | Đã đọc |
| 2 | `.agents/rules/CODEBASE_AUDIT.md` | `.md` | Pre-task drift audit | Đã đọc |
| 3 | `.agents/rules/MD_CONVENTION.md` | `.md` | Header 7-field, timestamp, link | Đã đọc |
| 4 | `.agents/rules/NAMING_CONVENTION.md` | `.md` | Tên file/module/test | Đã đọc |
| 5 | `.agents/rules/NOTEBOOK_HEADER_CONVENTION.md` | `.md` | Cell đầu notebook | Đã đọc |
| 6 | `.agents/rules/RESULTS_REPORTING.md` | `.md` | 5W1H cho mọi số liệu | Đã đọc |
| 7 | `.agents/rules/LOGGING_CHECKPOINT_RULES.md` | `.md` | Script-only training, artifact | Đã đọc |
| 8 | `working_rule.md`, `architecture_rule.md`, `flow_to_code_architecture.md`, `rule_code.md` | `.md` | Governance & kiến trúc bắt buộc (Rule 003–005) | Đã đọc |
| 9 | `LAB2-PLAN.MD`, `PHASE_00_INFRASTRUCTURE.md`, `PHASE_01_ARIMA_DATASET1.md` | `.md` | Acceptance baseline | Đã đọc |
| 10 | `CREATE_FOLDER_STRUCTURE_TEMPLATE.md`, `PHASE_DOC_TEMPLATE.md` | `.md` | Template cấu trúc & phase | Đã đọc |
| 11 | `chapter3_part1.pdf`, `chapter3_part2.pdf` | `.pdf` | Lý thuyết ADF/ARIMA/SARIMA & metric | Đã đọc |
| 12 | `src/lab/lab_2/data/Data.CSV`, `.gitignore` | `.csv`, `.gitignore` | Dữ liệu thực tế & ignore rules | Đã đọc/đo |
| 13 | `src/lab/lab_1/config/config.yaml`, `src/config_loader/*`, `src/artifact_io/*`, `notebook/01_acf_pacf.ipynb`, `results/exercise_1_acf_pacf/REPORT.md`, `.env.example` | reference | Pattern kế thừa của Lab 1 | Đã đọc |

---

## 1. SCOPE & OWNERSHIP

- **Phase IDs**: `LAB2-INF` (`PHASE-00`) + `LAB2-EX1` (phần Bài 1 của `PHASE-01`).
- **Người thực hiện**: Trương Hoài Tú (theo yêu cầu Human; điền vào cột Thành viên của [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3 và §3.1).
- **Không thuộc scope**: EX2–EX7 (`stationarity`, `diagnostics`, `arima_model`, `sarima_model`, `plot_acf_pacf`, `plot_forecast`, báo cáo tổng hợp); không sửa `.gitignore`, không sửa file Lab 1, không commit/push.
- **Upstream health**: `PHASE-00` là gốc của Lab 2 → không có upstream trong Lab 2; Lab 1 không bị đụng chạm. `UPSTREAM_REQUIRED_PHASES_HEALTHY = TRUE` (không có dependency upstream).

---

## 2. REQUIREMENT MAPPING (Rule 014)

| Req ID | Yêu cầu Phase detail | Bước | Module / File | Test / Check | Output chứng minh |
|---|---|---|---|---|---|
| `REQ-00-01` | `config/config.yaml` đủ khóa §2.1, không hardcode | B1 | `config/config.yaml`, `config_loader` | `config/__tests__/test_config.py`, `src/__tests__/test_config_loader.py` | config load + schema check |
| `REQ-00-02` | Tải dataset1/dataset2 theo link đề, cache-first | B2 | `data_loader` | `src/__tests__/test_data_loader.py` (cache, offline) | `data/raw/a10.csv`, `airline-passengers.csv` |
| `REQ-00-03` | `DatetimeIndex` tần suất `MS`, tăng, không trùng/thiếu | B2 | `data_loader` | `test_data_loader.py` | `load_series` trả 204/144 obs |
| `REQ-00-04` | MAE, RMSE, MAPE (`%`), lỗi khi `y_true=0` | B3 | `metrics` | `src/__tests__/test_metrics.py` | dict khớp số tính tay |
| `REQ-00-05` | Lưu/tải PNG/CSV/`summary.json` qua `utils` vào `results/exercise_N_<tên>/` | B4 | `utils/artifact_io.py` | `utils/__tests__/test_artifact_io.py` | artifact exercise_1_eda |
| `REQ-00-06` | Unit test cho từng module, không cần mạng | B5 | `__tests__/` | `pytest src/lab/lab_2/__tests__ -q` | test pass |
| `REQ-01-01` | Load dataset 1 bằng `data_loader` | B6 | `01_eda_dataset1.ipynb` | notebook smoke | `summary.json` |
| `REQ-01-02` | `DatetimeIndex` làm index | B6 | `data_loader` + notebook | `test_data_loader.py`, notebook | `01_original_series.png` |
| `REQ-01-03` | Vẽ đồ thị chuỗi thời gian | B6 | `visualization.plot_series` | `src/__tests__/test_visualization.py` | `01_original_series.png` |
| `REQ-01-04`..`14` | Bài 2–5 | — | **Không thuộc scope** | — | do người phụ trách EX2–EX5 |
| Bài 1 Q1–Q3 | Xu hướng? Mùa vụ? Khả năng dừng? | B6 | notebook + `REPORT.md` | con số từ data thật + 5W1H | `REPORT.md`, `summary.json`, `eda_summary.csv` |

---

## 3. FILES DỰ KIẾN TẠO / CẬP NHẬT

**Tạo mới trong `src/lab/lab_2/`:**
- `.env` (gitignored, không secret thật), `.env.example` (template)
- `requirements.txt`
- `config/config.yaml`
- `src/__init__.py`, `src/config_loader/__init__.py`, `src/data_loader/__init__.py`, `src/metrics/__init__.py`, `src/visualization/__init__.py`, `utils/__init__.py`, `utils/artifact_io.py`
- `notebook/01_eda_dataset1.ipynb`
- `results/exercise_1_eda/` (`01_original_series.png`, `eda_summary.csv`, `summary.json`, `REPORT.md`)
- Tests: `config/__tests__/test_config.py`, `src/__tests__/test_config_loader.py`, `test_data_loader.py`, `test_metrics.py`, `utils/__tests__/test_artifact_io.py`, `notebook/__tests__/test_01_eda_dataset1_smoke.py`, `__tests__/test_lab2_ex1_deliverables.py`

**Cập nhật MD (đúng MD_CONVENTION, refresh `Last Updated`):**
- [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD): điền `Trương Hoài Tú` cho `LAB2-INF`/`LAB2-EX1`, cập nhật tiến độ `2/8`, status `[X]` cho 2 hạng mục, phát hiện audit vào mục điểm chưa chốt nếu còn.
- [`PHASE_00_INFRASTRUCTURE.md`](../../plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md) & [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md): tick acceptance criteria của PHASE-00 và phần Bài 1, đổi status nếu được phép, ghi rõ nguồn dữ liệu thực tế.
- `src/lab/lab_2/README.md` (hiện rỗng): hướng dẫn chạy Lab 2 hạ tầng + Bài 1, cấu trúc thư mục, `.env`.
- `docs/description&report/labs/lab2/CODE_BASE_AUDIT.md` (hoặc `docs/shared/AUDIT_LAB2_INF_EX1.md` theo CODEBASE_AUDIT §5.1): audit as-built sau khi xong.

**Tuyệt đối không thay đổi:** `.gitignore`, mọi file `src/lab/lab_1/`, `docs/rule_for_human&AI/`, `.agents/`, `Data.CSV` (raw immutable), notebook/results của bài khác.

---

## 4. EXECUTION ORDER (Tuần tự, Rule 020–022)

1. **B1** — `config/config.yaml` + `config_loader` + `.env`/`.env.example` + `requirements.txt` → verify config load.
2. **B2** — `data_loader` (cache-first, validate 204/144, parse date/freq, `load_series`) → verify với `Data.CSV` đã có + test không mạng.
3. **B3** — `metrics` → verify ví dụ tính tay + edge case `y_true=0`.
4. **B4** — `utils/artifact_io.py` + `visualization.plot_series` → verify ghi PNG/CSV/JSON.
5. **B5** — Unit test cho B1–B4 → `pytest src/lab/lab_2/__tests__ -q`.
6. **B6** — `01_eda_dataset1.ipynb` (header đúng 5 field + References, phân tích EDA xu hướng/mùa vụ/dừng sơ bộ bằng số liệu thật, lưu artifact) → thực thi notebook sạch lỗi.
7. **B7** — `REPORT.md` (5W1H) + cập nhật MD/audit + smoke/deliverable test + regression check → báo cáo Human.

Mỗi bước verify trước khi sang bước sau; không parallel implementation.

---

## 5. VALIDATION & REGRESSION STRATEGY

- Syntax/import: `python -m compileall src/lab/lab_2/src`; import từ `src/lab/lab_2/src` như notebook dùng.
- Unit & contract: `python -m pytest src/lab/lab_2/__tests__ -q` (4 tiers: config, module, notebook smoke, deliverable).
- Notebook smoke: `python -m nbconvert --to notebook --execute src/lab/lab_2/notebook/01_eda_dataset1.ipynb --output ...` (không ghi đè file nộp nếu lỗi).
- Dependency integrity: `python -m pip check` (báo cáo nếu có conflict có sẵn, không tự upgrade).
- No-comment/icon audit: quét `.py` mới bằng AST/regex, đảm bảo Rule 034–036, I-08.
- Regression: `git status` chỉ thay đổi file thuộc scope; chạy `python -m pytest src/lab/lab_1/config/__tests__ -q` để xác nhận không ảnh hưởng Lab 1 (read-only check).
- Artifact audit: đủ PNG + CSV + `summary.json` + `REPORT.md`; mọi số đo có 5W1H; `summary.json` khớp notebook.

---

## 6. KNOWN RISKS & ĐIỂM CẦN HUMAN QUYẾT ĐỊNH (Theo câu bắt buộc §1.3)

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

| # | Điểm chưa rõ / Giả định | Phương án đề xuất (Recommended) | Phương án khác |
|---|---|---|---|
| D1 | [`Data.CSV`](../../../../src/lab/lab_2/data/Data.CSV) là a10.csv nhưng nằm ở `data/Data.CSV`, trong khi Phase detail chốt cache `data/raw/a10.csv` + tải từ URL. | **Cache-first có seed-local**: `data_loader` ưu tiên `data/raw/a10.csv`; nếu chưa có mà `data/Data.CSV` tồn tại thì copy (không sửa raw) sang `data/raw/a10.csv` rồi dùng; nếu không có cả hai thì tải URL. Vẫn đáp ứng `load_series("dataset1")` = 204 obs và offline-test. | Chỉ dùng đúng `data/raw/a10.csv`, bỏ qua `Data.CSV` (rủi ro: không dùng file User cung cấp, fail offline). |
| D2 | User yêu cầu `.env` trong `src/lab/lab_2/`, nhưng `.gitignore` ignore `.env`. | Tạo `src/lab/lab_2/.env` (chứa cấu hình không nhạy cảm, ví dụ `LAB2_ENV=local`, **không secret**) + `.env.example`; chấp nhận bị gitignore, không sửa `.gitignore`. | Sửa `.gitignore` để track `.env` (không được khuyến khích: lộ secret; cần Human sửa riêng). |
| D3 | `data/` bị gitignore nên `Data.CSV` và `data/raw/` không vào Git; khi clone máy khác sẽ phải tải lại từ URL. | Giữ nguyên ADR-005 cache-first + tải URL khi thiếu cache; không đổi `.gitignore`. | Bắt `!.gitignore` exception cho `Data.CSV` (cần Human sửa `.gitignore`). |
| D4 | Phase detail ghi `data/processed/` nhưng Bài 1 không yêu cầu tách processed; liệu có cần ghi `data/processed/a10_clean.csv`? | Không bắt buộc; `data_loader` trả `Series` đã chuẩn hóa, chỉ ghi `data/processed/` nếu có bước xử lý tiếp (tránh duplicate raw). | Ghi thêm processed CSV. |
| D5 | Notebook nộp bài có cần lưu output đã execute (inline) như Lab 1 không? | Có: thực thi notebook để có outputs + figures inline, phục vụ chấm điểm. | Chỉ lưu code cells. |
| D6 | Câu hỏi Bài 1 "(3) Chuỗi có khả năng dừng không?" — ADF thuộc EX2 (người khác). | Trả lời **sơ bộ bằng EDA** (plot + rolling mean/std + ACF(1) nếu cần) và ghi rõ kết luận chính thức chờ [`LAB2-EX2`](../../plan_overview/lab2/LAB2-PLAN.MD), không gọi `run_adf` (tránh đụng module của EX2). | Tính ADF ngay trong Bài 1 (vượt scope, đụng EX2). |

---

## 7. USER APPROVAL GATE

- **Trạng thái hiện tại**: `BLOCKED_WAITING_FOR_USER_APPROVAL` (Rule 010, 015, 117).
- **Chưa tạo bất kỳ file code/config/notebook/artifact nào** ngoài plan này.
- **Hành động yêu cầu**: Human verify plan này, quyết định D1–D6 (đặc biệt D1, D2, D3 liên quan drift) và xác nhận `APPROVED` để bắt đầu B1.
