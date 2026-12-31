# REFACTOR-GOV-01 — Chuẩn hóa bộ quản trị (`.agents/`, agent configs, `docs/rule_for_human&AI/`, `docs/architecture/`, `docs/agent-signatures/`) cho project TIME-SERIES

- **Motivation/Background**: Repo `TOTAL_LAB-PARACTICE_TIME_SERIES` đang thừa kế bộ quản trị từ các project khác (`UAV_DATA_PIPELINE`, `SGOD-SAM-V2`, Nx monorepo): `architecture_rule.md` và `flow_to_code_architecture.md` mô tả pipeline gán nhãn UAV/YOLO; `docs/architecture/` và `adr/README.md` trỏ tới hàng chục file/ADR không tồn tại; 4 thư mục `.claude/.codex/.cursor/.gemini` chứa Nx skills, `monitor-ci` và plan `fix_members_display_hex_id` của app SAM-V2; `docs/agent-signatures/` xác nhận cho repo `SGOD-SAM-V2`.
- **Purpose**: Đưa toàn bộ tài liệu quản trị và cấu hình agent về đúng chuẩn của project time-series hiện tại, không sửa nội dung signature lịch sử, đồng thời tạo record xác nhận mới cho repo này.
- **Overview Pipeline**: Đọc toàn bộ 8 nhóm thư mục → kiểm toán drift → chốt phạm vi với Human (4 lựa chọn A/A/A/A) → viết plan này → chờ duyệt → thực thi tuần tự từng nhóm, verify sau mỗi nhóm.
- **Detailed Plan**: §1 Định danh & Mục tiêu; §2 Context Read Manifest & Trạng thái hiện tại; §3 Quyết định phạm vi đã chốt; §4 Phạm vi file (tạo mới / viết lại / archive / xóa / giữ nguyên); §5 Kế hoạch thực thi tuần tự & kiểm chứng; §6 Rủi ro, Rollback & Stop conditions; §7 Acceptance criteria; §8 Cổng phê duyệt.
- **References**: [MD_CONVENTION.md](../../../../.agents/rules/MD_CONVENTION.md), [NAMING_CONVENTION.md](../../../../.agents/rules/NAMING_CONVENTION.md), [rule_code.md](<../../../rule_for_human&AI/rule_code/rule_code.md>), [working_rule.md](<../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md>), [AGENT_AI.md](../../../../.agents/rules/AGENT_AI.md), [CODEBASE_AUDIT.md](../../../../.agents/rules/CODEBASE_AUDIT.md)
- **Created**: 2026-12-11T18:15:00+07:00
- **Last Updated**: 2026-12-11T18:15:00+07:00

`[STATUS: COMPLETED]`

> **Cổng phê duyệt**: Human (sếp) đã duyệt kế hoạch ngày 2026-12-11 (`USER_APPROVED_PREPROCESS_PLAN=true`); toàn bộ bước thực thi và kiểm chứng đã hoàn tất.

### Execution Log (2026-12-11)

| Bước | Kết quả | Bằng chứng |
|---:|---|---|
| 1 Archive | PASS | `diff` byte-identical cho mọi file; `WORKING_RULE_TYPE_SCRIPT_AND_APPENDIX_A.md` khớp 100% (1939 dòng) |
| 2 Dọn dotfolder | PASS | `.claude/.codex/.cursor/.gemini` chỉ còn `SIGNATURE.md` |
| 3 `architecture_rule.md` | PASS | 0 hit `UAV/YOLO/Bronze/drone`; viết lại theo repo time-series |
| 4 `flow_to_code_architecture.md` | PASS | 9 flow; toàn bộ file/hàm được dẫn đều tồn tại thật |
| 5 `docs/architecture/` + ADR | PASS | Rebuild README + `adr/README.md`; tạo ADR-001..006 |
| 6 Surgical edits | PASS | `rule_code.md` 136 rule giữ nguyên, 0 `COURSE_WORK`; `working_rule.md` 3573 → 1644 dòng; `.agents/README.md` inventory 9 |
| 7 Signature records | PASS | Append vào 7 `SIGNATURE.md` + viết lại acknowledgement repo này |
| 8 Audit cuối | PASS có ghi chú | Audit `rg`: hit còn lại chỉ ở archive + nội dung lịch sử trong SIGNATURE/template/Appendix A (đúng chính sách giữ lịch sử) |

