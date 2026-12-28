# exercise_5_arima

Artifacts của `LAB2-EX5` (Bài 5 — Thiết lập ARIMA, dự đoán và đánh giá trên Dataset 1):

- [REPORT.md](REPORT.md): báo cáo tổng hợp kèm 5W1H và trả lời đủ 9 câu hỏi Bài 5.
- [summary.json](summary.json): tổng hợp toàn bộ số liệu train/test, chọn mô hình trên train, AIC/BIC, chẩn đoán phần dư và MAE/RMSE/MAPE.
- [01_residual_diagnostics.png](01_residual_diagnostics.png) & [residual_diagnostics.csv](residual_diagnostics.csv): chẩn đoán phần dư (`skip_first = 1`, Ljung–Box lag 10/20 với `model_df = p + q`).
- [02_train_test_forecast.png](02_train_test_forecast.png), [forecast_vs_actual.csv](forecast_vs_actual.csv) & [evaluation_metrics.csv](evaluation_metrics.csv): dự báo 41 tháng tập test và đánh giá MAE/RMSE/MAPE.
- [00_train_acf_pacf.png](00_train_acf_pacf.png), [train_acf_pacf_table.csv](train_acf_pacf_table.csv) & [model_comparison_aic_bic.csv](model_comparison_aic_bic.csv): biểu đồ & bảng ACF/PACF kiểm chứng ứng viên trên tập train và so sánh AIC/BIC.
