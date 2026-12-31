# ADR-001 — Centralized YAML Configuration

- **Context**: Lab 1 relies on many shared parameters (`dataset_slug`, `random_seed`, `max_lags`, `alpha`, `seasonal_period`, `rolling_window`, `missing_ratio`, `zscore_threshold`, figure sizes). Hardcoding them in code or notebooks causes drift between exercises and makes reproduction fragile.
- **Decision**: All runtime parameters live in [config/config.yaml](../../../src/lab/lab_1/config/config.yaml) and are read via [config_loader.py](../../../src/lab/lab_1/src/config_loader/__init__.py). Code never hardcodes business values.
- **Rationale**: A single source of truth guarantees every exercise uses identical parameters and makes experiments reproducible by editing one file.
- **Consequences**: Modules receive config dictionaries; tests validate schema via [test_config.py](../../../src/lab/lab_1/config/__tests__/test_config.py); notebooks merely orchestrate.
- **Trade-offs**: Slightly more plumbing (config passing) versus strong reproducibility and no magic numbers.
- **Source Evidence**: [architecture_rule.md §1.2](../../rule_for_human&AI/architecture_rule/architecture_rule.md), [config.yaml](../../../src/lab/lab_1/config/config.yaml)
- **Implementation Status**: Implemented in `lab_1`.

- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00
