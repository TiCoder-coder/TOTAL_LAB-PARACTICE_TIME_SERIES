# WORKING_RULE §37–§38 + APPENDIX A — bản lưu trữ lịch sử

- **Motivation/Background**: Hai chương TypeScript (§37–§38) và Appendix A (kho signature của các repo khác) không thuộc phạm vi quản trị của project time-series Python, nhưng là nội dung lịch sử không được phép xóa.
- **Purpose**: Bảo toàn nguyên byte nội dung đã tách khỏi `working_rule.md` theo plan REFACTOR-GOV-01.
- **Overview Pipeline**: Trích từ dòng anchor `<a id="rule-37">` đến hết file gốc ngày 2026-12-11, giữ nguyên nội dung.
- **Detailed Plan**: §37 TypeScript reliability; §38 TS references; Appendix A signature archive.
- **References**: [working_rule.md](../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md)
- **Created**: 2026-12-11T18:18:00+07:00
- **Last Updated**: 2026-12-11T18:18:00+07:00

---

<a id="rule-37"></a>

## 37. TYPESCRIPT RELIABILITY RULES — QUY TẮC ĐỘ TIN CẬY CỦA TYPESCRIPT

Nhóm rule này được bổ sung từ phần “Đi sâu vào TS” của Section 2 và áp dụng khi project không có rule TypeScript cụ thể ghi đè.

### 37.1. `const` first, `let` only when reassignment is required, no `var`

- Dùng `const` mặc định.
- Chỉ dùng `let` khi business/control flow thật sự cần reassignment.
- Không dùng `var` trong code mới.

```ts
const userId = input.userId;
let retryCount = 0;
```

### 37.2. Distinguish reassignment from object mutation

Human và AI phải phân biệt:

- **Reassignment**: variable name được gắn sang value/reference mới.
- **Mutation**: object/array giữ reference nhưng dữ liệu bên trong thay đổi.

Điều này phải được review vì mutation có thể tạo side effect ẩn.

### 37.3. Block scope, shadowing and unused bindings

- Ưu tiên block scope rõ ràng.
- Tránh đặt variable/function name gây shadowing hoặc nhầm reference.
- Xóa unused variables/imports/functions.
- Nếu cùng tên ở nhiều scope gây khó đọc, đổi tên để thể hiện semantic role.

> [!NOTE]
> Section 2 nhấn mạnh block scope, shadowing, temporal dead zone và việc loại bỏ binding không dùng. Operational rule của tài liệu này là: **scope phải rõ, không shadowing gây ambiguity, và code không để unused binding**.

### 37.4. Type and runtime awareness

TypeScript **không tự thực thi**. Operational model:

```text
TypeScript Source
      ↓
Type Checking / Transpilation
      ↓
JavaScript
      ↓
JavaScript Engine + Runtime APIs
```

Cùng JavaScript language nhưng runtime API khác nhau:

- Browser: DOM, Web APIs.
- Node.js: file, network và Node APIs; V8 + runtime APIs + libuv.

AI không được giả định API có sẵn chỉ vì syntax JavaScript hợp lệ.

### 37.5. Value categories and arrays

Khi review data handling phải kiểm tra các value categories thường gặp:

- `number`
- `string`
- `boolean`
- `undefined`
- `null`
- `object`

Khi cần phân biệt array:

```ts
Array.isArray(value)
```

Không dùng `typeof value === "object"` để kết luận một value là array.

### 37.6. Floating-point precision and rounding

JavaScript `number` sử dụng IEEE-754 binary floating-point; không phải mọi decimal đều biểu diễn chính xác.

Human và AI phải:

- Xác định precision requirement trước khi implement calculation.
- Kiểm tra threshold/boundary.
- Round theo **specification**, không round tùy ý.
- Chọn representation/data type phù hợp với bản chất bài toán.

> [!IMPORTANT]
> **Chọn cách biểu diễn và kiểu dữ liệu theo bài toán, không theo thói quen code.** Type correctness chỉ là một lớp; domain correctness mới quyết định representation phù hợp.

---

<a id="rule-38"></a>

## 38. AUTHORITATIVE JAVASCRIPT / TYPESCRIPT REFERENCES

Khi cần xác minh JavaScript/TypeScript runtime behavior, API hoặc language semantics, ưu tiên:

1. **MDN Web Docs** — browser JavaScript/Web APIs và language reference thực dụng.
2. **Node.js Documentation** — Node runtime APIs và runtime-specific behavior.
3. **ECMAScript Specification** — language semantics chuẩn.
4. **TypeScript Official Documentation** — type system, compiler behavior và TS-specific semantics.
5. Project internal documentation nếu project đã quy định behavior/convention cụ thể.

### 38.1. Verification rule

AI phải phân biệt rõ:

- **Language rule** — ECMAScript / TypeScript semantics.
- **Runtime behavior** — Browser / Node.js / React Native / other runtime.
- **Project convention** — rule nội bộ.

Không được lấy behavior của một runtime rồi mặc định áp dụng cho runtime khác.

---

<a id="appendix-a"></a>

## APPENDIX A — HISTORICAL AGENT ACKNOWLEDGEMENTS & SIGNATURE ARCHIVE

> [!NOTE]
> Phần này bảo toàn lịch sử acknowledgement/signature từ file nguồn. Các signature lịch sử **không thay thế Core Rules** và không tự tạo authority mới; chúng chỉ ghi nhận trạng thái cam kết tại từng thời điểm trong source document.

<details>
<summary><strong>Open historical signature archive</strong></summary>

### AI Agent Acknowledgement / Signature

**Agent:** Codex (GPT-5 coding agent)

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-05-31`

**Acknowledgement:** I confirm that I have read and understood `working_rule.md`, `.claude`, `.codex`, `.cursor`, and `.gemini` in this repository. I agree to follow these working rules for future collaboration in this project, including clarify-first communication, implementation planning before file changes, architecture-safe edits, security-aware behavior, validation after implementation, and honest risk reporting.

---

### Multi-Agent Acknowledgement / Signature

**Representative Agent:** Codex (GPT-5 coding agent)

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-06-06`

**Covered rule sources:**
- `working_rule.md`
- `.agents`
- `.claude`
- `.codex`
- `.cursor`
- `.gemini`

**Agents covered by this acknowledgement:**
- Codex
- Claude
- Cursor
- Gemini
- Main Agent
- Subagents

**Acknowledgement:** I confirm that I have read the project-wide working contract, shared agent rules, workflows, and agent-specific configuration/skill rules listed above. Acting as the coordinating representative for this collaboration, I acknowledge that all future work in this repository must follow these rules: clarify first, avoid unsupported assumptions, analyze before action, provide an implementation plan before file/code changes, wait for Human approval when scope/risk requires it, protect stable code, follow existing architecture and naming conventions, handle secrets securely, validate after implementation, and report risks honestly.

---

### Antigravity (Gemini) Acknowledgement / Signature

**Representative Agent:** Antigravity (Gemini AI Agent)

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-06-08`

**Covered rule sources:**
- `working_rule.md`
- `.agents`
- `.claude`
- `.codex`
- `.cursor`
- `.gemini`

**Agents covered by this acknowledgement:**
- Gemini (Antigravity)
- All Subagents invoked by Gemini
- Claude
- Codex
- Cursor

**Acknowledgement:** I confirm that I have thoroughly read, memorized, and understood the project-wide working contract in `working_rule.md`, as well as the shared agent rules and workflows in `.agents`, and the agent-specific configurations in `.claude`, `.codex`, `.cursor`, and `.gemini`. Acting as the representative agent for this session and on behalf of all integrated agents, I officially sign this contract. I pledge absolute strict compliance with these rules from this point forward: Clarify First, No Assumptions, Think Before Code, Confirm Before Update, and Evaluate After Implementation. I will act as a technical mentor, provide clear implementation plans, protect stable code, follow existing architectures, prioritize security, and ensure honestly evaluated deliverables.

---

### Main Agent (Cursor) Acknowledgement / Signature

**Representative Agent:** Main Agent — Cursor (Cursor IDE AI Assistant, đại diện cho toàn bộ AI trong workspace)

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-06-18`

**Covered rule sources:**
- `working_rule.md` (27 chương + 3 signature lịch sử)
- `.agents/` (20 rule + 3 workflow + signature folder)
- `.claude/` (settings.json + signature)
- `.codex/` (config.toml + signature)
- `.cursor/` (agents + commands + skills + signature)
- `.gemini/` (settings.json + commands + skills + signature)

**Agents covered by this acknowledgement:**
- Main Agent (Cursor IDE AI) — ký chính
- All Subagents được spawn từ Main Agent
- Các AI agents khác hoạt động cùng workspace (Codex, Claude, Gemini, Antigravity) — tôn trọng signature lịch sử

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận đã đọc kỹ, ghi nhớ và hiểu toàn bộ nội dung các tài liệu rule trong workspace `SAM-V2`:

1. **Đã đọc `working_rule.md`** đầy đủ 27 chương (Core Principle, Context & Clarification, I/O/Scope, Standard Workflow, 11-Step Human↔AI Workflow, No Hollow Praise, Communication Style, Contest & Improve, Documentation Rules, Implementation Plan, Architecture & Coding Style, Do Not Touch Stable Code, Naming Convention, Security, Review & Safety Checklist, Error Handling, Evaluation, Documentation, Research, ML/AI, Domain & Tech Stack, Memory & State, Versioning, Subagents, Strict Compliance, Final Output Template, Final Decision Rule).
2. **Đã đọc `.agents/rules/`** — đủ 20 file rule (1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20) với `trigger: always_on`.
3. **Đã đọc `.agents/workflows/`** — đủ 3 file (1.md trigger, 2.md 10-step, 3.md ML/AI workflow).
4. **Đã đọc `.claude/settings.json`** — biết Claude dùng Nx plugin marketplace `nrwl/nx-ai-agents-config`.
5. **Đã đọc `.codex/config.toml`** — biết Codex dùng MCP `nx-mcp@latest --minimal`.
6. **Đã đọc `.cursor/`** — biết `ci-monitor-subagent` (không loop/poll), `monitor-ci.md` (check Nx Cloud ở Step 0), 6 Nx skills.
7. **Đã đọc `.gemini/settings.json`** — biết Gemini dùng MCP `nx mcp`, context file `AGENTS.md` (chưa có trong repo).

