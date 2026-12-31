# ADR-005 — Cache-First Raw Data Immutability

- **Context**: Downloading the Kaggle dataset on every run is slow and network-dependent; cleaning in place would destroy the original series.
- **Decision**: `data/raw/` is cache-first and read-only; the dataset is downloaded only when absent. Cleaning writes exclusively to `data/processed/`.
- **Rationale**: Immutability preserves reproducibility and offline capability; cache-first avoids redundant downloads.
- **Consequences**: [data_loader.py](../../../src/lab/lab_1/src/data_loader/__init__.py) checks for the raw file before downloading; processed output is regenerated deterministically.
- **Trade-offs**: A fresh clone needs `.env` credentials once.
- **Source Evidence**: [architecture_rule.md §1.4](../../rule_for_human&AI/architecture_rule/architecture_rule.md), [data_loader.py](../../../src/lab/lab_1/src/data_loader/__init__.py)
- **Implementation Status**: Implemented in `lab_1`.

- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00
