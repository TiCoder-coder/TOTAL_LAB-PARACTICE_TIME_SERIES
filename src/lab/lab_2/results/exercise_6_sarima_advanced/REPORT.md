# Báo cáo `LAB2-EX6`: Mô hình SARIMA trên AirPassengers & So sánh với ARIMA

- **Motivation/Background**: Bài nâng cao của Lab 2 áp dụng quy trình kiểm định dừng, sai phân thường kết hợp mùa vụ, phân tích ACF/PACF, thiết lập mô hình `SARIMA(1,1,1)(1,1,1)[12]` và so sánh trực tiếp với `ARIMA(1,1,1)` trên tập dữ liệu `AirPassengers.csv` (144 quan sát theo tháng, `1949-01` → `1960-12`, `s = 12`).
- **Purpose**: Tổng hợp đầy đủ kết quả thực nghiệm của `REQ-02-01` → `REQ-02-07` theo tỷ lệ chia `train/test = 80/20` (`115` train / `29` test).
- **Overview Pipeline**: Chia 80/20 không shuffle → vẽ chuỗi & STL trên train → ADF 3 trạng thái → sai phân `d=1, D=1, s=12` → ACF/PACF → fit `SARIMA(1,1,1)(1,1,1)[12]` & chẩn đoán phần dư → forecast 29 tháng & so sánh với `ARIMA(1,1,1)`.
- **Detailed Plan**: §1 Thiết lập thực nghiệm (5W1H) · §2 Trực quan hóa & Nhận diện mùa vụ · §3 Kiểm định ADF & Sai phân · §4 Phân tích ACF/PACF · §5 Kết quả SARIMA & Chẩn đoán phần dư · §6 So sánh SARIMA vs ARIMA · §7 Kết luận.
- **References**: [`06_sarima_advanced.ipynb`](../../notebook/06_sarima_advanced.ipynb), [`summary.json`](summary.json), [`adf_results.csv`](adf_results.csv), [`model_comparison.csv`](model_comparison.csv), [`residual_diagnostics.csv`](residual_diagnostics.csv), [`PHASE_02_SARIMA_ADVANCED.md`](../../../../docs/plan/plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md).
- **Created**: `2026-12-29T12:35:00+07:00`
- **Last Updated**: `2026-12-29T12:35:00+07:00`

`[STATUS: COMPLETED]`

---

## 1. Thiết lập thực nghiệm (5W1H)

| Hạng mục | Giá trị |
|---|---|
| **What** | Đánh giá tính dừng, chọn/khớp `SARIMA(1,1,1)(1,1,1)[12]` và so sánh dự báo ngoài mẫu với `ARIMA(1,1,1)` |
| **Why** | Kiểm chứng hiệu quả thành phần mùa vụ `(1,1,1)[12]` trên chuỗi có xu hướng và mùa vụ rõ rệt |
| **Where** | Notebook [`06_sarima_advanced.ipynb`](../../notebook/06_sarima_advanced.ipynb), xuất tại `results/exercise_6_sarima_advanced/` |
| **When** | Thực thi trên 144 quan sát (`1949-01-01` → `1960-12-01`, `freq = MS`) |
| **Who / How** | Chia 80/20 không shuffle: `train = 115` tháng (`1949-01-01` → `1958-07-01`), `test = 29` tháng (`1958-08-01` → `1960-12-01`) |

---

## 2. Trực quan hóa & Nhận diện mùa vụ (`REQ-02-01`)

- Biểu đồ [`01_train_test_series.png`](01_train_test_series.png) thể hiện phần `train` (115 tháng, nét liền) và `test` (29 tháng, nét đứt): chuỗi có xu hướng tăng dài hạn và dao động lặp lại hàng năm với biên độ tăng dần theo thời gian.
- Biểu đồ [`02_stl_decomposition_train.png`](02_stl_decomposition_train.png) (STL trên riêng `train`, `period = 12`) tách rõ thành phần `Trend` tăng đều và thành phần `Seasonal` lặp lại chu kỳ `s = 12` tháng.

---

## 3. Kiểm định ADF & Sai phân thường + mùa vụ (`REQ-02-02`, `REQ-02-03`)

Tham số ADF (`config.yaml`): `alpha = 0.05`, `regression = "c"`, `autolag = "AIC"`.

| Trạng thái (`train`) | Số điểm | ADF Statistic | p-value | `used_lag` | `cv_1%` | `cv_5%` | `cv_10%` | Kết luận |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `original_train` | 115 | `-0.3569` | `0.9171` | 13 | `-3.4968` | `-2.8906` | `-2.5823` | Không dừng |
| `diff_d1` (`d = 1`) | 114 | `-2.5396` | `0.1061` | 13 | `-3.4975` | `-2.8909` | `-2.5824` | Không dừng |
| `diff_d1_D1_s12` (`d=1, D=1, s=12`) | 102 | `-12.1763` | `1.384e-22` | 0 | `-3.4968` | `-2.8906` | `-2.5823` | **Dừng** |

