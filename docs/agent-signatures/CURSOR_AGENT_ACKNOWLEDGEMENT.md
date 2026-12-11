# Cursor AI Agent — Rules Acknowledgement

- **Motivation/Background**: Mỗi project cần một record xác nhận rằng agent đã đọc bộ quản trị hiện hành trước khi làm việc, tách biệt với các record lịch sử của project khác.
- **Purpose**: Ghi nhận phạm vi rule đã đọc và cam kết tuân thủ cho `TOTAL_LAB-PARACTICE_TIME_SERIES`.
- **Overview Pipeline**: Đọc rule sources hiện hành → xác nhận phạm vi đọc → cam kết.
- **Detailed Plan**: Rule Sources, Reading Coverage, Compliance Commitment, Limitations, Signature.
- **References**: [working_rule.md](../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md), [rule_code.md](../rule_for_human&AI/rule_code/rule_code.md), [architecture_rule.md](../rule_for_human&AI/architecture_rule/architecture_rule.md), [archive/](archive/README.md)
- **Created**: 2026-12-11T18:22:00+07:00
- **Last Updated**: 2026-12-11T18:22:00+07:00

---

**Agent:** Cursor AI Agent (Main Agent)

**Repository:** `TOTAL_LAB-PARACTICE_TIME_SERIES`

**Branch:** `lab1.v3`

**Acknowledgement Date:** `2026-12-11T18:22:00+07:00`

**Rule Sources Reviewed:**
- [working_rule.md](../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md) (fully read; §37–§38 + Appendix A archived)
- [rule_code.md](../rule_for_human&AI/rule_code/rule_code.md) (fully read — 136 rules)
- [architecture_rule.md](../rule_for_human&AI/architecture_rule/architecture_rule.md) (fully read — rewritten for this project)
- [flow_to_code_architecture.md](../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md) (fully read)
- `.agents/rules/` (9 rule files) and `.agents/templates/` (10 templates)
- `.agents/SIGNATURE.md`, `.claude/SIGNATURE.md`, `.codex/SIGNATURE.md`, `.cursor/SIGNATURE.md`, `.gemini/SIGNATURE.md`

**Reading Coverage:**
- `FULL` for all rule sources present on disk.

**Compliance Commitment:**

I acknowledge that I have reviewed the rule sources listed above and will follow their applicable instructions during authorized work. I will preserve project architecture, respect code ownership, avoid unsupported assumptions, protect stable code, and report verification results accurately.

Execution mode discipline:
- Never transition autonomously from `READ ONLY` or `PLAN ONLY` to `IMPLEMENTATION AUTHORIZED`.
- Always obtain explicit Human Approval before modifying application source code.
- Strictly adhere to Sequential Execution: `READ → UNDERSTAND → VERIFY → ANALYZE → DOCUMENT → PLAN → USER APPROVAL → EXECUTE SEQUENTIALLY → VALIDATE → REGRESSION CHECK → REPORT`.

**Limitations:**
- Historical acknowledgements from other repositories were archived, not deleted, under [archive/](archive/README.md).

**Signature Status:**
- `ACKNOWLEDGED`
