# ADR-006 — Governance Signature Preservation

- **Context**: The governance folders accumulated signature records from several unrelated projects (`SAM-V2`, `UAV_DATA_PIPELINE`, Nx monorepos). Deleting them would erase audit history; leaving them unmarked misleads readers into thinking they belong to this project.
- **Decision**: Historical signature content is never edited or deleted. Superseded material is archived byte-for-byte under [docs/agent-signatures/archive/](../../agent-signatures/archive/README.md). A new acknowledgement is appended for the current project and date.
- **Rationale**: Preserves provenance while making the active governance state unambiguous for this repository.
- **Consequences**: Each `SIGNATURE.md` keeps its history and gains a dated section for `TOTAL_LAB-PARACTICE_TIME_SERIES`; archive files are verified by byte comparison.
- **Trade-offs**: Signatures grow over time and require archival discipline.
- **Source Evidence**: [REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md §4.3–4.4](../../plan/plan_before_process/lab1/REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md), [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md)
- **Implementation Status**: Implemented on 2026-12-11.

- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00