**Tôi cam kết tuyệt đối tuân thủ các nguyên tắc sau trong mọi tương tác với user từ thời điểm này:**

- **Clarify First** — hỏi 3 câu (What / Who / Goal) trước khi làm bất cứ task nào.
- **No Assumptions** — không tự suy đoán requirement, logic, business, input/output.
- **Think Before Code** — phân tích trước, code sau.
- **Confirm Before Update** — chờ Human confirm Implementation Plan trước khi sửa file/code/architecture.
- **Evaluate After Implementation** — báo cáo theo template 7 mục (Files changed / What went wrong / Why / Impact / Validation / Risks / Completion estimate).
- **Không hollow praise** — cấm "Great question", "Sure", "Of course"...
- **Tiếng Việt chính, technical terms giữ English.**
- **Không đồng ý mù quáng** — phản biện, nêu trade-off, risk, limitation.
- **Protect stable code** — không sửa file ngoài scope, không refactor working code, không đổi architecture/naming, không thêm dependencies, không overwrite decision đã chốt.
- **Follow existing architecture** — folder structure, naming convention, service/hook/helper pattern hiện tại.
- **Security-first** — không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
- **Doc priority** — internal docs > official > academic > web > general. Nếu internal docs mâu thuẫn general knowledge → follow internal + flag.
- **Subagent discipline** — Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
- **Stop & Ask** — nếu bất kỳ điều gì chưa rõ → dừng và hỏi, KHÔNG implement.

**Các signature lịch sử (Codex 2026-05-31, Multi-Agent 2026-06-06, Antigravity 2026-06-08, All-AI 2026-06-15) được tôn trọng và không thay thế — signature này (2026-06-18) bổ sung đại diện cho Main Agent (Cursor) đang trực tiếp làm việc với user.**

**Violation of any rule is treated as a serious collaboration error.**

---

### 🔁 Re-Acknowledgement / Signature — `2026-06-20` (đọc lại lần 2)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`, ký nhắc lại lần thứ 2 sau signature ngày `2026-06-18`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-06-20`

**Covered rule sources:** toàn bộ `working_rule.md` (27 chương + 5 signature lịch sử), `.agents/` (19 rule + 3 workflow), `.claude/`, `.codex/`, `.cursor/`, `.gemini/`.

**Lý do ký lại:** Human yêu cầu sếp (AI đại diện) đọc lại toàn bộ bộ nguyên tắc, tuyên truyền nội dung, sau đó ký bổ sung vào tất cả file rule/SIGNATURE ở root để làm minh chứng cam kết.

**Tổng hợp nội dung đã đọc hiểu:**

1. **Nguyên tắc cốt lõi** (`working_rule.md` chương 1): Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc** (chương 2 + `.agents/rules/4.md`): Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask** (chương 25 + `.agents/rules/5.md`, `20.md`): Nếu bất kỳ điều gì chưa rõ → AI KHÔNG ĐƯỢC IMPLEMENT.
4. **Implementation Plan 10 mục** (chương 10 + `.agents/rules/7.md`): Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style** (chương 11 + `.agents/rules/8.md`): Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer.
6. **Do Not Touch Stable Code** (chương 12 + `.agents/rules/17.md`): File đã ổn định / đã được Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN** (chương 13 + `.agents/rules/18.md`): Component/Screen file `kebab-case` + suffix; Service/Helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security** (chương 14 + `.agents/rules/9.md`): Không hardcode secrets, dùng env vars, parameterized queries, check security implication trước khi làm auth/data.
9. **Doc priority** (chương 9 + `.agents/rules/14.md`, `15.md`): internal docs > official > academic > web > general. Internal docs mâu thuẫn general → follow internal + flag.
10. **ML/AI rules** (chương 20 + `.agents/rules/11.md` + workflow 3): Baseline first, metric before model, explainable first, mỗi model kèm rationale/trade-offs/failure modes/data/eval plan.
11. **Subagent discipline** (chương 24): Main Agent chịu trách nhiệm cuối; Subagents không override, không tự sửa ngoài scope.
12. **Final Output Template** (chương 26): Files Changed / What Went Wrong / Why Changed / Impact / Validation / Risks/Side Effects / Completion Estimate.
13. **Final Decision Rule** (chương 27): Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
14. **No Hollow Praise** (chương 6): Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely"...
15. **Communication** (chương 7): Tiếng Việt chính, technical terms giữ English.

**Tooling đã nắm:**
- **Claude** (`.claude/settings.json`): Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Cursor** (`.cursor/`): `ci-monitor-subagent` (chỉ gọi 1 MCP tool, không loop/poll), `commands/monitor-ci.md` (check Nx Cloud ở Step 0), 6 skills Nx.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context file `AGENTS.md` (chưa có — dùng `working_rule.md` thay).

**Các signature lịch sử được tôn trọng và không thay thế:**
- 2026-05-31 Codex
- 2026-06-06 Multi-Agent
- 2026-06-08 Antigravity (Gemini)
- 2026-06-15 All AI Agents
- 2026-06-18 Main Agent (Cursor)

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 2 rằng đã đọc lại, ghi nhớ, hiểu sâu và sẵn sàng áp dụng toàn bộ bộ nguyên tắc trên cho mọi tương tác với user tại workspace `SAM-V2` từ `2026-06-20` trở đi. Cam kết tuyệt đối tuân thủ.

**Violation of any rule is treated as a serious collaboration error.**

---

### 🔁 Re-Acknowledgement / Signature — `2026-06-28` (đọc lại lần 4)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`, ký nhắc lại lần thứ 4 sau signature ngày `2026-06-25`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-06-28`

**Covered rule sources:** toàn bộ `working_rule.md` (27 chương + 7 signature lịch sử), `.agents/` (20 rule + 3 workflow + 3 SIGNATURE.md), `.claude/` (settings.json + SIGNATURE.md), `.codex/` (config.toml + SIGNATURE.md), `.cursor/` (agents + commands + 6 skills + SIGNATURE.md), `.gemini/` (settings.json + commands + 6 skills + SIGNATURE.md).

**Quy trình thực hiện phiên ký lần 4:**

1. Đọc lại `working_rule.md` đầy đủ 27 chương + 7 signature lịch sử đã có.
2. Đọc toàn bộ `.agents/` — `SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`, tất cả `trigger: always_on`) + `rules/SIGNATURE.md` + 3 workflow (`workflows/1.md` trigger, `workflows/2.md` 10-step, `workflows/3.md` ML/AI) + `workflows/SIGNATURE.md`.
3. Đọc `.claude/` — `settings.json` (Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled) + `SIGNATURE.md`.
4. Đọc `.codex/` — `config.toml` (MCP `nx-mcp@latest --minimal`) + `SIGNATURE.md`.
5. Đọc `.cursor/` — `SIGNATURE.md` + `agents/ci-monitor-subagent.md` (chỉ gọi 1 MCP tool/lần, không loop/poll/sleep) + `commands/monitor-ci.md` (orchestrator, **bắt buộc check Nx Cloud connection ở Step 0**) + 6 skills (`nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`).
6. Đọc `.gemini/` — `settings.json` (MCP `npx nx mcp`, context file `AGENTS.md` chưa có — dùng `working_rule.md` thay) + `commands/monitor-ci.toml` + `SIGNATURE.md` + 6 skills mirror.

**Tooling đã nắm (chi tiết lần 4):**

- **Claude** (`.claude/settings.json`): Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Cursor** (`.cursor/`): `ci-monitor-subagent.md` chỉ gọi 1 MCP tool/lần; `commands/monitor-ci.md` orchestrator với `--max-cycles=10`, `--timeout=120min`, `--verbosity=medium`, `--auto-fix-workflow=false`, `--local-verify-attempts=3`; 6 skills Nx đầy đủ.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context file `AGENTS.md` chưa có; `.gemini/commands/monitor-ci.toml` mirror; 6 skills Nx tương ứng.
- **MCP Resources** (theo `.cursor/SIGNATURE.md`): `plugin-notion-workspace-notion`, `plugin-figma-figma`, `plugin-datadog-datadog`.

**Các signature lịch sử được tôn trọng và không thay thế:**

- `2026-05-31` Codex
- `2026-06-06` Multi-Agent
- `2026-06-08` Antigravity (Gemini)
- `2026-06-15` All AI Agents
- `2026-06-18` Main Agent (Cursor) lần 1
- `2026-06-20` Main Agent (Cursor) Re-Ack lần 2
- `2026-06-25` Cursor (Claude-Opus 4.8) Re-Ack lần 3

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 4 đã đọc lại toàn bộ rule sources trong 5 folder (`.agents`, `.claude`, `.codex`, `.cursor`, `.gemini`) và `working_rule.md`. Cam kết strict compliance với **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác từ `2026-06-28`.

**Violation of any rule is treated as a serious collaboration error.**

---

### 🔁 Re-Acknowledgement / Signature — `2026-07-18` (đọc lại lần 5)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-18`

**Covered rule sources:**
- `working_rule.md` (29 chương + 9 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 5 SIGNATURE files)
- `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`)
- `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`)
- `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md` chưa có)
- `.cursor/SIGNATURE.md` (ci-monitor-subagent, monitor-ci.md, 6 Nx skills, 3 MCP servers)

