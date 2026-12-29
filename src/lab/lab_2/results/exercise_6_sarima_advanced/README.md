# `exercise_6_sarima_advanced`

Kết quả thực nghiệm của `LAB2-EX6` (SARIMA trên `AirPassengers.csv`, chia 80/20: 115 train / 29 test).

- `01_train_test_series.png`: Chuỗi gốc `train` (nét liền) vs `test` (nét đứt).
- `02_stl_decomposition_train.png`: STL Decomposition (`s = 12`) trên tập `train`.
- `03_differenced_series_train.png`: Chuỗi `train` sau sai phân (`d = 1, D = 1, s = 12`).
- `04_acf_pacf_train_diff.png`: ACF/PACF chuỗi `train` đã sai phân (`nlags = 40`).
- `05_sarima_residual_diagnostics.png`: Chẩn đoán phần dư `SARIMA(1,1,1)(1,1,1)[12]`.
- `06_model_comparison_forecast.png`: So sánh dự báo 29 tháng `SARIMA(1,1,1)(1,1,1)[12]` vs `ARIMA(1,1,1)`.
- `adf_results.csv`, `acf_pacf_train_diff.csv`, `seasonal_lag_summary.csv`, `residual_diagnostics.csv`, `forecast_vs_actual.csv`, `model_comparison.csv`, `summary.json`, `REPORT.md`.