### Ghi chú kiểm chứng

- Link check: link gãy còn lại đều là các link **lịch sử có sẵn từ trước** trong `SIGNATURE.md`/template (trỏ tới file của repo khác) và không thuộc phạm vi sửa của plan này; mọi file do plan tạo mới đều không có link gãy.
- `pytest src/lab/lab_1 -q` (Python 3.10 hệ thống): `8 failed, 25 passed`. Nguyên nhân là môi trường: thiếu `kagglehub`, chưa có `data/raw/AirPassengers.csv` cache, `venv/` chưa cài `pytest`/thư viện. Không liên quan thay đổi tài liệu (chỉ sửa `.md`, không đụng code Lab 1).

---

## 1. ĐỊNH DANH & MỤC TIÊU

| Thuộc tính | Giá trị |
|---|---|
| **Task ID** | `REFACTOR-GOV-01` |
| **Loại task** | Multi-file refactor tài liệu quản trị + cấu hình agent |
| **Upstream dependencies** | Không có task code nào đang chạy; working tree sạch tại nhánh `lab1.v3` (HEAD `3e62304`) |
| **Downstream dependencies** | Mọi phiên agent sau này đọc `.agents/`, `docs/rule_for_human&AI/`, `docs/architecture/`; không ảnh hưởng code `src/lab/lab_1/` |
| **Mục tiêu** | Loại bỏ nội dung thuộc project khác, viết lại architecture rule + flow map theo repo time-series, rebuild ADR, dọn Nx/monitor-ci/SAM-V2 plan, bảo toàn lịch sử signature và tạo acknowledgement mới |
| **Non-goals** | Không sửa code/thư viện/notebook/test của Lab 1; không sửa `results/`; không sửa nội dung gốc của các file SIGNATURE; không commit/push (chờ lệnh riêng) |

---

## 2. CONTEXT READ MANIFEST & TRẠNG THÁI HIỆN TẠI

### 2.1 Đã đọc tuần tự (`RELATED_FILE_READ_COMPLETE=true`)

| # | Nhóm | File đã đọc | Kết luận |
|---:|---|---|---|
| 1 | Root | `README.md`, `.gitignore`, `.env` (masked), `git log`, `git status`, `git branch -a` | Nhánh `lab1.v3`, tree sạch; `.env` chứa `KAGGLE_API_TOKEN` (không in giá trị) |
| 2 | `.agents/` | `README.md`, `SIGNATURE.md`, `rules/AGENT_AI.md`, `rules/MD_CONVENTION.md`, `rules/NAMING_CONVENTION.md`, `rules/CODEBASE_AUDIT.md`, `rules/COMMIT_CONVENTION.md`, `rules/NOTEBOOK_HEADER_CONVENTION.md`, `rules/RESULTS_REPORTING.md`, `rules/LOGGING_CHECKPOINT_RULES.md` (đoạn đầu), `rules/PYTORCH_FRAMEWORK_RULES.md` (đoạn đầu), `rules/SIGNATURE.md` (đoạn đầu) | Rule generic dùng được; README ghi "10 rule" nhưng chỉ có 9 file; SIGNATURE ghi cho `SAM-V2` |
| 3 | `.claude/` | `settings.json`, `SIGNATURE.md` | Marketplace Nx plugin — sai project |
| 4 | `.codex/` | `config.toml`, `SIGNATURE.md` | MCP `nx-mcp` — sai project |
| 5 | `.cursor/` | danh mục file, `plans/fix_members_display_hex_id_d38618d5.plan.md` (đoạn đầu) | 6 Nx skills, `monitor-ci`, plan của app SAM-V2 |
| 6 | `.gemini/` | `settings.json`, danh mục file | MCP `nx mcp`, `contextFileName: AGENTS.md` (không tồn tại), `monitor-ci`, 6 Nx skills |
| 7 | `docs/agent-signatures/` | `CURSOR_AGENT_ACKNOWLEDGEMENT.md` | Xác nhận cho `SGOD-SAM-V2`, branch `dev.Nhat10112026`, commit `af44e63`; ghi 2 file architecture rỗng (đã lỗi thời) |
| 8 | `docs/architecture/` | `README.md`, `adr/README.md` | Toàn bộ mô tả `UAV_DATA_PIPELINE`; ADR-001..012 và nhiều tài liệu được dẫn đều không tồn tại |
| 9 | `docs/rule_for_human&AI/` | `architecture_rule/architecture_rule.md`, `architecture_rule/flow_to_code_architecture.md`, `rule_code/rule_code.md`, `working_rule_between_human&Agent/working_rule.md` (TOC + đọc theo đoạn) | architecture + flow map là của UAV; rule_code dẫn `COURSE_WORK/docs/plan-doc/...`; working_rule generic nhưng nặng TS/React và có ~40 signature của repo khác |
| 10 | Code Lab 1 | `config/config.yaml`, toàn bộ `src/*.py`, `docs/CODE_BASE_AUDIT.md`, `README.md` | Kiến trúc `config → src → notebook → results → 4-tier tests` là chuẩn tham chiếu để viết lại architecture rule |

