# Lab 2 — Bài 5: Thiết lập ARIMA, Dự đoán và Đánh giá — Hoàng Văn Hưng

- **Motivation/Background**: Sau khi Bài 1–4 khám phá dữ liệu, kiểm định ADF, đối chiếu sai phân và phân tích ACF/PACF trên toàn chuỗi Dataset 1 (`a10.csv`), Bài 5 triển khai quy trình huấn luyện và đánh giá mô hình ARIMA ngoài mẫu theo đúng nguyên tắc chuỗi thời gian (không shuffle, không rò rỉ dữ liệu test).
- **Purpose**: Báo cáo kết quả thực đo của `LAB2-EX5` (`REQ-01-09` đến `REQ-01-14`): chia train/test 80/20, kiểm chứng ứng viên trên tập train, so sánh AIC/BIC, chẩn đoán phần dư, dự báo 41 bước trên tập test, đánh giá MAE/RMSE/MAPE và trả lời đủ 9 câu hỏi của đề kèm ngữ cảnh 5W1H.
- **Overview Pipeline**: [`config.yaml`](../../config/config.yaml) → [`data_loader`](../../src/data_loader/__init__.py) → [`arima_model.split_train_test`](../../src/arima_model/split.py) → [`diagnostics`](../../src/diagnostics/__init__.py) (trên train) → [`arima_model.fit_arima`](../../src/arima_model/modeling.py) → [`diagnostics.residual_diagnostics`](../../src/diagnostics/residuals.py) → [`arima_model.forecast_arima`](../../src/arima_model/modeling.py) → [`metrics.compute_metrics`](../../src/metrics/__init__.py) → [`visualization`](../../src/visualization/__init__.py) → [`05_arima_forecast_evaluation.ipynb`](../../notebook/05_arima_forecast_evaluation.ipynb) → artifacts.
- **Detailed Plan**: §0 Cách chạy · §1 Chia tập Train/Test & kiểm chứng ứng viên trên tập Train · §2 Thiết lập và Fit các mô hình ARIMA · §3 Chẩn đoán phần dư · §4 Dự báo và đánh giá trên tập Test · §5 Trả lời 9 câu hỏi bắt buộc của Bài 5 · §6 Giới hạn & bàn giao.
- **References**: [`LAB2-PLAN.MD`](../../../../../docs/plan/plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`LAB2_EX5_PREPROCESS_PLAN.md`](../../../../../docs/plan/plan_before_process/lab2/LAB2_EX5_PREPROCESS_PLAN.md), [`REPORT.md` Bài 3](../exercise_3_differencing/REPORT.md), [`REPORT.md` Bài 4](../exercise_4_acf_pacf/REPORT.md), [`RESULTS_REPORTING.md`](../../../../../.agents/rules/RESULTS_REPORTING.md), [`NOTEBOOK_HEADER_CONVENTION.md`](../../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), `statsmodels.tsa.arima.model.ARIMA`, `statsmodels.stats.diagnostic.acorr_ljungbox`.
- **Created**: 2026-12-28T21:42:00+07:00
- **Last Updated**: 2026-12-28T21:51:00+07:00

[STATUS: COMPLETED]

---

## 0. Cách chạy

```powershell
pip install -r src/lab/lab_2/requirements.txt
python -m nbconvert --to notebook --execute --inplace src/lab/lab_2/notebook/05_arima_forecast_evaluation.ipynb
python -m pytest src/lab/lab_2/src/__tests__/test_arima_model.py src/lab/lab_2/src/__tests__/test_residual_diagnostics.py src/lab/lab_2/src/__tests__/test_arima_visualization.py src/lab/lab_2/notebook/__tests__/test_05_arima_smoke.py src/lab/lab_2/__tests__/test_lab2_ex5_deliverables.py src/lab/lab_2/__tests__/test_lab2_code_style.py -q
```

Notebook nộp bài: [`05_arima_forecast_evaluation.ipynb`](../../notebook/05_arima_forecast_evaluation.ipynb) (đã thực thi sạch lỗi, có đủ bảng và biểu đồ inline).

