# diagnostics

Module tính ACF/PACF, tìm lag cắt cụt và đối chiếu bậc sai phân `d` cho Bài 4.

- `acf_pacf_table`: bảng ACF, PACF từ lag 1 đến `nlags` kèm ngưỡng tin cậy ±z/√n.
- `find_cutoff_lag`: số lag liên tiếp vượt ngưỡng, tính từ lag 1.
- `differencing_checks`: so sánh các bậc `d` bằng KPSS, ACF lag 1 và độ lệch chuẩn.

`residual_diagnostics` cho phần dư ARIMA thuộc `LAB2-EX5`, thêm vào package này sau.