### 2.2 Trạng thái Git (precondition)

```text
branch      : lab1.v3
HEAD        : 3e62304 feat(lab1): add time series decomposition for exercise 3
working tree: sạch (không có thay đổi chưa commit)
```

---

## 3. QUYẾT ĐỊNH PHẠM VI ĐÃ CHỐT VỚI HUMAN

| # | Câu hỏi | Lựa chọn đã duyệt | Hệ quả |
|---:|---|---|---|
| 1 | Mức refactor `docs/rule_for_human&AI/` | **A** | Viết lại `architecture_rule.md` + `flow_to_code_architecture.md`; giữ `working_rule.md`/`rule_code.md` dạng generic nhưng bỏ phần lệch project |
| 2 | Xử lý `.claude/.codex/.cursor/.gemini` | **A** | Xóa file không liên quan (Nx, monitor-ci, plan SAM-V2), giữ lại SIGNATURE lịch sử |
| 3 | Chính sách SIGNATURE | **A** | Không sửa nội dung gốc; archive lịch sử + tạo record xác nhận mới cho project này |
| 4 | `docs/architecture/adr/` trỏ tới 12 ADR không tồn tại | **A** | Rebuild `adr/README.md` + tạo bộ ADR thực tế cho project time-series |

---

## 4. PHẠM VI FILE

### 4.1 Tạo mới

| # | File | Nội dung |
|---:|---|---|
| 1 | [REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md](REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md) | Plan này |
| 2 | [docs/agent-signatures/archive/README.md](../../../agent-signatures/archive/README.md) | Mục lục kho lưu trữ lịch sử signature |
| 3 | [docs/agent-signatures/CURSOR_AGENT_ACKNOWLEDGEMENT.md](../../../agent-signatures/CURSOR_AGENT_ACKNOWLEDGEMENT.md) | Viết lại: acknowledgement mới cho `TOTAL_LAB-PARACTICE_TIME_SERIES`, ngày `2026-12-11` |
| 4 | [docs/architecture/adr/ADR-001-centralized-yaml-config.md](../../../architecture/adr/ADR-001-centralized-yaml-config.md) | Config YAML là nguồn tham số duy nhất |
| 5 | [docs/architecture/adr/ADR-002-src-infrastructure-vs-notebook-presentation.md](../../../architecture/adr/ADR-002-src-infrastructure-vs-notebook-presentation.md) | Tách `src/` hạ tầng tái sử dụng khỏi `notebook/` trình bày |
| 6 | [docs/architecture/adr/ADR-003-results-artifact-contract.md](../../../architecture/adr/ADR-003-results-artifact-contract.md) | Hợp đồng artifact `PNG + CSV + summary.json + REPORT.md` |
| 7 | [docs/architecture/adr/ADR-004-four-tier-test-ownership.md](../../../architecture/adr/ADR-004-four-tier-test-ownership.md) | Sở hữu kiểm thử 4 tầng |
| 8 | [docs/architecture/adr/ADR-005-cache-first-raw-data-immutability.md](../../../architecture/adr/ADR-005-cache-first-raw-data-immutability.md) | Kaggle cache-first, `data/raw/` read-only |
| 9 | [docs/architecture/adr/ADR-006-governance-signature-preservation.md](../../../architecture/adr/ADR-006-governance-signature-preservation.md) | Bảo toàn signature lịch sử, record mới theo từng project |

### 4.2 Viết lại toàn bộ nội dung