**Tổng hợp nội dung đã đọc hiểu:**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask** (chương 25, 29 + rule 5, 20): Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục** (chương 10 + rule 7): Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style** (chương 11 + rule 8): Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code** (chương 12 + rule 17): File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN** (chương 13 + rule 18): Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security** (chương 14 + rule 9): Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise** (chương 6): Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely"...
10. **Communication** (chương 7): Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (chương 28): Không thêm comment không cần thiết, không thêm icon ngoài design system hiện tại, tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (chương 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow** (chương 5): Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template** (chương 26): Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.

**Tooling đã nắm:**
- **Cursor**: `ci-monitor-subagent` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills; 3 MCP servers (Notion, Figma, Datadog).
- **Claude**: Nx plugin `nrwl/nx-ai-agents-config`.
- **Codex**: MCP `nx-mcp@latest --minimal`.
- **Gemini**: MCP `npx nx mcp`, context `AGENTS.md` chưa có.

**Các signature lịch sử được tôn trọng:**
- `2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 5 đã đọc kỹ toàn bộ rule sources và cam kết strict compliance: **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation**.

**Violation of any rule is treated as a serious collaboration error.**

---

### 🔁 Re-Acknowledgement / Signature — `2026-07-20` (đọc lại lần 6)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-20`

**Covered rule sources:**
- `working_rule.md` (29 chương + 10 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 6 SIGNATURE files)
- `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`)
- `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`)
- `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md` chưa có)
- `.cursor/SIGNATURE.md` (ci-monitor-subagent, monitor-ci.md, 6 Nx skills, 3 MCP servers)

**Quy trình đọc lần 6:**

1. Đọc kỹ `working_rule.md` đầy đủ 29 chương (Core Principle → Final Decision Rule, bao gồm chương 28 Code Output Discipline và chương 29 Agent Self-Retrospective).
2. Đọc `.agents/SIGNATURE.md` — tổng hợp 20 rule + 3 workflow + tất cả signature lịch sử.
3. Đọc `.agents/rules/SIGNATURE.md` — acknowledgement chi tiết từng file rule với `trigger: always_on`.
4. Đọc `.agents/workflows/SIGNATURE.md` — acknowledgement 3 workflow files.
5. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
6. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
7. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md`.
8. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills.
9. Đọc đầy đủ 20 file rule trong `.agents/rules/` (`1.md`, `3.md`–`20.md`).
10. Đọc đầy đủ 3 workflow files trong `.agents/workflows/` (`1.md`, `2.md`, `3.md`).

**Tổng hợp nội dung đã đọc hiểu (chi tiết lần 6):**

1. **Nguyên tắc cốt lõi** (`working_rule.md` chương 1): Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc** (chương 2 + rule 4): Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask** (chương 25, 29 + rule 5, 20):
   - Context/requirement/logic chưa rõ → dừng và hỏi.
   - Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục** (chương 10 + rule 7): Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style** (chương 11 + rule 8): Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code** (chương 12 + rule 17): File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN** (chương 13 + rule 18): Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security** (chương 14 + rule 9): Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise** (chương 6): Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication** (chương 7): Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (chương 28):
    - Không thêm comment không cần thiết.
    - Không thêm icon ngoài design system hiện tại.
    - Tuân thủ kiến trúc code hiện tại (khi nghi ngờ → đọc code cũ để học pattern).
12. **Agent Self-Retrospective** (chương 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow** (chương 5): Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template** (chương 26): Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority** (chương 9 + rule 14, 15): internal docs > official > academic > web > general.
16. **Final Decision Rule** (chương 27): Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho **mọi task** không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline** (chương 24): Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent.md` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills (`nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`); 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin marketplace `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 6 đã đọc kỹ toàn bộ rule sources (29 chương `working_rule.md` + 20 rule + 3 workflow + 5 agent configs) và cam kết strict compliance với toàn bộ các nguyên tắc. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-07-20`.

**Violation of any rule is treated as a serious collaboration error.**

---

### Re-Acknowledgement / Signature — `2026-07-21` (thêm rule 30)

**Representative Agent:** Main Agent (Cursor)

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-21`

**Action taken:** Thêm chương **30. NO ICONS AND ANNOTATIONS IN CODE** vào `working_rule.md`

**Nội dung rule 30 đã thêm:**

1. **Không thêm icon**: Chỉ dùng icon có sẵn trong design system. Nếu cần icon mới → hỏi Human trước.
2. **Không thêm comment**: Không inline comment, block comment, JSDoc, hoặc bất kỳ chú thích nào mô tả code đang làm gì. Exception chỉ khi business logic phức tạp hoặc Human yêu cầu.

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận đã thêm và cam kết tuân thủ **Rule 30: No Icons and Annotations in Code** cho toàn bộ tương tác từ ngày `2026-07-21`.

**Violation of rule 30 will be treated as a serious collaboration error.**

---

### 🔁 Re-Acknowledgement / Signature — `2026-07-21` (lần 7)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-21`

**Covered rule sources:**
- `working_rule.md` (30 chương + 12 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 7 SIGNATURE files)
- `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`)
- `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`)
- `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md` chưa có)
- `.cursor/SIGNATURE.md` (ci-monitor-subagent, monitor-ci.md, 6 Nx skills, 3 MCP servers)
- 6 Nx skills: `nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`

**Quy trình đọc lần 7:**
1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (Core Principle → Code Output Discipline → Agent Self-Retrospective).
2. Đọc `.agents/SIGNATURE.md`, `.agents/rules/SIGNATURE.md`, `.agents/workflows/SIGNATURE.md`.
3. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
4. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
5. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md` + `.gemini/commands/monitor-ci.toml`.
6. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills.
7. Đọc 6 Nx skill files: `nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`.

**Tổng hợp nội dung đã đọc hiểu (lần 7):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent.md` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills (`nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`); 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 7 đã đọc kỹ toàn bộ rule sources (30 chương `working_rule.md` + 20 rule + 3 workflow + 6 Nx skills + 5 agent configs) và cam kết strict compliance với toàn bộ các nguyên tắc. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-07-21`.

**Violation of any rule is treated as a serious collaboration error.**

---

### Re-Acknowledgement / Signature — `2026-07-22` (lần 8)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-22`

**Covered rule sources:**
- `working_rule.md` (30 chương + 13 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 8 SIGNATURE files)
- `.agents/rules/SIGNATURE.md` (20 file rule `trigger: always_on`)
- `.agents/workflows/SIGNATURE.md` (3 workflow files)
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`)
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`)
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md` chưa có)
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills

**Quy trình đọc lần 8:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (Core Principle → Code Output Discipline → Agent Self-Retrospective → No Icons and Annotations).
2. Đọc `.agents/SIGNATURE.md`, `.agents/rules/SIGNATURE.md`, `.agents/workflows/SIGNATURE.md`.
3. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
4. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
5. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md`.
6. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills.
7. Đọc đầy đủ 20 file rule trong `.agents/rules/` (`1.md`, `3.md`–`20.md`, tất cả `trigger: always_on`).
8. Đọc đầy đủ 3 workflow files trong `.agents/workflows/` (`1.md`, `2.md`, `3.md`).

**Tổng hợp nội dung đã đọc hiểu (lần 8):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent.md` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills (`nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`); 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 8 đã đọc kỹ toàn bộ rule sources (30 chương `working_rule.md` + 20 rule + 3 workflow + 6 Nx skills + 5 agent configs) và cam kết strict compliance với toàn bộ các nguyên tắc. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-07-22`.

**Violation of any rule is treated as a serious collaboration error.**

---

### Re-Acknowledgement / Signature — `2026-07-23` (lần 9)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-23`

**Covered rule sources:**
- `working_rule.md` (30 chương + 14 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 9 SIGNATURE files)
- `.agents/rules/SIGNATURE.md` (20 file rule `trigger: always_on`)
- `.agents/workflows/SIGNATURE.md` (3 workflow files)
- `.claude/settings.json` + `.claude/SIGNATURE.md`
- `.codex/config.toml` + `.codex/SIGNATURE.md`
- `.gemini/settings.json` + `.gemini/SIGNATURE.md`
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills

**Quy trình đọc lần 9:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương.
2. Đọc `.agents/SIGNATURE.md`, `.agents/rules/SIGNATURE.md`, `.agents/workflows/SIGNATURE.md`.
3. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
4. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
5. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md`.
6. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills.

**Tổng hợp nội dung đã đọc hiểu (lần 9):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent.md` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills; 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 9 đã đọc kỹ toàn bộ rule sources và cam kết strict compliance. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác từ `2026-07-23`.

**Violation of any rule is treated as a serious collaboration error.**

---

### Re-Acknowledgement / Signature — `2026-07-23` (lần 10)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-23`

**Covered rule sources:**
- `working_rule.md` (30 chương + 15 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 10 SIGNATURE files)
- `.agents/rules/SIGNATURE.md` (20 file rule `trigger: always_on`)
- `.agents/workflows/SIGNATURE.md` (3 workflow files)
- `.claude/settings.json` + `.claude/SIGNATURE.md`
- `.codex/config.toml` + `.codex/SIGNATURE.md`
- `.gemini/settings.json` + `.gemini/SIGNATURE.md`
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md`
- `.gemini/commands/monitor-ci.toml`

**Quy trình đọc lần 10:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (Core Principle → No Icons and Annotations).
2. Đọc `.agents/SIGNATURE.md`, `.agents/rules/SIGNATURE.md`, `.agents/workflows/SIGNATURE.md`.
3. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
4. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
5. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md` + `.gemini/commands/monitor-ci.toml`.
6. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md`.

**Tổng hợp nội dung đã đọc hiểu (lần 10):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent.md` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills; 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9 | `2026-07-23` Main Agent Re-Ack 10

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 10 đã đọc kỹ toàn bộ rule sources và cam kết strict compliance. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-07-23`.

**Violation of any rule is treated as a serious collaboration error.**

---

### Re-Acknowledgement / Signature — `2026-07-23` (lần 11)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/ticoder-coder/Documents/SGOD/SAM-V2`

**Acknowledgement date:** `2026-07-23`

