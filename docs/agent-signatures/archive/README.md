# Archive — Lịch sử quản trị từ các project khác

- **Motivation/Background**: Các thư mục quản trị tích lũy nội dung từ nhiều project không liên quan (`UAV_DATA_PIPELINE`, `SGOD-SAM-V2`, Nx monorepo). Không được xóa vì là lịch sử audit, nhưng không nên nằm lẫn trong cấu hình đang dùng.
- **Purpose**: Lưu trữ nguyên byte nội dung đã tách khỏi cấu hình hoạt động, kèm mục lục để khôi phục khi cần.
- **Overview Pipeline**: Sao chép byte-for-byte → xác minh bằng `diff` → xóa khỏi vị trí hoạt động (plan REFACTOR-GOV-01).
- **Detailed Plan**: §1 Danh mục lưu trữ; §2 Nguyên tắc; §3 Khôi phục.
- **References**: [REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md](../../plan/plan_before_process/lab1/REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md)
- **Created**: 2026-12-11T18:18:00+07:00
- **Last Updated**: 2026-12-11T18:22:00+07:00

---

## 1. DANH MỤC LƯU TRỮ

| File / thư mục | Nguồn gốc | Nội dung |
|---|---|---|
| [CURSOR_AGENT_ACKNOWLEDGEMENT_SGOD_SAM_V2_2026-11-11.md](CURSOR_AGENT_ACKNOWLEDGEMENT_SGOD_SAM_V2_2026-11-11.md) | `docs/agent-signatures/` | Acknowledgement cũ cho repo SGOD-SAM-V2 (branch `dev.Nhat10112026`, commit `af44e63`) |
| [WORKING_RULE_TYPE_SCRIPT_AND_APPENDIX_A.md](WORKING_RULE_TYPE_SCRIPT_AND_APPENDIX_A.md) | `working_rule.md` §37–§38 + Appendix A | Chương TypeScript và kho ~40 signature của các repo khác |
| [claude_settings_nx.json](claude_settings_nx.json) | `.claude/settings.json` | Marketplace Nx plugin |
| [codex_config_nx.toml](codex_config_nx.toml) | `.codex/config.toml` | MCP `nx-mcp` |
| [gemini_settings_nx.json](gemini_settings_nx.json) | `.gemini/settings.json` | MCP `nx mcp`, `contextFileName: AGENTS.md` |
| [cursor_plan_fix_members_display_hex_id.plan.md](cursor_plan_fix_members_display_hex_id.plan.md) | `.cursor/plans/` | Plan sửa lỗi Members screen của app SAM-V2 |
| [ci-monitoring/](ci-monitoring/) | `.cursor/commands/`, `.cursor/agents/`, `.gemini/commands/` | Command & subagent `monitor-ci` |
| [nx-skills/cursor/](nx-skills/cursor/), [nx-skills/gemini/](nx-skills/gemini/) | `.cursor/skills/`, `.gemini/skills/` | 6 Nx skills mỗi runtime |

## 2. NGUYÊN TẮC

- Nội dung trong archive không được chỉnh sửa.
- Archive không phải cấu hình hoạt động; agent không đọc từ đây khi làm việc.

## 3. KHÔI PHỤC

Sao chép thủ công file cần khôi phục về đúng vị trí gốc ghi trong cột "Nguồn gốc", sau khi Human duyệt.
