# ARCHITECTURE RULE — TIME SERIES COURSEWORK & LAB PRACTICE

> **Mandatory architecture contract for `TOTAL_LAB-PARACTICE_TIME_SERIES`.**
>
> This document is the authoritative source of truth for module boundaries, dependency
> direction, artifact locations, configuration ownership and execution order. Every
> implementation, refactor, bug fix and file change must conform to it.

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `architecture_rule.md` |
| **Repository** | `TOTAL_LAB-PARACTICE_TIME_SERIES` |
| **Status** | Active, mandatory |
| **Scope** | Coursework, lab practice, reusable shared libraries, presentation layer |
| **Primary Language** | Python 3.10+ (pandas, numpy, matplotlib, statsmodels, scikit-learn) |
| **Decision Authority** | Human / Project Owner |
| **Companion** | [flow_to_code_architecture.md](flow_to_code_architecture.md) |

> [!IMPORTANT]
> Agent must not guess the contents of this document; always read the current on-disk
> version before changing architecture or related code. On conflict with another
> mandatory source: **STOP**, record the conflict, change nothing, ask the Human.

---

## 1. ARCHITECTURE PRINCIPLES

### 1.1 Layered separation

Every unit follows a one-directional dependency chain:

```text
config (YAML)  ->  src/ (domain library)  ->  notebook/ (presentation)  ->  results/ (artifacts)
                                              |
                                              +->  __tests__/ (verification, 4 tiers)
```

| Layer | Responsibility | Allowed Dependencies |
|---|---|---|
| Config | All runtime parameters, paths, seeds, thresholds | Standard library only (`yaml`) |
| `src/` | Single-purpose Python modules reusable across exercises | Standard library, third-party libraries |
| `notebook/` | Thin presentation: read config, import `src/`, display, export | Config, `src/` |
| `results/` | Standardized output artifacts (PNG, CSV, JSON, MD) | Written by notebooks/code |
| `__tests__/` | Verification at four tiers | All layers, read-only |

### 1.2 No hardcoded business values

Parameters such as `dataset_slug`, `random_seed`, `max_lags`, `alpha`, `seasonal_period`,
`rolling_window`, `missing_ratio`, `zscore_threshold` live in `config/config.yaml`.
Code reads configuration; it never hardcodes these values.

### 1.3 One exercise, one thin notebook

Each exercise maps to exactly one `NN_<purpose>.ipynb`. Notebooks orchestrate reusable
functions and narrate results; they do not host reusable logic.

### 1.4 Raw data is immutable

`data/raw/` is read-only (cache-first Kaggle download). Cleaning writes only to
`data/processed/`.

---

## 2. REPOSITORY TOPOLOGY

```text
TOTAL_LAB-PARACTICE_TIME_SERIES/
├── src/
│   ├── coursework/          Coursework material
│   ├── lab/                 Lab practice (lab_1 .. lab_4)
│   │   └── lab_1/           Fully implemented reference lab
│   │       ├── config/      config.yaml + schema tests
│   │       ├── data/        raw/ + processed/ (gitignored)
│   │       ├── docs/        DATA_DESCRIPTION, ENV_SETUP_GUIDE, AUDIT_REPORT
│   │       ├── notebook/    01..05 .ipynb + smoke tests
│   │       ├── results/     exercise_N_*/ artifacts
│   │       ├── src/         Reusable infrastructure modules
│   │       └── __tests__/    Integrated deliverable tests
│   └── presentation/        Presentation material
├── libs/shared/             Cross-project reusable component
├── docs/                    Evolving project knowledge
│   ├── architecture/        As-built architecture + ADR
│   ├── agent-signatures/    Agent acknowledgements + archive
│   ├── plan/                Lab plans (overview, detail, before-process)
│   └── rule_for_human&AI/    Governance rules
├── tests/                   Centralized test discovery
├── .agents/                 Immutable agent constitution
├── .claude/ .codex/ .cursor/ .gemini/   Runtime agent configs + signatures
└── .env                     Secrets (gitignored)
```

### 2.1 Directory responsibilities

| Directory | Responsibility | Boundary Rule |
|---|---|---|
| `src/lab/lab_N/` | One lab, self-contained | Must not import another lab's modules |
| `src/lab/lab_N/src/` | Reusable infrastructure | No exercise runner scripts (`exercise_N.py`) |
| `src/lab/lab_N/notebook/` | Presentation layer | Import from `src/` only; no business logic |
| `src/lab/lab_N/config/` | Parameter authority | Single source of truth |
| `src/lab/lab_N/results/` | Standardized artifacts | Never duplicates raw data CSV |
| `libs/shared/` | Cross-project component | Independent of any lab |
| `docs/` | Evolving memory | Never governance rules (those live in `.agents/`) |
| `.agents/` | Immutable constitution | No evolving project outputs |

