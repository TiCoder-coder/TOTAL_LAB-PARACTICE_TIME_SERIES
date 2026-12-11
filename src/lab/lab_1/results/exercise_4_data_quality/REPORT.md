# Exercise 4 - Time Series Data Quality Report

- **Dataset**: AirPassengers (`chirag19/air-passengers`), 144 monthly observations, 1949-01 to 1960-12.
- **Raw data**: `data/raw/AirPassengers.csv`, read-only, unmodified by this notebook.
- **Notebook**: [`../notebook/04_data_quality.ipynb`](../notebook/04_data_quality.ipynb).

## 1. Objective

Simulate missing values reproducibly, impute them with forward-fill and interpolation, compare fairly, compute rolling statistics, detect outlier candidates with three methods, and visualize before/after processing.

## 2. Data Quality Baseline

- Observations: 144; frequency: MS; missing: 0; duplicated timestamps: 0.
- Mean: 280.30; standard deviation: 119.97; minimum: 104; maximum: 622.

## 3. Missing Simulation

- Configured ratio: 0.08; injected: 12; actual missing ratio: 0.0833.
- Boundary policy: preserve first and last observations = True; seed = 42.

## 4. Imputation Comparison

| Metric | Forward-fill | Interpolation |
|---|---:|---:|
| Missing before | 12 | 12 |
| Missing after | 0 | 0 |
| Recovery coverage | 1.0000 | 1.0000 |
| MAE | 19.5000 | 16.5574 |
| RMSE | 27.3161 | 21.0902 |

## 5. Rolling Statistics

- Window: 12; ddof: 1; min_periods: 12.
- Rolling variance first valid value: 188.24; last valid value: 6043.06.
- Increasing rolling mean and variance indicate trend plus heteroscedasticity; a log transform is advisable before modeling.

## 6. Outlier Detection

- Rolling-based evaluable positions: 132; candidates: 6.
- Global Z-score candidates (threshold 2.5): 2.
- IQR candidates (multiplier 1.5): 0.
- Candidates are statistical flags, not verified data errors; seasonal peaks may legitimately exceed thresholds.

## 7. Controlled Anomaly Experiment

- Injected anomalies: 3 at magnitude 5.0 sigma, seed 42.
- Detected: rolling 3, z-score 3, IQR 3.

## 8. Treatment

- Treatment mask: union of rolling and z-score candidates on the injected series; 8 observations replaced by inside interpolation.
- MAE versus ground truth: before 12.496, after 0.819.

## 9. Scientific Discussion

- Interpolation generally reconstructs smoother seasonal-trend structure better than forward-fill on short internal gaps, at the cost of using future information.
- Forward-fill is causal and safe for online use but introduces constant segments.
- Both methods are evaluated only at masked positions of this single mask; no universal superiority is claimed.

## 10. Limitations

- One univariate series; results do not generalize to other frequencies or multivariate data.
- No verified natural anomaly labels; detector precision/recall are only meaningful in the synthetic experiment.
- Interpolation can cause temporal leakage in real-time forecasting pipelines.
- No forecasting model or out-of-sample evaluation is performed in this exercise.

## 11. Artifact References

- Figures: `01_original_and_missing_series.png`, `02_imputation_comparison.png`, `03_imputation_error_comparison.png`, `04_rolling_statistics.png`, `05_outlier_detection.png`, `06_before_after_treatment.png`
- Tables: `missing_value_comparison.csv`, `imputation_metrics.csv`, `rolling_statistics.csv`, `outlier_diagnostics.csv`, `treatment_comparison.csv`
- Summary: `summary.json`