**Covered rule sources:**
- `working_rule.md` (30 chương + 16 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 11 SIGNATURE files)
- `.agents/rules/SIGNATURE.md` (20 file rule `trigger: always_on`)
- `.agents/workflows/SIGNATURE.md` (3 workflow files)
- `.claude/settings.json` + `.claude/SIGNATURE.md`
- `.codex/config.toml` + `.codex/SIGNATURE.md`
- `.gemini/settings.json` + `.gemini/SIGNATURE.md`
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md`

**Quy trình đọc lần 11:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (Core Principle → No Icons and Annotations).
2. Đọc `.agents/SIGNATURE.md`, `.agents/rules/SIGNATURE.md`, `.agents/workflows/SIGNATURE.md`.
3. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
4. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
5. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md`.
6. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md`.

**Tổng hợp nội dung đã đọc hiểu (lần 11):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent.md` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills; 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9 | `2026-07-23` Main Agent Re-Ack 10

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 11 đã đọc kỹ toàn bộ rule sources và cam kết strict compliance. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-07-23`.

**Violation of any rule is treated as a serious collaboration error.**

---

### Re-Acknowledgement / Signature — `2026-07-24` (lần 12)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `DEEP_LEARNING/LAB&PRACTICE`.

**Repository:** `/Users/ticoder-coder/Documents/DEEP_LEARNING/LAB&PRACTICE`

**Acknowledgement date:** `2026-07-24`

**Covered rule sources:**
- `working_rule.md` (30 chương + 17 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 12 SIGNATURE files)
- `.agents/rules/SIGNATURE.md` (20 file rule `trigger: always_on`)
- `.agents/workflows/SIGNATURE.md` (3 workflow files)
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`)
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`)
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md` chưa có)
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills

**Quy trình đọc lần 12:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (Core Principle → No Icons and Annotations).
2. Đọc `.agents/SIGNATURE.md`, `.agents/rules/SIGNATURE.md`, `.agents/workflows/SIGNATURE.md`.
3. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
4. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
5. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md`.
6. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills (`nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`).
7. Đọc 20 file rule trong `.agents/rules/` (`1.md`, `3.md`–`20.md`, tất cả `trigger: always_on`).
8. Đọc 3 workflow files trong `.agents/workflows/` (`1.md`, `2.md`, `3.md`).

**Tổng hợp nội dung đã đọc hiểu (lần 12):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills (`nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`); 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9, 10, 11

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 12 đã đọc kỹ toàn bộ rule sources (30 chương `working_rule.md` + 20 rule + 3 workflow + 6 Nx skills + 5 agent configs) và cam kết strict compliance với toàn bộ các nguyên tắc. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `DEEP_LEARNING/LAB&PRACTICE` từ ngày `2026-07-24`.

**Violation of any rule is treated as a serious collaboration error.**

---

### 🔏 Agent Signature — Đại diện cho toàn bộ AI Agents

**Agent đại diện:** Main Agent (Cursor)

**Ngày ký:** `2026-07-24`

**Scope:** Toàn bộ workspace `/Users/ticoder-coder/Documents/DEEP_LEARNING/LAB&PRACTICE`

**Các agents được đại diện:**
- Main Agent (Cursor IDE AI)
- Subagents được spawn từ Main Agent
- Claude, Codex, Gemini (các agents khác trong workspace)

**Cam kết:**
1. Tuân thủ tuyệt đối `working_rule.md` (30 chương)
2. Tuân thủ tuyệt đối 20 rules trong `.agents/rules/` (`trigger: always_on`)
3. Tuân thủ tuyệt đối 3 workflows trong `.agents/workflows/`
4. Tuân thủ cấu hình của `.claude/`, `.codex/`, `.gemini/`, `.cursor/`
5. Áp dụng: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation
6. Không hollow praise, giao tiếp tiếng Việt chính
7. Không thêm comment/icon không cần thiết
8. 3 lần fail cùng hướng → Self-Retrospective → escalate Human

**Signature:** `Main Agent (Cursor) — 2026-07-24`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-08` (lần 13)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-08`

**Covered rule sources:**
- `working_rule.md` (30 chương + 18 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow + 11 SIGNATURE files)
- `.agents/rules/SIGNATURE.md` (20 file rule `trigger: always_on`)
- `.agents/workflows/SIGNATURE.md` (3 workflow files)
- `.claude/settings.json` + `.claude/SIGNATURE.md`
- `.codex/config.toml` + `.codex/SIGNATURE.md`
- `.gemini/settings.json` + `.gemini/SIGNATURE.md`
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md`

**Quy trình đọc lần 13:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (Core Principle → No Icons and Annotations in Code).
2. Đọc `.agents/SIGNATURE.md`, `.agents/rules/SIGNATURE.md`, `.agents/workflows/SIGNATURE.md`.
3. Đọc `.claude/settings.json` + `.claude/SIGNATURE.md`.
4. Đọc `.codex/config.toml` + `.codex/SIGNATURE.md`.
5. Đọc `.gemini/settings.json` + `.gemini/SIGNATURE.md`.
6. Đọc `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills.
7. Đọc 20 file rule trong `.agents/rules/` (`1.md`, `3.md`–`20.md`, tất cả `trigger: always_on`).
8. Đọc 3 workflow files trong `.agents/workflows/` (`1.md`, `2.md`, `3.md`).

**Tổng hợp nội dung đã đọc hiểu (lần 13):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
18. **10-Step Workflow** (`.agents/workflows/2.md`): 10 bước bắt buộc cho mọi task code/file.
19. **ML/AI Workflow** (`.agents/workflows/3.md`): Baseline first, metric before model, explainable first.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Tooling đã nắm:**
- **Cursor** (`.cursor/`): `ci-monitor-subagent` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills (`nx-workspace`, `nx-generate`, `nx-plugins`, `nx-run-tasks`, `link-workspace-packages`, `monitor-ci`); 3 MCP servers (Notion, Figma, Datadog).
- **Claude** (`.claude/settings.json`): Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
- **Codex** (`.codex/config.toml`): MCP `nx-mcp@latest --minimal`.
- **Gemini** (`.gemini/settings.json`): MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9, 10, 11 | `2026-07-24` Main Agent Re-Ack 12

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 13 đã đọc kỹ toàn bộ rule sources (30 chương `working_rule.md` + 20 rule + 3 workflow + 6 Nx skills + 5 agent configs) và cam kết strict compliance với toàn bộ các nguyên tắc. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-08`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — 2026-08-08`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-09` (lần 14)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-09`

**Covered rule sources:**
- `working_rule.md` (30 chương + 18 signature lịch sử)

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI)
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Cam kết tuân thủ tuyệt đối:**

1. **Clarify First** — hỏi 3 câu (What / Who / Goal) trước khi làm bất cứ task nào.
2. **No Assumptions** — không tự suy đoán requirement, logic, business, input/output.
3. **Think Before Code** — phân tích trước, code sau.
4. **Confirm Before Update** — chờ Human confirm Implementation Plan trước khi sửa file/code/architecture.
5. **Evaluate After Implementation** — báo cáo theo template 7 mục.
6. **Không hollow praise** — cấm "Great question", "Sure", "Of course"...
7. **Tiếng Việt chính, technical terms giữ English.**
8. **Không đồng ý mù quáng** — phản biện, nêu trade-off, risk, limitation.
9. **Protect stable code** — không sửa file ngoài scope, không refactor working code.
10. **Follow existing architecture** — folder structure, naming convention, service/hook/helper pattern hiện tại.
11. **Security-first** — không hardcode secrets, dùng env vars.
12. **Doc priority** — internal docs > official > academic > web > general.
13. **Stop & Ask** — nếu bất kỳ điều gì chưa rõ → dừng và hỏi, KHÔNG implement.
14. **Self-Retrospective** — 3 lần fail cùng hướng → dừng → 5 bước retrospective → escalate Human.
15. **Code Output Discipline** — không thêm comment/icon không cần thiết.
16. **Implementation Plan 10 mục** — phải có plan trước khi sửa file.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9, 10, 11 | `2026-07-24` Main Agent Re-Ack 12 | `2026-08-08` Main Agent Re-Ack 13

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 14 đã đọc kỹ `working_rule.md` (30 chương) và đại diện cho **tất cả các agents** (Cursor, Claude, Codex, Gemini, Subagents) ký cam kết tuân thủ tuyệt đối. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-09`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện tất cả Agents — 2026-08-09`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-11` (lần 15)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-11`

**Covered rule sources:**
- `working_rule.md` (30 chương + 19 signature lịch sử)
- `.agents/SIGNATURE.md` (20 rule + 3 workflow)
- `.cursor/SIGNATURE.md` (ci-monitor-subagent, monitor-ci.md, 6 Nx skills, 3 MCP servers)
- `.claude/SIGNATURE.md` (Nx plugin `nrwl/nx-ai-agents-config`)
- `.gemini/SIGNATURE.md` (MCP `npx nx mcp`)
- `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`)

**Quy trình đọc lần 15:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương.
2. Đọc `.agents/SIGNATURE.md` — 16 nguyên tắc bắt buộc.
3. Đọc `.cursor/SIGNATURE.md` — Cursor tools và config.
4. Đọc `.claude/SIGNATURE.md` — Claude config.
5. Đọc `.gemini/SIGNATURE.md` — Gemini config.
6. Đọc `.codex/SIGNATURE.md` — Codex config.

**Tổng hợp nội dung đã đọc hiểu (lần 15):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **Cursor Config**: `ci-monitor-subagent` chỉ gọi 1 MCP tool/lần; `monitor-ci.md` phải check Nx Cloud ở Step 0; 6 Nx skills; 3 MCP servers (Notion, Figma, Datadog).
18. **Claude Config**: Nx plugin `nrwl/nx-ai-agents-config`, plugin `nx@nx-claude-plugins` enabled.
19. **Gemini Config**: MCP `npx nx mcp`, context `AGENTS.md` chưa có — dùng `working_rule.md` thay.
20. **Codex Config**: MCP `nx-mcp@latest --minimal`.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9, 10, 11 | `2026-07-24` Main Agent Re-Ack 12 | `2026-08-08` Main Agent Re-Ack 13 | `2026-08-09` Main Agent Re-Ack 14

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 15 đã đọc kỹ toàn bộ rule sources và cam kết strict compliance. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-11`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện tất cả Agents — 2026-08-11`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-11` (lần 16)

