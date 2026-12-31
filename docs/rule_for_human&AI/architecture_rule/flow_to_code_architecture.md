# FLOW TO CODE ARCHITECTURE — TIME SERIES LAB 1

> **Traceability map from analysis flow to concrete code location (file, function).**
>
> Companion of [architecture_rule.md](architecture_rule.md). Every row must point to
> a file and function that actually exist in this repository.

---

## DOCUMENT CONTROL

| Field | Value |
|---|---|
| **Document** | `flow_to_code_architecture.md` |
| **Companion** | [architecture_rule.md](architecture_rule.md) |
| **Repository** | `TOTAL_LAB-PARACTICE_TIME_SERIES` |
| **Status** | Active |
| **Primary Language** | Vietnamese prose; English technical terminology |

---

## 1. MASTER FLOW MAP

```mermaid
flowchart TD
    A["notebook/NN_*.ipynb"] --> B["load_config()<br/>config_loader.py"]
    B --> C["load_or_prepare_dataset()<br/>data_loader.py"]
    C --> D["analysis modules<br/>autocorrelation / white_noise / decomposition / data_quality"]
    D --> E["visualization.py<br/>figure builders"]
    E --> F["artifact_io.py<br/>PNG + CSV + summary.json"]
    F --> G["results/exercise_N_*/"]
    G --> H["__tests__/ 4 tiers"]
```

---

## 2. FLOW 1 — CONFIGURATION LOADING

| Step | Code location | Behaviour |
|---|---|---|
| 1.1 | [config_loader.py](../../../src/lab/lab_1/src/config_loader/__init__.py) → `get_lab_dir` | Return lab root |
| 1.2 | `config_loader.load_env` | Load `.env` via `python-dotenv` if installed |
| 1.3 | `config_loader.load_config` | Read `config/config.yaml`, validate required sections |
| 1.4 | `config_loader.resolve_lab_paths` | Resolve raw/processed/results paths |

---

## 3. FLOW 2 — DATA ACQUISITION & CLEANING

| Step | Code location | Behaviour |
|---|---|---|
| 2.1 | [data_loader.py](../../../src/lab/lab_1/src/data_loader/__init__.py) → `ensure_raw_dataset` | Cache-first: download via `kagglehub` only when absent |
| 2.2 | `data_loader._download_from_kaggle` | Download dataset, locate CSV |
| 2.3 | `data_loader.clean_air_passengers` | Parse dates, numeric, `MS` frequency, deduplicate |
| 2.4 | `data_loader.load_or_prepare_dataset` | Save processed CSV, return `(raw_df, clean_df)` |

---

## 4. FLOW 3 — ACF / PACF

| Step | Code location | Behaviour |
|---|---|---|
| 3.1 | [autocorrelation.py](../../../src/lab/lab_1/src/autocorrelation/__init__.py) → `compute_acf_pacf_table` | ACF/PACF 40 lags, PACF `method="ldb"`, 95% bound |
| 3.2 | `autocorrelation.extract_highlight_lags` | Filter representative lags |
| 3.3 | `autocorrelation.verify_seasonal_local_peaks` | Check lag 12/24/36 are local peaks |
| 3.4 | `autocorrelation.summarize_acf_pacf` | JSON summary |

---

## 5. FLOW 4 — WHITE NOISE

| Step | Code location | Behaviour |
|---|---|---|
| 4.1 | [white_noise.py](../../../src/lab/lab_1/src/white_noise/__init__.py) → `generate_white_noise` | Gaussian noise, seeded |
| 4.2 | `white_noise.compute_series_acf` | Reuse ACF table |
| 4.3 | `white_noise.summarize_white_noise_check` | Lags outside 95% CI + Ljung-Box |
| 4.4 | `white_noise.build_acf_comparison` | White noise vs AirPassengers table |

---

## 6. FLOW 5 — DECOMPOSITION

| Step | Code location | Behaviour |
|---|---|---|
| 5.1 | [decomposition.py](../../../src/lab/lab_1/src/decomposition/__init__.py) → `decompose_stl` | STL (optional log) |
| 5.2 | `decomposition.decompose_classical` | Classical additive/multiplicative |
| 5.3 | `decomposition.compute_component_strengths` | FPP3 trend/seasonal strength |
| 5.4 | `decomposition.evaluate_residual_white_noise` | Residual ACF + Ljung-Box |
| 5.5 | `decomposition.build_components_dataframe` | Export 4 components |
| 5.6 | `decomposition.summarize_decomposition` | JSON summary |

---

## 7. FLOW 6 — VISUALIZATION

| Step | Code location | Behaviour |
|---|---|---|
| 6.1 | [visualization.py](../../../src/lab/lab_1/src/visualization/__init__.py) → `plot_timeseries` | Line chart |
| 6.2 | `visualization.plot_acf_pacf_panel` | 2-panel ACF/PACF |
| 6.3 | `visualization.plot_acf_with_bound` / `plot_acf_comparison` | ACF with ±95% bound |
| 6.4 | `visualization.plot_decomposition_components` | 4 components |
| 6.5 | `visualization.plot_residual_diagnostics` | Residual series + ACF |

---

## 8. FLOW 7 — ARTIFACT PERSISTENCE

| Step | Code location | Behaviour |
|---|---|---|
| 7.1 | [artifact_io.py](../../../src/lab/lab_1/src/artifact_io/__init__.py) → `ensure_exercise_output_dir` | Create results subdir |
| 7.2 | `artifact_io.save_figure` | PNG with fixed DPI |
| 7.3 | `artifact_io.save_dataframe_csv` | UTF-8 CSV |
| 7.4 | `artifact_io.save_summary_json` | Indented JSON |

---

## 9. FLOW 8 — NOTEBOOK PRESENTATION

Each `notebook/NN_*.ipynb` follows: header cell (5 fields + `## References`) → `sys.path`
injection of `src/lab/lab_1/src` → config load → data load → analysis → visualization →
artifact export → markdown conclusion (5W1H).

---

## 10. FLOW 9 — FOUR-TIER TESTS

| Tier | Location | Scope |
|---|---|---|
| 1 Config | `config/__tests__/test_config.py` | Schema & required values |
| 2 Module | `src/__tests__/test_*.py` | Unit behavior of each module |
| 3 Notebook | `notebook/__tests__/test_*_smoke.py` | Notebook executes clean |
| 4 Deliverable | `__tests__/test_exercise_N_deliverables.py` | Artifact completeness + cross-check |

---

## 11. RELATED DOCUMENTS

```text
docs/rule_for_human&AI/architecture_rule/architecture_rule.md
docs/architecture/README.md
docs/architecture/adr/README.md
src/lab/lab_1/README.md
docs/description&report/labs/lab1/CODE_BASE_AUDIT.md
```

**Signature:** `Main Agent (Cursor) — TOTAL_LAB-PARACTICE_TIME_SERIES — 2026-12-11`
