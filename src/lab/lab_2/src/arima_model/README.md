# arima_model

Module chia tập train/test theo thứ tự thời gian, huấn luyện mô hình ARIMA trên chuỗi gốc của tập train và dự báo nhiều bước một lần cho tập test.

- `split_train_test`: chia theo `test_ratio` với `n_train = floor(n * (1 - test_ratio))`, giữ nguyên thứ tự thời gian, không shuffle.
- `fit_arima`: fit `statsmodels.tsa.arima.model.ARIMA` trên chuỗi gốc `train`, trả về `order`, `aic`, `bic`, `converged`, `trend`, `warnings`, `resid`, `result`.
- `forecast_arima`: dự báo `steps` bước một lần, trả về `pd.Series` có index trùng index tập test.

## Test scope

- Kiểm tra kích thước và thứ tự thời gian của `split_train_test` (`204 -> 163 train, 41 test`).
- Kiểm tra hợp đồng đầu ra của `fit_arima`, đối chiếu AIC/BIC với `statsmodels.ARIMA` và kiểm tra hành vi `trend` theo `d`.
- Kiểm tra `forecast_arima` giữ đúng index của tập test và từ chối tham số không hợp lệ.
