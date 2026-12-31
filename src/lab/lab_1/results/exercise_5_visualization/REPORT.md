# Exercise 5 - Time Series Visualization Report

- **Motivation/Background**: Exercise 5 of Lab 1 needs a scientific record of the visual exploration of the AirPassengers series (line chart, rolling statistics, seasonal plot, seasonality heatmap).
- **Purpose**: Summarize the measured visualization results computed in `05_time_series_data_visualization.ipynb` so Exercise 6 can integrate them.
- **Overview Pipeline**: Notebook loads the preprocessed series, draws four figures, computes rolling statistics, monthly profile and global z-score candidates, then writes this report from the computed values.
- **Detailed Plan**: §1 Objective; §2 Baseline; §3 Line chart; §4 Rolling statistics; §5 Seasonality; §6 Anomaly candidates; §7 Conclusion; §8 Limitations; §9 Artifact references.
- **References**: [`../../config/config.yaml`](../../config/config.yaml), [`../../src/visualization/__init__.py`](../../src/visualization/__init__.py).
- **Created**: 2026-12-11T22:07:56+07:00
- **Last Updated**: 2026-12-12T23:35:00+07:00

- **Dataset**: AirPassengers (`chirag19/air-passengers`), 144 monthly observations, 1949-01-01 to 1960-12-01.
- **Raw data**: `data/raw/AirPassengers.csv`, read-only, unmodified by this notebook.
- **Notebook**: [`../../notebook/05_time_series_data_visualization.ipynb`](../../notebook/05_time_series_data_visualization.ipynb).

- **Raw data**: `data/raw/AirPassengers.csv`, read-only, unmodified by this notebook.

## 1. Objective

Visualize the whole series, rolling mean/std (window=12), monthly seasonal plot and month x year seasonality heatmap, then conclude on trend, seasonality and anomaly candidates.

## 2. Dataset Baseline

- Observations: 144; frequency: MS; missing: 0; duplicated timestamps: 0.
- Mean: 280.30; standard deviation: 119.97; minimum: 104; maximum: 622.

## 3. Line Chart

- Figure `01_full_timeseries_line.png`: monotone upward drift with yearly saw-tooth shape.
- Minimum 104 at 1949-11-01; maximum 622 at 1960-07-01.

## 4. Rolling Statistics (window=12)

- Rolling mean: 126.67 -> 476.17.
- Rolling std: 13.72 -> 77.74; maximum 84.62.
- Growing rolling mean and rolling std indicate trend plus heteroscedasticity; a log transform is advisable before modeling.

## 5. Seasonality

- Monthly mean profile: peak in month 7 (351.33), lowest in month 11 (232.83).
- Amplitude ratio (peak/lowest): 1.5089.
- Yearly mean: 126.67 (1949) -> 476.17 (1960); growth ratio 3.7592.

## 6. Anomaly Candidates

- Global z-score threshold: 2.5; flagged: 2.
- Flagged timestamps: 1960-07-01, 1960-08-01.
- Candidates are statistical flags driven by the trend, not verified data errors.

## 7. Conclusion

- Trend: clear multiplicative growth across 12 years; yearly mean rises from 126.67 to 476.17 (ratio 3.76).
- Seasonality: stable 12-month cycle; peak in month 7 (351.33), trough in month 11 (232.83), amplitude ratio 1.51.
- Anomalies: no structural break; the 2 global z-score flags (1960-07, 1960-08) reflect the upward trend, not verified data errors.

## 8. Limitations

- Single univariate series; conclusions do not generalize to other datasets.
- Visual evidence only; no forecasting model or out-of-sample evaluation.
- Heatmap cells contain one observation per year-month pair.

## 9. Artifact References

- Figures: `01_full_timeseries_line.png`, `02_rolling_mean_std_w12.png`, `03_monthly_seasonal_plot.png`, `04_seasonality_heatmap_month_year.png`
- Tables: `rolling_statistics_w12.csv`, `seasonality_pivot_month_year.csv`
- Summary: `summary.json`
