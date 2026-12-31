# ADR-004 — Four-Tier Test Ownership

- **Context**: A single flat test folder hides which contract a failing test protects (config schema, module behavior, notebook execution, or integrated deliverables).
- **Decision**: Tests are owned at four tiers: `config/__tests__/` (schema), `src/__tests__/` (module units), `notebook/__tests__/` (execution smoke), and lab-root `__tests__/` (integrated deliverables).
- **Rationale**: Tiered ownership makes failures immediately localizable and keeps each test close to the contract it verifies.
- **Consequences**: Adding a module implies a unit test in `src/__tests__/`; adding an exercise implies a notebook smoke test and a deliverable test.
- **Trade-offs**: More files, but a clear failure map.
- **Source Evidence**: [architecture_rule.md §1.1](../../rule_for_human&AI/architecture_rule/architecture_rule.md), [flow_to_code_architecture.md §10](../../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md)
- **Implementation Status**: Implemented in `lab_1`.

- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00
