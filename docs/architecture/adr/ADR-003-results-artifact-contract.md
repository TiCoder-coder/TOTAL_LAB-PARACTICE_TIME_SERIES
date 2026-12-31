# ADR-003 — Results Artifact Contract

- **Context**: Exercise 6 (final report) must read outputs from exercises 1–5 automatically. Inconsistent file names or formats break that integration.
- **Decision**: Every `results/exercise_N_*/` exposes a fixed contract: figures `.png`, data `.csv`, `summary.json`, `REPORT.md`. Raw dataset CSV is never duplicated into `results/`.
- **Rationale**: A uniform contract lets downstream consumers (Exercise 6, deliverable tests) locate and cross-check artifacts deterministically.
- **Consequences**: Artifacts are written through [artifact_io.py](../../../src/lab/lab_1/src/artifact_io/__init__.py); deliverable tests assert completeness and value consistency.
- **Trade-offs**: Some artifacts may be redundant for individual exercises but are required for integration.
- **Source Evidence**: [architecture_rule.md §4.2](../../rule_for_human&AI/architecture_rule/architecture_rule.md), [LAB1-PLAN.MD §5.2](../../plan/plan_overview/lab1/LAB1-PLAN.MD)
- **Implementation Status**: Implemented in `lab_1`.

- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00