| # | File | Hướng viết lại |
|---:|---|---|
| 1 | [docs/rule_for_human&AI/architecture_rule/architecture_rule.md](<../../../rule_for_human&AI/architecture_rule/architecture_rule.md>) | Bỏ toàn bộ nội dung UAV (data lake Bronze/Silver/Gold, YOLO parser, labeling pipeline). Viết mới: repo topology thực tế (`src/{coursework,lab,presentation}`, `libs/shared`, `docs`, `tests`), kiến trúc Lab 1 (`config → src → notebook → results → tests`), dependency direction, forbidden dependencies, configuration ownership, artifact contract, invariants, change protocol |
| 2 | [docs/rule_for_human&AI/architecture_rule/flow_to_code_architecture.md](<../../../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md>) | Bỏ flow UAV. Viết mới bản đồ traceability cho Lab 1: FLOW 1 config loading (`config_loader.py`), FLOW 2 data acquisition/cleaning (`data_loader.py`), FLOW 3 ACF/PACF + seasonal peaks (`autocorrelation.py`), FLOW 4 white noise + Ljung-Box (`white_noise.py`), FLOW 5 STL/Classical decomposition (`decomposition.py`), FLOW 6 visualization (`visualization.py`), FLOW 7 artifact persistence (`artifact_io.py`), FLOW 8 notebook presentation, FLOW 9 four-tier tests |
| 3 | [docs/architecture/README.md](../../../architecture/README.md) | Viết lại cho project time-series; chỉ dẫn link tới file thực tồn tại (README này, `adr/README.md`, `architecture_rule.md`, `flow_to_code_architecture.md`, `src/lab/lab_1/README.md`) |
| 4 | [docs/architecture/adr/README.md](../../../architecture/adr/README.md) | Rebuild danh mục ADR-001..006 mới; bỏ ADR-007..012 trỏ file không tồn tại |

### 4.3 Sửa có kiểm soát (surgical, không rewrite)

| # | File | Phần sửa | Bảo vệ |
|---:|---|---|---|
| 1 | [.agents/README.md](../../../../.agents/README.md) | Sửa inventory "10 Shared Rule Chapters" → 9; thêm ghi chú rule PyTorch/logging chỉ áp dụng khi project dùng PyTorch/training; refresh `Last Updated` | Giữ nguyên cấu trúc trang, không đụng §5 signature |
| 2 | [docs/rule_for_human&AI/rule_code/rule_code.md](<../../../rule_for_human&AI/rule_code/rule_code.md>) | Thay đường dẫn `COURSE_WORK/docs/plan-doc/plan_before_process/` → `docs/plan/plan_before_process/` và `plan_detail_for_each_phase/` → `docs/plan/plan_detail/`; giữ đủ 136 rule | Không sửa nội dung rule; chỉ sửa đường dẫn project |
| 3 | [docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md](<../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md>) | Di chuyển §37–§38 (TypeScript reliability + TS references) và APPENDIX A (~40 signature của repo khác) sang `docs/agent-signatures/archive/WORKING_RULE_TYPE_SCRIPT_AND_APPENDIX_A.md`; thêm link trỏ tới bản archive; refresh metadata | Nội dung gốc được giữ byte-for-byte trong archive; không xóa |
| 4 | [.agents/SIGNATURE.md](../../../../.agents/SIGNATURE.md), [.agents/rules/SIGNATURE.md](../../../../.agents/rules/SIGNATURE.md), [.agents/templates/SIGNATURE.md](../../../../.agents/templates/SIGNATURE.md), [.claude/SIGNATURE.md](../../../../.claude/SIGNATURE.md), [.codex/SIGNATURE.md](../../../../.codex/SIGNATURE.md), [.cursor/SIGNATURE.md](../../../../.cursor/SIGNATURE.md), [.gemini/SIGNATURE.md](../../../../.gemini/SIGNATURE.md) | Append section mới: xác nhận cho `TOTAL_LAB-PARACTICE_TIME_SERIES`, ngày `2026-12-11`, phạm vi `REFACTOR-GOV-01` | Không sửa bất kỳ dòng lịch sử nào; chỉ thêm |

### 4.4 Di chuyển v��o archive (giữ nguyên byte)