### 2.2 Forbidden dependencies

```text
notebook/      ->  MUST NOT redefine reusable logic already in src/
lab_N/src/     ->  MUST NOT import lab_M modules (N != M)
src/           ->  MUST NOT import notebook/ or __tests__/
results/       ->  MUST NOT be written by tests (tests are read-only)
data/raw/      ->  MUST NOT be written by any code path
```

---

## 3. LAB 1 REFERENCE ARCHITECTURE

`src/lab/lab_1/` is the canonical template for future labs.

| Module | Responsibility |
|---|---|
| `src/config_loader/__init__.py` | Read `config.yaml`, load `.env`, resolve paths |
| `src/data_loader/__init__.py` | Cache-first Kaggle acquisition + cleaning to `MS` frequency |
| `src/autocorrelation/__init__.py` | ACF/PACF (40 lags, Levinson-Durbin), 95% CI bound, seasonal peaks |
| `src/white_noise/__init__.py` | White-noise generation, Ljung-Box, ACF comparison |
| `src/decomposition/__init__.py` | STL + Classical decomposition, component strengths, residual diagnostics |
| `src/data_quality/__init__.py` | Missing-value simulation/imputation, rolling + z-score outliers |
| `src/visualization/__init__.py` | Reusable Matplotlib figure builders |
| `src/artifact_io/__init__.py` | Consistent PNG/CSV/JSON persistence |

---

## 4. DATA & ARTIFACT CONTRACTS

### 4.1 Data paths

```text
data/raw/AirPassengers.csv           read-only, cache-first download
data/processed/AirPassengers_clean.csv   monthly-start (MS) normalized series
```

### 4.2 Results artifact contract

Each `results/exercise_N_*/` contains: figures `.png`, data `.csv`, `summary.json`,
`REPORT.md`. Artifacts are reproducible from the notebook; no raw data CSV is duplicated.

### 4.3 Configuration ownership

| File | Owns |
|---|---|
| `config/config.yaml` | Dataset, paths, ACF/PACF, white noise, decomposition, data quality, visualization |
| `.env` (gitignored) | Secrets only (`KAGGLE_API_TOKEN`) |

---

## 5. EXECUTION ORDER

```text
1. Load config before instantiating components.
2. Acquire/clean data before analysis.
3. Compute before visualizing.
4. Visualize before writing REPORT.md conclusions.
5. Export artifacts before integrated verification.
```

---

## 6. NON-NEGOTIABLE INVARIANTS

```text
I-01  Không ghi vào data/raw/.
I-02  Không hardcode path, threshold hay seed trong code.
I-03  Mọi tham số đến từ config.yaml.
I-04  notebook/ không chứa logic tái sử dụng được.
I-05  src/ không chứa script runner từng bài.
I-06  Mỗi lab tự đóng gói, không import chéo lab khác.
I-07  Artifact theo đúng contract (PNG + CSV + summary.json + REPORT.md).
I-08  Không thêm comment/docstring/icon vào code (Rule 034–036, 112).
I-09  Không tạo/chạy test tự động khi Human chưa cho phép.
I-10  Không commit/push/reset Git khi chưa có Human cho phép.
I-11  Mọi kết luận số liệu phải có 5W1H và khớp artifact thực đo.
```

---

## 7. CHANGE PROTOCOL

```text
1. Đọc tài liệu này và toàn bộ file liên quan.
2. Phân tích bằng chứng, xác định root cause.
3. Viết issue report.
4. Viết fix plan, nêu impact và risk.
5. Chờ Human approve.
6. Thực thi tuần tự, verify sau từng bước.
7. Regression check: current phase, upstream, downstream.
8. Viết execution report.
```

Any architectural change must update this document in the same commit.

---

## 8. RELATED DOCUMENTS

```text
docs/rule_for_human&AI/architecture_rule/flow_to_code_architecture.md
docs/rule_for_human&AI/working_rule_between_human&Agent/working_rule.md
docs/rule_for_human&AI/rule_code/rule_code.md
docs/architecture/README.md
src/lab/lab_1/README.md
.agents/README.md
```

**Signature:** `Main Agent (Cursor) — TOTAL_LAB-PARACTICE_TIME_SERIES — 2026-12-11`
