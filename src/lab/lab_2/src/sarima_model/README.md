# `sarima_model`

Package dùng cho `LAB2-EX6` (mô hình SARIMA và so sánh với ARIMA trên cùng tập dữ liệu).

- `fit_sarima(train, order, seasonal_order)`: fit `SARIMAX` trên chuỗi gốc `train`, ghi nhận `aic`, `bic`, `converged`, `warnings`, `resid`.
- `forecast_sarima(fit, steps, index)`: dự báo ngoài mẫu `steps` bước với `index` khớp tập `test`.
- `compare_models(rows)`: lập bảng so sánh chỉ số (`mae`, `rmse`, `mape`) và sắp xếp theo `rmse` tăng dần.