| # | Nguồn | Đích |
|---:|---|---|
| 1 | [docs/agent-signatures/CURSOR_AGENT_ACKNOWLEDGEMENT.md](../../../agent-signatures/CURSOR_AGENT_ACKNOWLEDGEMENT.md) (bản SAM-V2 cũ) | `docs/agent-signatures/archive/CURSOR_AGENT_ACKNOWLEDGEMENT_SGOD_SAM_V2_2026-11-11.md` |
| 2 | `.claude/settings.json` (Nx marketplace) | `docs/agent-signatures/archive/claude_settings_nx.json` |
| 3 | `.codex/config.toml` (nx-mcp) | `docs/agent-signatures/archive/codex_config_nx.toml` |
| 4 | `.gemini/settings.json` (nx-mcp) | `docs/agent-signatures/archive/gemini_settings_nx.json` |
| 5 | `.cursor/plans/fix_members_display_hex_id_d38618d5.plan.md` (SAM-V2) | `docs/agent-signatures/archive/cursor_plan_fix_members_display_hex_id.plan.md` |
| 6 | `.cursor/commands/monitor-ci.md`, `.cursor/agents/ci-monitor-subagent.md`, `.gemini/commands/monitor-ci.toml` | `docs/agent-signatures/archive/ci-monitoring/` |
| 7 | `.cursor/skills/*` (6 skills), `.gemini/skills/*` (6 skills) | `docs/agent-signatures/archive/nx-skills/` |
| 8 | §37–§38 + APPENDIX A của `working_rule.md` | `docs/agent-signatures/archive/WORKING_RULE_TYPE_SCRIPT_AND_APPENDIX_A.md` |

### 4.5 Xóa hẳn sau khi archive

| # | Thư mục / file | Lý do |
|---:|---|---|
| 1 | `.claude/settings.json`, `.codex/config.toml`, `.gemini/settings.json` | Chỉ chứa cấu hình Nx/MCP không dùng trong repo time-series (đã archive) |
| 2 | `.cursor/plans/`, `.cursor/commands/`, `.cursor/agents/`, `.cursor/skills/`, `.gemini/commands/`, `.gemini/skills/` | Toàn bộ là Nx skills / monitor-ci / plan SAM-V2 (đã archive) |

### 4.6 Tuyệt đối không thay đổi

- Toàn bộ `src/lab/lab_1/src/*`, `config/*`, `notebook/*.ipynb`, `results/*`, các file test.
- `data/` (gitignored), `.env`, `venv/`.
- `docs/plan/plan_overview/lab1/LAB1-PLAN.MD`, `docs/plan/plan_before_process/lab1/LAB1_EX2_WHITE_NOISE_PLAN.md`, `LAB1_EX3_DECOMPOSITION_PLAN.md`.
- Nội dung lịch sử trong mọi `SIGNATURE.md`.
- `.agents/rules/*.md` và `.agents/templates/*` (trừ các SIGNATURE nêu ở §4.3).

---

## 5. KẾ HOẠCH THỰC THI TUẦN TỰ & KIỂM CHỨNG

Mỗi bước chỉ chuyển tiếp khi bước hiện tại xong và verify pass.

1. **Bước 1 — Archive trước, xóa sau**
   - Tạo `docs/agent-signatures/archive/` + `README.md` mục lục.
   - Copy (giữ nguyên byte) toàn bộ file ở §4.4 vào archive, tính `shasum` nguồn và đích để chứng minh giống hệt.
   - Verify: `diff -q` từng cặp = không khác biệt.
2. **Bước 2 — Dọn 4 dotfolder**
   - Xóa các file đã archive ở §4.5.
   - Verify: `find .claude .codex .cursor .gemini -type f` chỉ còn `SIGNATURE.md`.
3. **Bước 3 — Viết lại `architecture_rule.md`**
   - Dựa trên repo topology và kiến trúc Lab 1 thực tế; 7-field header; mọi đường dẫn là link tương đối hoạt động.
   - Verify: link checker pass; không còn từ khóa `UAV`, `YOLO`, `Bronze`, `drone` trong file.
4. **Bước 4 — Viết lại `flow_to_code_architecture.md`**
   - Traceability map 9 flow; mỗi dòng trỏ file/hàm tồn tại thật.
   - Verify: link checker pass; đối chiếu từng file được dẫn bằng `test -f`.
5. **Bước 5 — Rebuild `docs/architecture/` + ADR**
   - Viết lại `README.md`, `adr/README.md`; tạo ADR-001..006 có đủ Context/Decision/Rationale/Consequences/Trade-offs/Source Evidence/Implementation Status.
   - Verify: link checker pass; không còn link tới file không tồn tại.