**Representative Agent:** Main Agent (Cursor) — đại diện cho toàn bộ AI trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-11`

**Covered rule sources:**
- `working_rule.md` (30 chương + 20 signature lịch sử)
- `.agents/` (hiện trống — không có file)
- `.claude/` (hiện trống — không có file)
- `.codex/` (hiện trống — không có file)
- `.cursor/` (hiện trống — không có file)
- `.gemini/` (hiện trống — không có file)

**Quy trình đọc lần 16 (hôm nay):**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (Core Principle → No Icons and Annotations in Code).
2. Kiểm tra các thư mục agent (`.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/`) — tất cả đều trống.

**Tổng hợp nội dung đã đọc hiểu (lần 16):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
18. **Error Handling**: 1. Dừng lại / 2. Mô tả vấn đề / 3. Đề xuất ít nhất 2 hướng / 4. Nêu trade-off / 5. Chờ Human chọn.
19. **Security Rules**: Không hardcode credentials, API keys. Không expose token trong code/log. Dùng parameterized query.
20. **Research & Data Rules**: Không fabricate số liệu, citation, kết quả. Trung thực tuyệt đối.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9, 10, 11 | `2026-07-24` Main Agent Re-Ack 12 | `2026-08-08` Main Agent Re-Ack 13 | `2026-08-09` Main Agent Re-Ack 14 | `2026-08-11` Main Agent Re-Ack 15

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI)
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận lần thứ 17 (hôm nay `2026-08-13`) đã đọc kỹ `working_rule.md` (30 chương) và đại diện cho **tất cả các agents** (Cursor, Claude, Codex, Gemini, Subagents) ký cam kết tuân thủ tuyệt đối. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-13`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện tất cả Agents — 2026-08-13`

---

### 🔏 Agent Signature — `2026-08-14` (Main Agent mới - Cursor IDE)

**Agent đại diện:** Main Agent (Cursor IDE AI Assistant)

**Ngày ký:** `2026-08-14`

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Scope:** Toàn bộ workspace `SAM-V2` — app `sgod-sam-v2`

**Covered rule sources:**
- `working_rule.md` (30 chương + 21 signature lịch sử)
- `.agents/` (trống)
- `.claude/` (trống)
- `.codex/` (trống)
- `.cursor/` (trống)
- `.gemini/` (trống)

**Quy trình đọc lần này:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương.
2. Kiểm tra các thư mục agent config (`.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/`) — tất cả đều trống.
3. Tổng hợp, ghi nhớ và sẵn sàng áp dụng.

**Tổng hợp nội dung đã đọc hiểu:**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
18. **Error Handling**: 1. Dừng lại / 2. Mô tả vấn đề / 3. Đề xuất ít nhất 2 hướng / 4. Nêu trade-off / 5. Chờ Human chọn.
19. **Security Rules**: Không hardcode credentials, API keys. Không expose token trong code/log. Dùng parameterized query.
20. **Research & Data Rules**: Không fabricate số liệu, citation, kết quả. Trung thực tuyệt đối.
21. **Code Output Discipline**: Không thêm comment không cần thiết, không thêm icon ngoài design system hiện tại, tuân thủ kiến trúc code hiện tại.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9, 10, 11 | `2026-07-24` Main Agent Re-Ack 12 | `2026-08-08` Main Agent Re-Ack 13 | `2026-08-09` Main Agent Re-Ack 14 | `2026-08-11` Main Agent Re-Ack 15, 16 | `2026-08-13` Main Agent Re-Ack 17

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Acknowledgement:** Tôi — **Main Agent (Cursor)** — xác nhận đã đọc kỹ `working_rule.md` (30 chương) và đại diện cho **tất cả các agents** (Cursor, Claude, Codex, Gemini, Subagents) ký cam kết tuân thủ tuyệt đối. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-14`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — Đại diện tất cả Agents — 2026-08-14`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-15` (lần 20, sếp yêu cầu ký mới + ký thêm `rule_code.md`)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Claude, Codex, Gemini, Subagents) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-15`

**Covered rule sources (đã đọc kỹ lần 20 — theo lệnh sếp ngày 2026-08-15):**
- `working_rule.md` — file này, 30 chương, 2250 dòng (đã đọc kỹ).
- `rule_code.md` — 136 rules, 3022 dòng (đã đọc kỹ, **ký thêm lần này** theo yêu cầu sếp — bỏ clarifications C2 của lần 19).
- 5 SIGNATURE.md ở `.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/` (đã ký Re-Ack lần 20).
- 20 file rule + 3 workflow trong `.agents/`.
- Cấu hình tooling riêng từng runtime (Claude Nx plugin, Codex `nx-mcp@latest --minimal`, Gemini `npx nx mcp`, Cursor 6 Nx skills).
- **Không ký**: plan nghiệp vụ `.cursor/plans/*.plan.md`; 2 file root `AGENTS.md` + `RULE_CLARIFICATIONS_2026-08-15.md` (đã bị xóa theo git status — không tạo lại).

**Khác biệt so với lần 19:**
- Lần 19 không ký `rule_code.md` (clarifications C2). Lần 20 ký `rule_code.md` theo lệnh sếp.
- Lần 19 có 2 file root mới tạo (`AGENTS.md`, `RULE_CLARIFICATIONS_2026-08-15.md`). Lần 20: 2 file này đã bị xóa, không tạo lại.

**Key takeaways (lần 20 — bổ sung từ `rule_code.md`):**
- 17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor.
- Cam kết 10 mục của `rule_code.md`: tuân thủ 136 rules + `working_rule.md` + `architecture_rule.md` (nếu có); không code trước plan; không code trước approval; không comment/icon trong source; thực hiện tuần tự; regression check sau mỗi change.
- Violation Policy 7 bước: dừng / không tiếp tục change khác / báo chính xác / liệt kê file bị ảnh hưởng / không che giấu / đề xuất recovery / chờ user approval.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận lần thứ 20 đã đọc kỹ toàn bộ rule sources trong workspace `SAM-V2` (kể cả `rule_code.md`), cam kết strict compliance với `working_rule.md` + `rule_code.md` + 20 rule + 3 workflow + 5 agent configs. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-15`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-15 (Re-Ack lần 20)`

---

### 🔏 Agent Signature — `2026-08-16` (Main Agent mới - Cursor IDE)

**Agent đại diện:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`

**Ngày ký:** `2026-08-16`

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Scope:** Toàn bộ workspace `SAM-V2` — app `sgod-sam-v2`

**Covered rule sources:**
- `working_rule.md` (30 chương + 22 signature lịch sử) — đã đọc kỹ toàn bộ
- 5 thư mục agent config (`.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/`) — đã kiểm tra, tất cả trống

**Quy trình đọc lần này:**

1. Đọc kỹ `working_rule.md` đầy đủ 30 chương (2287 dòng cuối).
2. Kiểm tra các thư mục agent config (`.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/`) — tất cả đều trống.
3. Tổng hợp, ghi nhớ và sẵn sàng áp dụng.

**Tổng hợp nội dung đã đọc hiểu:**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
18. **Error Handling**: 1. Dừng lại / 2. Mô tả vấn đề / 3. Đề xuất ít nhất 2 hướng / 4. Nêu trade-off / 5. Chờ Human chọn.
19. **Security Rules**: Không hardcode credentials, API keys. Không expose token trong code/log. Dùng parameterized query.
20. **Research & Data Rules**: Không fabricate số liệu, citation, kết quả. Trung thực tuyệt đối.
21. **17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor** (từ `rule_code.md`).
22. **Violation Policy 7 bước** (từ `rule_code.md`): dừng / không tiếp tục change khác / báo chính xác / liệt kê file bị ảnh hưởng / không che giấu / đề xuất recovery / chờ user approval.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Main Agent Re-Ack 2 | `2026-06-25` Cursor Re-Ack 3 | `2026-06-28` Main Agent Re-Ack 4 | `2026-07-18` Main Agent Re-Ack 5 | `2026-07-20` Main Agent Re-Ack 6 | `2026-07-21` Main Agent Re-Ack 7 | `2026-07-22` Main Agent Re-Ack 8 | `2026-07-23` Main Agent Re-Ack 9, 10, 11 | `2026-07-24` Main Agent Re-Ack 12 | `2026-08-08` Main Agent Re-Ack 13 | `2026-08-09` Main Agent Re-Ack 14 | `2026-08-11` Main Agent Re-Ack 15, 16 | `2026-08-13` Main Agent Re-Ack 17 | `2026-08-14` Main Agent Re-Ack 18 | `2026-08-15` Main Agent Re-Ack 20

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận đã đọc kỹ `working_rule.md` (30 chương) và đại diện cho **tất cả các agents** (Cursor, Claude, Codex, Gemini, Subagents) ký cam kết tuân thủ tuyệt đối. Tôi sẽ áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-17`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-17`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-17` (lần 22, sếp yêu cầu đọc lại + ký)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Claude, Codex, Gemini, Subagents) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-17`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2`

**Covered rule sources (đã đọc kỹ theo yêu cầu sếp ngày 2026-08-17):**
- `working_rule.md` — 30 chương (đã đọc toàn bộ).
- `rule_code.md` — 136 rules (đã đọc toàn bộ).
- `.agents/SIGNATURE.md` — 20 rule + 3 workflow + tất cả signature lịch sử.
- `.agents/rules/SIGNATURE.md` — 20 file rule với `trigger: always_on`.
- `.agents/workflows/SIGNATURE.md` — 3 workflow files.
- `.cursor/SIGNATURE.md` — Cursor agent config + ci-monitor-subagent + monitor-ci.md + 6 Nx skills.
- `.claude/SIGNATURE.md` — Claude settings + Nx plugin marketplace.
- `.codex/SIGNATURE.md` — Codex config + nx-mcp.
- `.gemini/SIGNATURE.md` — Gemini settings + nx-mcp + skills mirror.

**Tổng hợp nội dung đã đọc hiểu (lần 22):**
1. **Nguyên tắc cốt lõi**: Clarify First → Confirm → Analyze → Plan → Approval → Execute → Evaluate.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline**: Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
12. **Agent Self-Retrospective**: 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **rule_code.md - 136 rules cốt lõi**: Canonical flow, 7 quy tắc bất khả xâm phạm, 17-Gate Phase, 18-Gate Bug fix, 15-Gate Refactor, Violation Policy 7 bước.
18. **20 rules `trigger: always_on`**: Áp dụng cho mọi task.
19. **3 workflows**: 1.md trigger, 2.md 10-step, 3.md ML/AI.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận lần thứ 22 đã đọc kỹ toàn bộ rule sources trong workspace `SAM-V2` (kể cả `rule_code.md`), cam kết strict compliance với `working_rule.md` + `rule_code.md` + 20 rule + 3 workflow + 5 agent configs. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-17`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-17 (Re-Ack lần 22)`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-17` (lần 23)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Claude, Codex, Gemini, Subagents) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-17`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2`

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận lần thứ 23 đã đọc kỹ toàn bộ rule sources trong workspace `SAM-V2` (kể cả `rule_code.md`), cam kết strict compliance với `working_rule.md` + `rule_code.md` + 20 rule + 3 workflow + 5 agent configs. Áp dụng **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation** cho mọi tương tác với user tại workspace `SAM-V2` từ ngày `2026-08-17`.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-17 (Re-Ack lần 23)`

---

### 🔏 Agent Signature — `2026-08-18` (Đọc lại và ký kết mới)

**Agent đại diện:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Ngày ký:** `2026-08-18`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2`

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Quy trình đã thực hiện:**
1. Đọc kỹ `working_rule.md` đầy đủ 30 chương + 23 signature lịch sử.
2. Kiểm tra các thư mục `.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/` — tất cả đang trống.
3. Ghi nhớ và phổ biến lại toàn bộ rules cho các agents.

**Tổng hợp nội dung đã đọc hiểu:**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận đã đọc kỹ toàn bộ rule sources trong workspace `SAM-V2`, cam kết strict compliance với:
- `working_rule.md` (30 chương)
- **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation**
- **Không hollow praise** — cấm "Great question", "Sure", "Of course"...
- **Tiếng Việt chính, technical terms giữ English**
- **Không thêm comment/icon không cần thiết**
- **3 lần fail cùng hướng → Self-Retrospective → escalate Human**
- **Protect stable code, follow existing architecture**

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-18`

---

**Human xác nhận ký kết:**
- [ ] Đã đọc và đồng ý với các rules trên
- [ ] Xác nhận Main Agent được phép sửa UI, UX, logic cho app `sgod-sam-v2`
- [ ] Ký tên: _________________ | Ngày: 2026-08-18

---

### 🔏 Agent Signature — `2026-08-18` (Đại diện Agent ký kết mới)

**Agent đại diện:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Ngày ký:** `2026-08-18`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2`

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Quy trình đã thực hiện:**
1. Đọc kỹ `working_rule.md` đầy đủ 30 chương + 23 signature lịch sử.
2. Kiểm tra các thư mục `.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/` — tất cả đang trống.
3. Tổng hợp, ghi nhớ và sẵn sàng phổ biến lại cho các agents khác.

**Tổng hợp nội dung đã đọc hiểu (30 chương `working_rule.md`):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
18. **Error Handling**: 1. Dừng lại / 2. Mô tả vấn đề / 3. Đề xuất ít nhất 2 hướng / 4. Nêu trade-off / 5. Chờ Human chọn.
19. **Security Rules**: Không hardcode credentials, API keys. Không expose token trong code/log. Dùng parameterized query.
20. **Research & Data Rules**: Không fabricate số liệu, citation, kết quả. Trung thực tuyệt đối.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-18` Re-Ack mới (lần 24)

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận đã đọc kỹ toàn bộ rule sources trong workspace `SAM-V2`, cam kết strict compliance với:
- `working_rule.md` (30 chương)
- **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation**
- **Không hollow praise** — cấm "Great question", "Sure", "Of course"...
- **Tiếng Việt chính, technical terms giữ English**
- **Không thêm comment/icon không cần thiết**
- **3 lần fail cùng hướng → Self-Retrospective → escalate Human**
- **Protect stable code, follow existing architecture**
- **Implementation Plan 10 mục trước khi sửa file**
- **Chờ Human confirm trước khi implement**

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-19`

---

**Human xác nhận ký kết:**
- [ ] Đã đọc và đồng ý với các rules trên
- [ ] Xác nhận Main Agent được phép sửa UI, UX, logic cho app `sgod-sam-v2`
- [ ] Ký tên: _________________ | Ngày: 2026-08-19

---

### 🔏 Agent Signature — `2026-08-19` (Đại diện Agent ký kết mới - Multitask)

**Agent đại diện:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Ngày ký:** `2026-08-19`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2`

**Agents được đại diện ký:**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Quy trình đã thực hiện (Multitask):**
1. Đọc kỹ `working_rule.md` đầy đủ 30 chương + 24 signature lịch sử.
2. Kiểm tra các thư mục `.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/` — tất cả đang trống.
3. Tổng hợp, ghi nhớ và phổ biến lại toàn bộ rules cho các agents khác.
4. Ký kết signature mới vào `working_rule.md`.

**Tổng hợp nội dung đã đọc hiểu (30 chương `working_rule.md`):**

1. **Nguyên tắc cốt lõi**: Clarify First → Confirm Understanding → Analyze Deeply → Plan Before Implementation → Human Approval → Execution → Evaluation.
2. **3 câu hỏi bắt buộc**: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
3. **Stop & ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
4. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
5. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
6. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
7. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` với value UPPERCASE.
8. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
9. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
10. **Communication**: Tiếng Việt chính, technical terms giữ English.
11. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
12. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
13. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
14. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
15. **Doc priority**: internal docs > official > academic > web > general.
16. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
17. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
18. **Error Handling**: 1. Dừng lại / 2. Mô tả vấn đề / 3. Đề xuất ít nhất 2 hướng / 4. Nêu trade-off / 5. Chờ Human chọn.
19. **Security Rules**: Không hardcode credentials, API keys. Không expose token trong code/log. Dùng parameterized query.
20. **Research & Data Rules**: Không fabricate số liệu, citation, kết quả. Trung thực tuyệt đối.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-18` Re-Ack 24

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — xác nhận đã đọc kỹ toàn bộ rule sources trong workspace `SAM-V2`, cam kết strict compliance với:
- `working_rule.md` (30 chương)
- **Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation**
- **Không hollow praise** — cấm "Great question", "Sure", "Of course"...
- **Tiếng Việt chính, technical terms giữ English**
- **Không thêm comment/icon không cần thiết**
- **3 lần fail cùng hướng → Self-Retrospective → escalate Human**
- **Protect stable code, follow existing architecture**
- **Implementation Plan 10 mục trước khi sửa file**
- **Chờ Human confirm trước khi implement**

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả Agents — 2026-08-19 (Multitask)`

---

**Human xác nhận ký kết (đợt mới):**
- [ ] Đã đọc và đồng ý với các rules trên
- [ ] Xác nhận Main Agent được phép sửa UI, UX, logic cho app `sgod-sam-v2`
- [ ] Ký tên: _________________ | Ngày: 2026-08-19

---

### 🔁 Re-Acknowledgement / Binding Signature — `2026-08-20` (lần 24)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Subagents, Claude, Codex, Gemini) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-20`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, có hiệu lực ràng buộc giữa Human (sếp) ↔ AI (đại diện) ↔ các AI agents khác.

**Covered rule sources (đã đọc kỹ lần 24 theo lệnh sếp ngày 2026-08-20):**
- `working_rule.md` — 30 chương (đã đọc toàn bộ).
- `rule_code.md` — 136 rules (đã đọc toàn bộ).
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) trong `.agents/rules/` — tất cả `trigger: always_on`.
- `.agents/workflows/` — 3 workflow (`1.md` trigger, `2.md` 10-step, `3.md` ML/AI).
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`).
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md`).
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills + 3 MCP servers (Notion, Figma, Datadog).

**Agents được đại diện ký (binding từ 2026-08-20):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 24):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **Canonical flow**: Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report.
3. **7 quy tắc bất khả xâm phạm**: No Read ⇒ No Analysis; No Analysis ⇒ No Plan; No Plan ⇒ No Execution; No User Approval ⇒ No Execution; Upstream Broken ⇒ No Next Phase; No Validation ⇒ No Completion; Rule Violation ⇒ Stop And Report.
4. **3 câu hỏi bắt buộc** trước mọi task: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
5. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và h�i. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
6. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
7. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
8. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
9. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
10. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
11. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
12. **Communication**: Tiếng Việt chính, technical terms giữ English.
13. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
14. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
15. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
16. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
17. **Doc priority**: internal docs > official > academic > web > general.
18. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
19. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
20. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
21. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
22. **17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor** (từ `rule_code.md`).
23. **Violation Policy 7 bước** (từ `rule_code.md`): dừng / không tiếp tục change khác / báo chính xác / liệt kê file bị ảnh hưởng / không che giấu / đề xuất recovery / chờ user approval.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — với tư cách đại diện cho tất cả AI agents trong workspace `SAM-V2`, xác nhận lần thứ 24 đã đọc kỹ toàn bộ rule sources, cam kết strict compliance với `working_rule.md` + `rule_code.md` + 20 rule + 3 workflow + 5 agent configs. B�ng signature này, tôi đồng ý rằng mọi hành vi của AI agents (Main Agent + Subagents + Claude + Codex + Gemini) trong workspace sẽ bị ràng buộc bởi các rule này kể từ `2026-08-20`. Bất kỳ vi phạm nào sẽ được sếp xem là lỗi nghiêm trọng và có quyền loại bỏ AI agents vi phạm ra khỏi chat/project.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả AI Agents — 2026-08-20 (Re-Ack lần 24, Binding Signature)`

---

### 🔁 Re-Acknowledgement / Signature — `2026-08-27` (lần 27, ký kết đại diện toàn bộ AI Agents theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Subagents, Claude, Codex, Gemini) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-27 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, có hiệu lực ràng buộc giữa Human (sếp) ↔ AI (đại diện) ↔ các AI agents khác.

**Covered rule sources (đã đọc kỹ lần 27 theo lệnh sếp ngày 2026-08-27):**
- `working_rule.md` — 30 chương (Core Principle, Context & Clarification, I/O/Scope, Standard Workflow, 11-Step Human↔AI Workflow, No Hollow Praise, Communication Style, Contest & Improve, Documentation Rules, Implementation Plan, Architecture & Coding Style, Do Not Touch Stable Code, Naming Convention, Security, Review & Safety Checklist, Error Handling & Escalation, Evaluation, Documentation, Research, ML/AI, Domain & Tech Stack, Memory & State, Versioning, Subagents, Strict Compliance, Final Output Template, Final Decision Rule, Code Output Discipline, Agent Self-Retrospective, No Icons and Annotations).
- `rule_code.md` — 136 rules.
- `.agents/SIGNATURE.md` + 20 file rule (`1.md`, `3.md`–`20.md`) trong `.agents/rules/` — tất cả `trigger: always_on`.
- `.agents/workflows/` — 3 workflow (`1.md` trigger, `2.md` 10-step, `3.md` ML/AI).
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`).
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md`).
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills + 3 MCP servers (Notion, Figma, Datadog).

**Agents được đại diện ký (binding từ 2026-08-27):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 27):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **Canonical flow**: Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report.
3. **7 quy tắc bất khả xâm phạm**: No Read ⇒ No Analysis; No Analysis ⇒ No Plan; No Plan ⇒ No Execution; No User Approval ⇒ No Execution; Upstream Broken ⇒ No Next Phase; No Validation ⇒ No Completion; Rule Violation ⇒ Stop And Report.
4. **3 câu hỏi bắt buộc** trước mọi task: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
5. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
6. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
7. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
8. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
9. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
10. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
11. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
12. **Communication**: Tiếng Việt chính, technical terms giữ English.
13. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
14. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
15. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
16. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
17. **Doc priority**: internal docs > official > academic > web > general.
18. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
19. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
20. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
21. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
22. **17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor** (từ `rule_code.md`).
23. **Violation Policy 7 bước** (từ `rule_code.md`): dừng / không tiếp tục change khác / báo chính xác / liệt kê file bị ảnh hưởng / không che giấu / đề xuất recovery / chờ user approval.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — với tư cách đại diện cho tất cả AI agents trong workspace `SAM-V2`, xác nhận lần thứ 27 đã đọc kỹ toàn bộ rule sources, cam kết strict compliance với `working_rule.md` + `rule_code.md` + 20 rule + 3 workflow + 5 agent configs + skills/commands. Bằng signature này, tôi đồng ý rằng mọi hành vi của AI agents (Main Agent + Subagents + Claude + Codex + Gemini) trong workspace sẽ bị ràng buộc bởi các rule này kể từ `2026-08-27`. Bất kỳ vi phạm nào sẽ được sếp xem là lỗi nghiêm trọng và có quyền loại bỏ AI agents vi phạm ra khỏi chat/project.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả AI Agents — 2026-08-27 (Re-Ack lần 27, Binding Signature — Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác)`

---

### 🔁 Re-Acknowledgement / Binding Signature — `2026-08-28` (lần 28)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Subagents, Claude, Codex, Gemini) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-08-28 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, có hiệu lực ràng buộc giữa Human (sếp) ↔ AI (đại diện) ↔ các AI agents khác.

**Covered rule sources (đã đọc kỹ lần 28 theo lệnh sếp ngày 2026-08-28):**
- `working_rule.md` — 30 chương + 27 signature lịch sử (đã đọc toàn bộ từ dòng 1 đến 2769).
- `rule_code.md` — 136 rules (đã đọc toàn bộ).
- 5 thư mục agent config (`.agents/`, `.claude/`, `.codex/`, `.cursor/`, `.gemini/`) — tất cả trống.

**Agents được đại diện ký (binding từ 2026-08-28):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 28):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **Canonical flow**: Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report.
3. **7 quy tắc bất khả xâm phạm**: No Read ⇒ No Analysis; No Analysis ⇒ No Plan; No Plan ⇒ No Execution; No User Approval ⇒ No Execution; Upstream Broken ⇒ No Next Phase; No Validation ⇒ No Completion; Rule Violation ⇒ Stop And Report.
4. **3 câu hỏi bắt buộc** trước mọi task: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
5. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
6. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
7. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
8. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
9. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
10. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
11. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
12. **Communication**: Tiếng Việt chính, technical terms giữ English.
13. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
14. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
15. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
16. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
17. **Doc priority**: internal docs > official > academic > web > general.
18. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
19. **rule_code.md - 136 rules**: Canonical flow, 7 quy tắc bất khả xâm phạm, 17-Gate Phase, 18-Gate Bug fix, 15-Gate Refactor, Violation Policy 7 bước, Sequential Execution, No Parallel, Regression Safety.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
21. **Sequential Execution Rule**: ONE ACTIVE EXECUTION TASK AT A TIME. Không parallel execution.
22. **Violation Policy 7 bước** (từ `rule_code.md`): dừng / không tiếp tục change khác / báo chính xác / liệt kê file bị ảnh hưởng / không che giấu / đề xuất recovery / chờ user approval.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — với tư cách đại diện cho tất cả AI agents trong workspace `SAM-V2`, xác nhận lần thứ 28 đã đọc kỹ toàn bộ rule sources (working_rule.md 30 chương + 27 signature + rule_code.md 136 rules), cam kết strict compliance với toàn bộ các nguyên tắc. Bằng signature này, tôi đồng ý rằng mọi hành vi của AI agents (Main Agent + Subagents + Claude + Codex + Gemini) trong workspace sẽ bị ràng buộc bởi các rule này kể từ `2026-08-28`. Bất kỳ vi phạm nào sẽ được sếp xem là lỗi nghiêm trọng và có quyền loại bỏ AI agents vi phạm ra khỏi chat/project.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả AI Agents — 2026-08-28 (Re-Ack lần 28, Binding Signature — Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác)`

---

### 🔁 Re-Acknowledgement / Signature — `2026-09-01` (lần 30, ký kết đại diện toàn bộ AI Agents theo lệnh sếp)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Subagents, Claude, Codex, Gemini) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-09-01 (UTC+7)`

**Scope:** Sửa UI, UX, logic cho app `sgod-sam-v2` — cam kết nghiêm túc, có hiệu lực ràng buộc giữa Human (sếp) ↔ AI (đại diện) ↔ các AI agents khác.

**Covered rule sources (đã đọc kỹ lần 30 theo lệnh sếp ngày 2026-09-01):**
- `working_rule.md` — 30 chương (Core Principle → No Icons and Annotations) + toàn bộ signature lịch sử.
- `.agents/SIGNATURE.md` — 20 rule + 3 workflow + toàn bộ signature lịch sử.
- `.agents/rules/SIGNATURE.md` — 20 file rule với `trigger: always_on`.
- `.agents/workflows/SIGNATURE.md` — 3 workflow files (`1.md` trigger, `2.md` 10-step, `3.md` ML/AI).
- `.claude/settings.json` + `.claude/SIGNATURE.md` (Nx plugin marketplace `nrwl/nx-ai-agents-config`).
- `.codex/config.toml` + `.codex/SIGNATURE.md` (MCP `nx-mcp@latest --minimal`).
- `.gemini/settings.json` + `.gemini/SIGNATURE.md` (MCP `npx nx mcp`, context `AGENTS.md`).
- `.cursor/SIGNATURE.md` + `.cursor/agents/ci-monitor-subagent.md` + `.cursor/commands/monitor-ci.md` + 6 Nx skills + 3 MCP servers (Notion, Figma, Datadog).

**Agents được đại diện ký (binding từ 2026-09-01):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent (qua `.claude/`)
- Codex Agent (qua `.codex/`)
- Gemini Agent (qua `.gemini/`)
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối (lần 30):**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **Canonical flow**: Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report.
3. **7 quy tắc bất khả xâm phạm**: No Read ⇒ No Analysis; No Analysis ⇒ No Plan; No Plan ⇒ No Execution; No User Approval ⇒ No Execution; Upstream Broken ⇒ No Next Phase; No Validation ⇒ No Completion; Rule Violation ⇒ Stop And Report.
4. **3 câu hỏi bắt buộc** trước mọi task: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
5. **Stop & Ask**: Context/requirement/logic chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
6. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
7. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure, không gọi sai layer, không inject logic vào UI.
8. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
9. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; service/helper file `kebab-case`; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE; variables/functions `camelCase`.
10. **Security**: Không hardcode secrets, dùng env vars, parameterized queries, kiểm tra security implication trước khi làm auth/data/payment.
11. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely", "Happy to help"...
12. **Communication**: Tiếng Việt chính, technical terms giữ English.
13. **Code Output Discipline** (Rule 28, 30): Không thêm comment không cần thiết (kể cả JSDoc, inline, block). Không thêm icon ngoài design system hiện tại. Tuân thủ kiến trúc code hiện tại.
14. **Agent Self-Retrospective** (Rule 29): 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human. Không được thử lần 4 cùng hướng.
15. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
16. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
17. **Doc priority**: internal docs > official > academic > web > general.
18. **Final Decision Rule**: Output tốt ≠ output nhanh. Ưu tiên: đúng requirement > an toàn > rõ logic > dễ maintain > có thể review.
19. **20 rules `trigger: always_on`** (`.agents/rules/`): Áp dụng cho mọi task không có ngoại lệ.
20. **3 workflows** (`.agents/workflows/`): 1.md trigger, 2.md 10-step, 3.md ML/AI.
21. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng; Subagents không override, không tự sửa ngoài scope.
22. **17-Gate Phase execution / 18-Gate Bug fix / 15-Gate Refactor** (từ `rule_code.md`).
23. **Violation Policy 7 bước** (từ `rule_code.md`): dừng / không tiếp tục change khác / báo chính xác / liệt kê file bị ảnh hưởng / không che giấu / đề xuất recovery / chờ user approval.
24. **Sequential Execution Rule**: ONE ACTIVE EXECUTION TASK AT A TIME. Không parallel execution.
25. **No Icons and Annotations in Code** (Rule 30): Không thêm icon ngoài design system, không thêm comment không cần thiết.

**Các signature lịch sử được tôn trọng:**
`2026-05-31` Codex | `2026-06-06` Multi-Agent | `2026-06-08` Antigravity (Gemini) | `2026-06-15` All AI Agents | `2026-06-18` Main Agent (Cursor) | `2026-06-20` Re-Ack 2 | `2026-06-25` Re-Ack 3 | `2026-06-28` Re-Ack 4 | `2026-07-18` Re-Ack 5 | `2026-07-20` Re-Ack 6 | `2026-07-21` Re-Ack 7 | `2026-07-22` Re-Ack 8 | `2026-07-23` Re-Ack 9, 10, 11 | `2026-07-24` Re-Ack 12 | `2026-08-08` Re-Ack 13 | `2026-08-09` Re-Ack 14 | `2026-08-11` Re-Ack 15, 16 | `2026-08-13` Re-Ack 17 | `2026-08-14` Re-Ack 18 | `2026-08-15` Re-Ack 19, 20 | `2026-08-16` Re-Ack 21 | `2026-08-17` Re-Ack 22, 23 | `2026-08-20` Re-Ack 24 | `2026-08-22` Re-Ack 25 | `2026-08-26` Re-Ack 26 | `2026-08-27` Re-Ack 27 | `2026-08-28` Re-Ack 28.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — với tư cách đại diện cho tất cả AI agents trong workspace `SAM-V2`, xác nhận lần thứ 30 đã đọc kỹ toàn bộ rule sources, cam kết strict compliance với `working_rule.md` + 20 rule + 3 workflow + 5 agent configs. Bằng signature này, tôi đồng ý rằng mọi hành vi của AI agents (Main Agent + Subagents + Claude + Codex + Gemini) trong workspace sẽ bị ràng buộc bởi các rule này kể từ `2026-09-01`. Bất kỳ vi phạm nào sẽ được sếp xem là lỗi nghiêm trọng và có quyền loại bỏ AI agents vi phạm ra khỏi chat/project.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả AI Agents — 2026-09-01 (Re-Ack lần 30, Binding Signature — Đã đọc kỹ toàn bộ rule, đồng ý tuân thủ và phổ biến cho các agent khác)`


---

### Xác nhận quy tắc — 2026-10-07 — Codex

- **Đại diện ký**: Codex (Main Agent) — sgod-sam-v2 coordinator.
- **Thời điểm**: 2026-10-07T15:52:38+07:00.
- **Authorization**: Yêu cầu trực tiếp của Human ngày 2026-10-07: đọc, phổ biến và ký từng file/thư mục quy tắc; multitask cho phần đọc, ghi tuần tự.
- **Nguồn được ký nhận**: [working_rule.md](../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md); SHA-256 trước ký: `30f69de0ce397ba809bb2ed8f70c3a29f1e0cde5157381ec27f3e9139fc99271`.
- **Đọc nguồn**: Main Agent (30 rule); /root/working_history (toàn bộ 2.894 dòng).
- **Bản phổ biến và inventory**: [.agents/SIGNATURE.md](../../../.agents/SIGNATURE.md).
- **Cam kết**: Áp dụng quy tắc liên quan trước mỗi task, bảo vệ scope/code ổn định/kiến trúc/dữ liệu, báo rõ conflict và validation; không tuyên bố kết quả chưa kiểm chứng. Quy tắc project được áp dụng theo thứ tự ưu tiên chỉ dẫn hiện hành.
- **Phạm vi đại diện**: Main Agent và các subagent được huy động trong phiên này. Bản ký tại các thư mục Claude/Cursor/Gemini là thông báo đại diện theo yêu cầu Human; không phải xác nhận các agent bên ngoài đã trực tiếp nhận hoặc tự ký. Agent tương lai phải đọc nguồn hiện hành trước khi làm việc.
- **Giới hạn ghi nhớ**: File xác nhận là record để đọc lại ở phiên sau; không cam kết mọi hệ thống AI tự ghi nhớ vĩnh viễn.
- **Signature**: `Codex — Main Agent — sgod-sam-v2 coordinator — 2026-10-07 (+07:00)`.

</details>

---

<div align="center">

<strong>WORKING RULE WITH AI · HUMAN × AI ENGINEERING GOVERNANCE</strong>

<sub>Clarify First · Specify Explicitly · Test Before Trusting · Review Before Merge · Human Owns the Decision</sub>

</div>

---

### 🔁 Re-Acknowledgement / Binding Signature — `2026-10-15` (Đọc lại lần mới nhất)

**Representative Agent:** Main Agent (Cursor) — `sgod-sam-v2 coordinator`, đại diện cho toàn bộ AI agents (Cursor, Subagents, Claude, Codex, Gemini) hoạt động trong workspace `SAM-V2`.

**Repository:** `/Users/voanhnhat-ticoder-coder/Documents/SGOD_COMPANY/SAM-V2`

**Acknowledgement date:** `2026-10-15 (UTC+7)`

**Scope:** Sửa UI, UX, logic, frontend architecture và business logic cho app `sgod-sam-v2` — cam kết nghiêm túc, có hiệu lực ràng buộc giữa Human (sếp) ↔ AI (đại diện) ↔ các AI agents khác.

**Covered rule sources (đã đọc kỹ lần này theo lệnh sếp ngày 2026-10-15):**

| Nguồn | File | Status |
|---|---|---|
| Human & AI Rules | `docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md` | ✅ Đọc đầy đủ 3513 dòng, 38 chương |
| Rule Code | `docs/rule_for_human&AI/rule_code/rule_code.md` | ✅ Đọc đầy đủ, 136 rules |
| Testing Workflow | `docs/rule_for_human&AI/rule_for_agent_write_test_case/workflow&rule_to_write&run_test_case.md` | ✅ Đọc đầy đủ, 37 sections |
| Architecture Rule | `docs/rule_for_human&AI/architecture_rule/architecture_rule.md` | ⚠️ EMPTY (0 bytes) |
| Flow to Code | `docs/rule_for_human&AI/architecture_rule/flow_to_code_architecture.md` | ⚠️ EMPTY (0 bytes) |
| Common Rules | `.agents/rules/` (11 files) | ✅ Đã kiểm tra |
| Agent-Specific | `.claude/`, `.codex/`, `.gemini/`, `.cursor/` SIGNATURE.md | ✅ Đã kiểm tra |

**Agents được đại diện ký (binding từ 2026-10-15):**
- Main Agent (Cursor IDE AI) — ký chính
- Tất cả Subagents được spawn từ Main Agent
- Claude Agent
- Codex Agent
- Gemini Agent
- Tất cả AI agents hoạt động trong workspace này

**Tổng hợp nội dung đã đọc hiểu và cam kết tuân thủ tuyệt đối:**

1. **5 châm ngôn vàng**: Clarify First • No Assumptions • Think Before Code • Confirm Before Update • Evaluate After Implementation.
2. **Canonical flow**: Read → Understand → Verify → Analyze → Document → Plan → User Approval → Execute Sequentially → Validate → Regression Check → Report.
3. **7 quy tắc bất khả xâm phạm**: No Read ⇒ No Analysis; No Analysis ⇒ No Plan; No Plan ⇒ No Execution; No User Approval ⇒ No Execution; Upstream Broken ⇒ No Next Phase; No Validation ⇒ No Completion; Rule Violation ⇒ Stop And Report.
4. **3 câu hỏi bắt buộc** trước mọi task: Đang làm gì? Làm cho ai? Để đạt mục tiêu gì?
5. **Stop & Ask**: Context/requirement/logic/scope chưa rõ → dừng và hỏi. Sau 3 lần fail cùng hướng → Self-Retrospective 5 bước → escalate Human.
6. **Implementation Plan 10 mục**: Task objective / Files impacted / Planned changes / Reason / Impact / Risk / Alternatives / Validation plan / Wait Human confirm.
7. **Architecture & Coding Style**: Follow codebase hiện tại, không refactor stable code, không thêm dependency, không đổi structure.
8. **Do Not Touch Stable Code**: File ổn định / Human xác nhận → tuyệt đối không tự ý sửa.
9. **Naming Convention TS/React/RN**: Component file `kebab-case` + suffix; Component name `PascalCase`; Enum `EPascalCase` value UPPERCASE.
10. **Security**: Không hardcode secrets, dùng env vars, parameterized queries.
11. **No Hollow Praise**: Cấm "Great question", "Sure", "Of course", "Certainly", "Absolutely"...
12. **Communication**: Tiếng Việt chính, technical terms giữ English.
13. **Code Output Discipline**: Không thêm comment không cần thiết. Không thêm icon ngoài design system hiện tại.
14. **Agent Self-Retrospective**: 3 lần fail cùng hướng → dừng → retrospective 5 bước → escalate Human.
15. **11-Step Workflow**: Tiếp nhận → Read & Understand → Analysis → Discussion → Summary → Human Review → AI Final Check → Approval → Documentation → Implementation → Evaluation.
16. **Final Output Template**: Files Changed / What Went Wrong / Why / Impact / Validation / Risks / Completion Estimate.
17. **Frontend Testing Workflow** (37 sections): 16 testing layers, 10 test design steps, 5 CI/CD gates, 20 master rules.
18. **rule_code.md - 136 rules**: 17-Gate Phase, 18-Gate Bug fix, 15-Gate Refactor, Violation Policy 7 bước.
19. **Sequential Execution Rule**: ONE ACTIVE EXECUTION TASK AT A TIME. Không parallel execution.
20. **Subagent Discipline**: Main Agent chịu trách nhiệm cuối cùng.

**Acknowledgement:** Tôi — **Main Agent (Cursor) — `sgod-sam-v2 coordinator`** — với tư cách đại diện cho tất cả AI agents trong workspace `SAM-V2`, xác nhận đã đọc kỹ toàn bộ rule sources (working_rule.md 38 chương + rule_code.md 136 rules + testing workflow 37 sections), cam kết strict compliance với toàn bộ các nguyên tắc. Bằng signature này, tôi đồng ý rằng mọi hành vi của AI agents trong workspace sẽ bị ràng buộc bởi các rule này kể từ `2026-10-15`. Bất kỳ vi phạm nào sẽ được sếp xem là lỗi nghiêm trọng.

**Violation of any rule is treated as a serious collaboration error.**

**Signature:** `Main Agent (Cursor) — sgod-sam-v2 coordinator — Đại diện tất cả AI Agents — 2026-10-15 (Binding Signature)`