- Chỉ sai phân thường `d = 1` chưa đủ để chuỗi dừng (`p-value = 0.1061 > 0.05`). Khi kết hợp thêm sai phân mùa vụ `D = 1, s = 12`, chuỗi đạt tính dừng rất mạnh (`p-value = 1.384e-22`). Biểu đồ chuỗi sau sai phân lưu tại [`03_differenced_series_train.png`](03_differenced_series_train.png).

---

## 4. Phân tích ACF & PACF (`REQ-02-04`)

- Tính trên `train` đã sai phân (`n = 102`, `nlags = 40`, ngưỡng tin cậy 95%: `±0.1941`, biểu đồ [`04_acf_pacf_train_diff.png`](04_acf_pacf_train_diff.png)).
- Các lag vượt ngưỡng 95%: ACF tại `[1, 3, 23]`; PACF tại `[1, 20, 23]`.
- Tại các lag mùa vụ (`12, 24, 36`): `lag 12` (`ACF = -0.1650`, `PACF = -0.1337`), `lag 24` (`ACF = 0.0048`, `PACF = 0.0248`), `lag 36` (`ACF = 0.0970`, `PACF = -0.0317`).
- Theo quyết định chọn tham số của người phụ trách: `SARIMA(1, 1, 1)(1, 1, 1)[12]`.

---

## 5. Kết quả Fit `SARIMA(1,1,1)(1,1,1)[12]` & Chẩn đoán phần dư (`REQ-02-05`)

- **Fit trên `train` (115 tháng)**: `AIC = 758.2602`, `BIC = 771.3851`, `converged = True`, `warnings = []`.
- **Chẩn đoán phần dư** (`skip_first = 13`, `n_obs = 102`, [`05_sarima_residual_diagnostics.png`](05_sarima_residual_diagnostics.png)):
  - `mean = 0.2955`, `std = 9.5132`.
  - Ljung-Box (`model_df = 4`): tại `lag = 10` (`stat = 8.3054`, `p-value = 0.2166`); tại `lag = 20` (`stat = 19.0703`, `p-value = 0.2650`). Cả hai đều `>= 0.05` → **Phần dư đạt chuẩn white noise** (`is_white_noise = True`).

---

## 6. Forecast 29 tháng & So sánh `SARIMA` với `ARIMA` (`REQ-02-06`, `REQ-02-07`)

Cả hai mô hình được fit trên cùng 115 tháng `train` và dự báo một lần cho 29 tháng `test` (`1958-08` → `1960-12`):

| Mô hình | MAE | RMSE | MAPE (%) | AIC (train) | BIC (train) | Converged |
|---|---:|---:|---:|---:|---:|---|
| **`SARIMA(1,1,1)(1,1,1)[12]`** | **23.5525** | **30.1389** | **5.0520%** | 758.2602 | 771.3851 | True |
| `ARIMA(1,1,1)` | 85.2542 | 97.4996 | 21.2913% | 1058.2456 | 1066.4542 | True |

> Lưu ý: Không so trực tiếp AIC/BIC giữa `SARIMA(1,1,1)(1,1,1)[12]` và `ARIMA(1,1,1)` do khác bậc sai phân mùa vụ (`D = 1` vs `D = 0`). Đánh giá chất lượng mô hình dựa trên chỉ số ngoài mẫu trên tập `test`.

- Trên biểu đồ [`06_model_comparison_forecast.png`](06_model_comparison_forecast.png), `ARIMA(1,1,1)` chỉ tạo đường dự báo gần như phẳng theo xu hướng tuyến tính và bỏ lỡ hoàn toàn chu kỳ đỉnh–đáy hàng năm, dẫn đến `RMSE = 97.50` (`MAPE = 21.29%`).
- Ngược lại, `SARIMA(1,1,1)(1,1,1)[12]` bám sát chu kỳ mùa vụ 12 tháng trên suốt 29 tháng test, giảm `RMSE` xuống còn `30.14` (giảm ~69.1%) và `MAPE` xuống `5.05%`.

---

## 7. Kết luận

`SARIMA(1,1,1)(1,1,1)[12]` vượt trội rõ rệt so với `ARIMA(1,1,1)` trên cả 3 chỉ số (`MAE`, `RMSE`, `MAPE`), đồng thời phần dư sau khớp đạt chuẩn white noise và mô hình hội tụ sạch không cảnh báo.