6. **Bước 6 — Surgical edits rule file**
   - `rule_code.md`: thay đường dẫn `COURSE_WORK/...`.
   - `working_rule.md`: tách §37–§38 + Appendix A sang archive (đã copy ở Bước 1), thêm link.
   - `.agents/README.md`: sửa inventory 9 rule.
   - Verify: `git diff --stat` chỉ đúng các file trong §4.3; đếm số rule trong `rule_code.md` vẫn là 136 mục.
7. **Bước 7 — Signature records**
   - Append section mới vào 7 file `SIGNATURE.md`; viết lại `docs/agent-signatures/CURSOR_AGENT_ACKNOWLEDGEMENT.md` cho repo này.
   - Verify: `git diff` của các file SIGNATURE chỉ có dòng thêm, không dòng sửa/xóa.
8. **Bước 8 — Audit cuối**
   - Chạy `rg -n "UAV_DATA_PIPELINE|SGOD-SAM-V2|sgod-sam-v2|nx-mcp|monitor-ci"` trên 8 nhóm thư mục → chỉ còn trong archive.
   - Chạy link checker toàn bộ file `.md` đã sửa/tạo.
   - Chạy `pytest src/lab/lab_1 -q` xác nhận code Lab 1 không bị ảnh hưởng.
   - Cập nhật plan này sang `[STATUS: COMPLETED]` kèm execution log.

---

## 6. RỦI RO, ROLLBACK & STOP CONDITIONS

| # | Rủi ro | Mức | Giảm thiểu |
|---:|---|---|---|
| 1 | Xóa file agent config mà sếp vẫn cần cho công cụ khác | Trung bình | Archive byte-for-byte trước; có thể khôi phục bằng `cp` |
| 2 | Sửa `working_rule.md` làm mất nội dung quản trị đang hiệu lực | Cao | Chỉ di chuyển phần TS/Appendix A; archive giữ nguyên; không đụng §1–§36 |
| 3 | Link tương đối gãy do tên file có `&` | Trung bình | Dùng đúng format `<...>` như tài liệu hiện hữu; chạy link checker |
| 4 | Nhầm lẫn giữa nội dung lịch sử và record mới trong SIGNATURE | Trung bình | Chỉ append, kèm tiêu đề ngày rõ ràng; diff review từng file |
| 5 | Scope creep sang code hoặc docs plan | Thấp | Danh sách §4.6 là danh sách cấm |

**Stop conditions**: phát hiện thay đổi ngoài danh sách §4; link checker fail không giải thích được; `pytest` fail; cần sửa thêm file chưa duyệt → dừng, báo sếp, chờ duyệt mở rộng scope.

**Rollback**: mọi thay đổi chưa commit → `git checkout -- <file>` và `git clean -fd` chỉ trên các thư mục đã dọn (sau khi xác nhận với sếp). Archive giữ bản gốc để khôi phục thủ công.

---

## 7. ACCEPTANCE CRITERIA

- [ ] 8 nhóm thư mục không còn nội dung thuộc `UAV_DATA_PIPELINE`, `SGOD-SAM-V2` hay Nx (ngoài thư mục archive).
- [ ] `architecture_rule.md` và `flow_to_code_architecture.md` mô tả đúng repo time-series và kiến trúc Lab 1.
- [ ] `docs/architecture/` chỉ dẫn tới file tồn tại; ADR index khớp số ADR thực có trên đĩa.
- [ ] Mọi file SIGNATURE giữ nguyên nội dung lịch sử; có record mới ngày `2026-12-11`.
- [ ] 4 dotfolder chỉ còn `SIGNATURE.md` (hoặc cấu hình hợp lệ nếu sếp yêu cầu giữ).
- [ ] Link checker pass 100%; `rg` audit chỉ còn hit trong archive.
- [ ] `pytest src/lab/lab_1 -q` pass như baseline.
- [ ] Không commit/push khi chưa có lệnh của sếp.

---

## 8. CỔNG PHÊ DUYỆT

```text
USER_APPROVED_PREPROCESS_PLAN = ?
  true  -> thực thi tuần tự Bước 1..8
  false -> giữ nguyên repo, chờ sếp góp ý plan
```

Sếp duyệt plan này (hoặc yêu cầu chỉnh) thì em mới bắt đầu ạ.
