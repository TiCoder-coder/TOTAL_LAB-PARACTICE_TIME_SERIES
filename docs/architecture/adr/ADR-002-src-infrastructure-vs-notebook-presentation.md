# ADR-002 — SRC Infrastructure vs Notebook Presentation

- **Context**: Early exercise code was a single monolithic script. Multiple exercises reuse the same logic (loading, ACF, plotting, artifact export), so duplication grows quickly.
- **Decision**: `src/` holds single-purpose reusable modules; `notebook/` holds one thin notebook per exercise that imports from `src/` and narrates results. No exercise runner scripts live in `src/`.
- **Rationale**: Separating reusable infrastructure from presentation keeps logic testable in isolation and avoids copy-paste between exercises.
- **Consequences**: Each `src` module is unit-tested; notebooks stay short; adding an exercise means adding a notebook, not a script.
- **Trade-offs**: Requires designing stable module interfaces up front.
- **Source Evidence**: [architecture_rule.md §1.3](../../rule_for_human&AI/architecture_rule/architecture_rule.md), [LAB1-PLAN.MD §5.1](../../plan/plan_overview/lab1/LAB1-PLAN.MD)
- **Implementation Status**: Implemented in `lab_1`.

- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00