---

## 1. Chia dữ liệu Train/Test & kiểm chứng ứng viên trên tập Train

> **5W1H — Chia tập Train/Test và kiểm chứng bậc `(p, d, q)` chỉ trên tập Train**
> - **What**: Chia 204 quan sát Dataset 1 thành 163 quan sát train (79.90%) và 41 quan sát test (20.10%) theo thứ tự thời gian; chạy lại `differencing_checks` (`d=1, 2`) và `acf_pacf_table` (`d=1`, 40 lag) chỉ trên tập train.
> - **Why**: Đáp ứng `REQ-01-09` (không shuffle) và [`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) §2.1 (tránh data leakage do EX3–EX4 chạy trên toàn chuỗi 204 điểm).
> - **When**: Đo ngày 2026-12-28 trên bản thực thi notebook cuối cùng; dữ liệu train `1991-07-01` → `2005-01-01`, test `2005-02-01` → `2008-06-01`.
> - **Where**: [`00_train_acf_pacf.png`](00_train_acf_pacf.png), [`summary.json`](summary.json), [`train_acf_pacf_table.csv`](train_acf_pacf_table.csv); chạy local Python 3.12.10, `statsmodels 0.15.0`, CPU.
> - **Who**: Hoàng Văn Hưng — cho nhóm Lab 2 và giảng viên.
> - **How**: `split_train_test(series, test_ratio=0.2)` với `n_train = floor(204 × 0.8) = 163`; kiểm định `KPSS(regression="c", nlags="auto")` và `ACF/PACF(nlags=40, alpha=0.05)` trên `train`.

| Tập dữ liệu | Số quan sát | Tỷ lệ | Khoảng thời gian | Ghi chú |
|---|---:|---:|---|---|
| Train | `163` | `79.90%` | `1991-07-01` → `2005-01-01` | Dùng duy nhất cho chọn ứng viên và fit ARIMA |
| Test | `41` | `20.10%` | `2005-02-01` → `2008-06-01` | Giữ tách biệt (Test Firewall), chỉ mở ở bước dự báo & đánh giá |

| Bậc `d` (trên train) | KPSS (ngưỡng 5%: `0.463`) | ACF lag 1 | Độ lệch chuẩn | Nhận định |
|---:|---:|---:|---:|---|
| `1` | `0.2847` | `-0.3191` | `1.5951` | Không bác bỏ H₀ dừng; không có dấu hiệu sai phân thừa |
| `2` | `0.1757` | `-0.5915` | `2.5948` | `ACF(1) < -0.5` và `std` tăng mạnh → dấu hiệu sai phân thừa |

![ACF và PACF của chuỗi train sau sai phân bậc 1](00_train_acf_pacf.png)

Trên chuỗi train sai phân bậc 1 (`n = 162`, ngưỡng 95% là `±0.1540`), **ACF cắt cụt ở lag 1** (`ACF(1) = -0.3191`, `ACF(2) = -0.0792`) gợi ý `q = 1`, còn **PACF cắt cụt ở lag 2** (`PACF(1) = -0.3191`, `PACF(2) = -0.2015`, `PACF(3) = -0.1261`) gợi ý `p ∈ {1, 2}`. Kết quả không rò rỉ trên train khớp trực tiếp với 2 mô hình trong [`config.yaml`](../../config/config.yaml) và ví dụ đề bài: **`ARIMA(1,1,1)`** và **`ARIMA(2,1,1)`** (cả hai đều nằm trong tập bàn giao của [Bài 4](../exercise_4_acf_pacf/summary.json)).

---

## 2. Thiết lập và Fit các mô hình ARIMA trên tập Train

> **5W1H — Huấn luyện và so sánh AIC/BIC trên tập Train**
> - **What**: AIC, BIC, cờ hội tụ `converged`, thành phần `trend` và số cảnh báo MLE của `ARIMA(1,1,1)` và `ARIMA(2,1,1)`.
> - **Why**: Đáp ứng `REQ-01-10`, xác minh hội tụ và chọn mô hình tối ưu hoàn toàn trên tập train (cùng bậc `d = 1`).
> - **When**: Đo ngày 2026-12-28 trên 163 quan sát gốc của tập train (`1991-07-01` → `2005-01-01`).
> - **Where**: [`model_comparison_aic_bic.csv`](model_comparison_aic_bic.csv), [`summary.json`](summary.json).
> - **Who**: Hoàng Văn Hưng — cho nhóm Lab 2 và giảng viên.
> - **How**: `arima_model.fit_arima(train, order)` gọi `statsmodels.tsa.arima.model.ARIMA(train, order=order).fit()` trực tiếp trên chuỗi gốc `train` (không sai phân thủ công).

| Mô hình | `(p, d, q)` | AIC | BIC | Hội tụ (`converged`) | `trend` | Cảnh báo |
|---|---|---:|---:|---|---|---:|
| **`ARIMA(1,1,1)`** | `(1, 1, 1)` | **`582.4674`** | **`591.7301`** | `True` | `n` | `0` |
| `ARIMA(2,1,1)` | `(2, 1, 1)` | `584.4601` | `596.8105` | `True` | `n` | `0` |

**Lựa chọn mô hình trên train:** **`ARIMA(1,1,1)`** có cả AIC (`582.4674` vs `584.4601`) và BIC (`591.7301` vs `596.8105`) thấp hơn, đồng thời gọn hơn (trong `ARIMA(2,1,1)`, hệ số `ar.L2 = 0.0075` gần bằng 0 nên thêm tham số không cải thiện fit). Các tham số ước lượng của `ARIMA(1,1,1)`: `ar.L1 = 0.3322`, `ma.L1 = -0.8059`, `sigma2 = 2.0487`.

---

## 3. Chẩn đoán phần dư (Residual Diagnostics)

> **5W1H — Chẩn đoán phần dư trên tập Train (`skip_first = 1`)**
> - **What**: Trung bình, độ lệch chuẩn, kiểm định t-test (`mean = 0`), kiểm định Ljung–Box ở lag 10 và 20 (`model_df = p + q`), cùng ACF phần dư tại lag 1, 12, 24.
> - **Why**: Đáp ứng `REQ-01-11` và kiểm tra giả định phần dư là white noise cho câu hỏi (4) và (5).
> - **When**: Đo ngày 2026-12-28 trên 162 phần dư hiệu lực (`1991-08-01` → `2005-01-01`), sau khi bỏ quan sát khởi tạo đầu tiên (`resid[0] = 3.5266 == train[0]`).
> - **Where**: [`01_residual_diagnostics.png`](01_residual_diagnostics.png), [`residual_diagnostics.csv`](residual_diagnostics.csv), [`summary.json`](summary.json).
> - **Who**: Hoàng Văn Hưng — cho nhóm Lab 2 và giảng viên.
> - **How**: `diagnostics.residual_diagnostics(resid, skip_first=1, ljung_box_lags=[10, 20], alpha=0.05, model_df=p+q)` và `visualization.plot_residual_diagnostics`.

![Chẩn đoán phần dư ARIMA(1,1,1)](01_residual_diagnostics.png)

| Mô hình | `n_obs` (`skip_first=1`) | Mean | Std | `p_value` (`mean=0`) | `model_df` | Ljung–Box lag 10 (`Q` / `p`) | Ljung–Box lag 20 (`Q` / `p`) | Resid `ACF(12)` / `ACF(24)` | White Noise |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| **`ARIMA(1,1,1)`** | `162` | `0.2983` | `1.4045` | `0.0076` | `2` | `9.9423` / `0.2691` | `144.1567` / `1.01e-21` | `0.8400` / `0.6925` | `False` |
| `ARIMA(2,1,1)` | `162` | `0.2980` | `1.4045` | `0.0077` | `3` | `9.9676` / `0.1904` | `144.0927` / `3.49e-22` | `0.8402` / `0.6928` | `False` |

**Nhận xét:**
- Quan sát phần dư đầu tiên trước khi bỏ là `3.5266` (bằng đúng giá trị `train[0] = 3.5266`), khẳng định cần thiết phải áp dụng `skip_first = d = 1`.
- Trung bình phần dư của `ARIMA(1,1,1)` là `0.2983` (lệch dương nhẹ có ý nghĩa thống kê, `p = 0.0076`) do mô hình với `d = 1` mặc định `trend = "n"` không có drift trong khi dữ liệu có xu hướng tăng.
- Ở lag 1–10, tự tương quan ngắn hạn đã giảm mạnh (`ACF(1) = -0.0478`, Ljung–Box lag 10 có `p = 0.2691 ≥ 0.05`). Tuy nhiên tại lag 12 (`0.8400`) và lag 24 (`0.6925`) xuất hiện đỉnh mùa vụ cực lớn, làm Ljung–Box lag 20 bác bỏ mạnh giả thuyết nhiễu trắng (`p = 1.01 × 10⁻²¹ << 0.05`). **Phần dư không phải white noise.**

---

## 4. Dự báo trên tập Test & Đánh giá ARIMA

> **5W1H — Dự báo 41 bước và đánh giá MAE, RMSE, MAPE trên tập Test**
> - **What**: Đường dự báo 41 tháng từ `ARIMA(1,1,1)`, các chỉ số `MAE`, `RMSE`, `MAPE` và 5 thời điểm có sai số tuyệt đối lớn nhất.
> - **Why**: Đáp ứng `REQ-01-12`, `REQ-01-13` và cung cấp bằng chứng định lượng cho các câu hỏi (6)–(9).
> - **When**: Đo ngày 2026-12-28 trên tập test `2005-02-01` → `2008-06-01` (`n = 41`).
> - **Where**: [`02_train_test_forecast.png`](02_train_test_forecast.png), [`forecast_vs_actual.csv`](forecast_vs_actual.csv), [`evaluation_metrics.csv`](evaluation_metrics.csv), [`summary.json`](summary.json).
> - **Who**: Hoàng Văn Hưng — cho nhóm Lab 2 và giảng viên.
> - **How**: `arima_model.forecast_arima(selected_fit, steps=41, index=test.index)` (dự báo một lần, không cập nhật theo từng bước) và `metrics.compute_metrics(test, forecast)`.

![Train, Test thực tế và Forecast của ARIMA(1,1,1)](02_train_test_forecast.png)

| Chỉ số | Giá trị thực đo (`ARIMA(1,1,1)`) | Ý nghĩa / cách tính |
|---|---:|---|
| `MAE` | **`3.6667`** | $\frac{1}{n}\sum \|y_t - \hat{y}_t\|$ — sai số tuyệt đối trung bình (cùng đơn vị chuỗi gốc) |
| `RMSE` | **`4.6243`** | $\sqrt{\frac{1}{n}\sum (y_t - \hat{y}_t)^2}$ — căn trung bình bình phương sai số, phạt mạnh sai lệch lớn |
| `MAPE` | **`18.0387%`** | $\frac{100}{n}\sum \frac{\|y_t - \hat{y}_t\|}{\|y_t\|}$ — sai số phần trăm tuyệt đối trung bình |
| `RMSE / MAE` | `1.2611` | Tỷ lệ lớn hơn 1 phản ánh tồn tại nhiều sai lệch cực lớn ở các đỉnh mùa vụ |

**Top 5 thời điểm có sai lệch tuyệt đối lớn nhất ([`forecast_vs_actual.csv`](forecast_vs_actual.csv)):**

| Ngày | Thực tế (`actual`) | Dự báo (`forecast`) | Sai số (`actual - forecast`) | `|error|` | Sai số phần trăm (`%`) |
|---|---:|---:|---:|---:|---:|
| `2008-01-01` | `29.6654` | `17.5387` | `+12.1266` | `12.1266` | `40.88%` |
| `2007-01-01` | `28.0384` | `17.5387` | `+10.4996` | `10.4996` | `37.45%` |
| `2007-12-01` | `25.8061` | `17.5387` | `+8.2673` | `8.2673` | `32.04%` |
| `2007-11-01` | `25.2500` | `17.5387` | `+7.7113` | `7.7113` | `30.54%` |
| `2005-02-01` | `12.1546` | `18.6152` | `-6.4607` | `6.4607` | `53.15%` |

---

## 5. Trả lời 9 câu hỏi bắt buộc của Bài 5 (`REQ-01-14`)

1. **Vì sao không được shuffle dữ liệu chuỗi thời gian? Test set dùng để làm gì?**
   - Dữ liệu chuỗi thời gian có quan hệ phụ thuộc tuần tự theo thời gian ($Y_t$ phụ thuộc vào các giá trị quá khứ $Y_{t-1}, Y_{t-2}, \dots$ và chu kỳ mùa vụ 12 tháng). Nếu shuffle sẽ phá vỡ cấu trúc tự tương quan và gây **data leakage** (dùng dữ liệu tương lai để huấn luyện dự báo quá khứ).
   - **Test set** (`41` tháng cuối: `2005-02-01` → `2008-06-01`) hoàn toàn tách biệt khỏi quá trình chọn bậc và ước lượng tham số, dùng để đo lường khách quan sai số dự báo ngoài mẫu của mô hình.
2. **Ý nghĩa của `p, d, q` đã chọn?**
   - Mô hình được chọn là **`ARIMA(1, 1, 1)`**:
     - `p = 1`: thành phần tự hồi quy bậc 1 (`ar.L1 = 0.3322`), dùng biến động của tháng trước ngay liền kề để dự báo tháng hiện tại.
     - `d = 1`: lấy sai phân bậc 1 ($\Delta Y_t = Y_t - Y_{t-1}$) để loại bỏ xu hướng tăng và đạt trạng thái dừng trên tập train (`KPSS = 0.2847 < 0.463`).
     - `q = 1`: thành phần trung bình trượt bậc 1 (`ma.L1 = -0.8059`), dùng sai số dự báo của bước trước để hiệu chỉnh nhiễu ngắn hạn.
3. **Mô hình có hội tụ không?**
   - **Có.** Cả hai mô hình ứng viên `ARIMA(1,1,1)` (`AIC = 582.4674`, `BIC = 591.7301`) và `ARIMA(2,1,1)` (`AIC = 584.4601`, `BIC = 596.8105`) đều hội tụ (`converged = True`, `n_warnings = 0`).
4. **Residuals có phải white noise không?**
   - **Không.** Sau khi bỏ phần dư khởi tạo đầu tiên (`skip_first = 1`, `resid[0] = 3.5266`, còn `n = 162`), phần dư `ARIMA(1,1,1)` có `mean = 0.2983` (`t = 2.7031`, `p = 0.0076 < 0.05` do thiếu drift khi `d = 1, trend = "n"`). Kiểm định Ljung–Box (`model_df = 2`) cho `Q(10) = 9.9423` (`p = 0.2691 ≥ 0.05`) nhưng đến lag 20 vọt lên `Q(20) = 144.1567` (`p = 1.01 × 10⁻²¹ << 0.05`) vì phần dư vẫn còn tự tương quan mùa vụ rất mạnh tại lag 12 (`0.8400`) và lag 24 (`0.6925`), nên `is_white_noise = False`.
5. **Nếu residuals còn tự tương quan thì điều chỉnh gì?**
   - Vì tự tương quan tập trung ở các bội số chu kỳ 12 tháng (lag 12, 24, 36), việc tăng bậc `(p, q)` không mùa vụ không giải quyết được gốc rễ. Hướng điều chỉnh phù hợp là chuyển sang mô hình mùa vụ **SARIMA$(p,d,q)(P,D,Q)_{12}$** (bổ sung sai phân mùa vụ $D = 1, s = 12$ và các tham số mùa vụ $P, Q$ — triển khai ở Bài 6), đồng thời cân nhắc biến đổi ổn định phương sai (như biến đổi `log` vì biên độ phần dư tăng dần theo thời gian) và xem xét thành phần xu hướng/drift.
6. **Dự đoán có bám sát xu hướng không?**
   - **Không.** Vì `ARIMA(1,1,1)` có `d = 1`, `trend = "n"` (không drift) và không có thành phần mùa vụ, đường dự báo 41 bước giảm từ `18.6152` (2005-02) rồi phẳng ngang tại **`17.5387`**, không bám kịp xu hướng tăng tiếp tục (trung bình test `19.5119`, đỉnh `29.6654`) cũng như dao động mùa vụ 12 tháng của chuỗi thực tế.
7. **Sai lệch lớn nhất xảy ra ở đâu?**
   - **Lớn nhất theo giá trị tuyệt đối:** tại **`2008-01-01`** (đỉnh mùa vụ tháng 1 cuối chuỗi): thực tế `29.6654`, dự báo `17.5387`, sai lệch **`+12.1266`** (`40.88%`); kế tiếp là `2007-01-01` (`+10.4996`) và `2007-12-01` (`+8.2673`).
   - **Lớn nhất theo phần trăm:** tại **`2005-02-01`** (đáy mùa vụ tháng 2 đầu tập test): thực tế `12.1546`, dự báo `18.6152`, sai lệch `-6.4607` (**`53.15%`**). Sai lệch lớn nhất tập trung ở các đỉnh tháng 1 cuối chuỗi (dự báo thấp hơn thực tế) và đáy tháng 2 (dự báo cao hơn thực tế).
8. **Chỉ số nào nhạy với outlier nhất?**
   - **RMSE** nhạy với outlier và các sai lệch cực lớn nhất vì công thức bình phương sai số $(y_t - \hat{y}_t)^2$ trước khi lấy trung bình rồi căn bậc hai. Các điểm sai số lớn như tháng 1/2008 (`12.1266² = 147.06`) và tháng 1/2007 (`10.4996² = 110.24`) làm `RMSE = 4.6243` cao hơn hẳn `MAE = 3.6667` (`RMSE / MAE = 1.2611`). Trong khi đó MAE xử lý sai số tuyến tính, còn `MAPE = 18.0387%` nhạy khi giá trị thực tế $y_t$ nhỏ (như đáy tháng 2/2005).
9. **RMSE lớn hay nhỏ nói lên điều gì?**
   - RMSE có cùng đơn vị với chuỗi gốc (`value`), đo độ lớn trung bình có trọng số bậc hai của sai số dự báo. **RMSE nhỏ** cho thấy đường dự báo bám sát thực tế và hiếm có sai lệch lớn; **RMSE lớn** (đặc biệt khi chênh lệch rõ so với MAE) báo hiệu mô hình bỏ sót cấu trúc quan trọng hoặc phạm sai số rất lớn ở nhiều thời điểm cực trị. Với `RMSE = 4.6243` (~`23.70%` trung bình tập test `19.5119`, cao hơn `MAE` tới `0.9575` đơn vị), mô hình ARIMA không mùa vụ chưa đủ chính xác cho chuỗi có cả xu hướng lẫn mùa vụ mạnh như Dataset 1.

---

## 6. Giới hạn & bàn giao

- Phạm vi Bài 5 giữ nguyên mô hình ARIMA không mùa vụ trên chuỗi gốc Dataset 1 theo đúng [`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md); phần mùa vụ SARIMA thuộc `LAB2-EX6` ([`PHASE_02_SARIMA_ADVANCED.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md)).
- Các hàm `arima_model.fit_arima`, `arima_model.forecast_arima` và `diagnostics.residual_diagnostics` đã tuân thủ hợp đồng để Bài 6 tái sử dụng trực tiếp trên Dataset 2.
- Toàn bộ chỉ số trọng yếu (`train_size`, `test_size`, `models`, `selected_model`, `residuals`, `mae`, `rmse`, `mape`) đã được chuẩn hóa trong [`summary.json`](summary.json) để phục vụ báo cáo tổng hợp `LAB2-EX7` ([`PHASE_03_FINAL_REPORT.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_03_FINAL_REPORT.md)).
