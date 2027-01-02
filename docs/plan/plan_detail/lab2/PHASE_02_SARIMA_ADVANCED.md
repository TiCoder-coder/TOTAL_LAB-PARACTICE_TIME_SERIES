# PHASE_02_SARIMA_ADVANCED.md — Bài nâng cao: SARIMA trên dataset 2 và so sánh với ARIMA

- **Motivation/Background**: Phần nâng cao của đề dùng dataset 2 (AirPassengers, chu kỳ mùa vụ `s = 12`) để áp dụng quy trình tương tự Bài 1–5 nhưng có thêm sai phân mùa vụ và các tham số mùa vụ `(P, Q)`, rồi so sánh với ARIMA.
- **Purpose**: Đặc tả yêu cầu (`REQ-02-xx`), hợp đồng vào/ra của phần mở rộng module, đầu ra và tiêu chí nghiệm thu cho hạng mục `LAB2-EX6`.
- **Overview Pipeline**: Đọc phần "BÀI TẬP NÂNG CAO với mô hình SARIMA" của đề → 7 bước của đề thành 7 yêu cầu có mã → gán module, đầu ra và cách kiểm.
- **Detailed Plan**: §1 Phạm vi và yêu cầu; §2 Hợp đồng đầu vào/đầu ra; §3 Luồng thực thi; §4 Đặc tả kỹ thuật & edge case; §5 Liên kết.
- **References**: [`.agents/templates/PHASE_DOC_TEMPLATE.md`](../../../../.agents/templates/PHASE_DOC_TEMPLATE.md), [`.agents/rules/RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md), `statsmodels` (`SARIMAX`, `adfuller`, `acf`, `pacf`), `pandas`, `matplotlib`.
- **Created**: 2026-12-24T12:28:21+07:00
- **Last Updated**: 2026-12-29T12:30:00+07:00

`[STATUS: COMPLETED]`

### Metadata

- **Phase ID**: `PHASE-02`
- **Phase Name**: Bài nâng cao SARIMA (dataset 2)
- **Overview ID**: `LAB2-EX6`
- **Status**: Done
- **Người phụ trách**: người nhận `LAB2-EX6` (theo [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3.1); sở hữu `sarima_model` (gồm `compare_models`), `diagnostics.seasonal_lag_summary`, `visualization.plot_model_comparison`
- **Target Modules** (sẽ tạo trong `src/lab/lab_2/src/`): `sarima_model` (gồm `compare_models`); mở rộng `diagnostics` (`seasonal_lag_summary`) và `visualization` (`plot_model_comparison`); dùng `config_loader`, `data_loader`, `metrics`, `artifact_io`, `stationarity`, `arima_model`
- **Notebook** (sẽ tạo trong `src/lab/lab_2/notebook/`): `06_sarima_advanced`

---

## 1. SCOPE & OBJECTIVE

### 1.1 Background

Dataset 2 dùng lại AirPassengers gốc của Lab 1: 144 quan sát theo tháng, 1949-01 đến 1960-12, chu kỳ mùa vụ `s = 12`. Chia train/test theo tỷ lệ 80/20 (`split.test_ratio = 0.2`): 115 tháng train (1949-01 đến 1958-07) và 29 tháng test (1958-08 đến 1960-12). Đề gợi ý `s = 12`, `d = 1` (loại trend), `D = 1` (loại mùa vụ).

### 1.2 Yêu cầu

| Mã | Yêu cầu | Nguồn đề |
|---|---|---|
| `REQ-02-01` | Đọc AirPassengers gốc của Lab 1, vẽ chuỗi thời gian và nhận diện mùa vụ trên train. | "Vẽ chuỗi thời gian → nhận diện mùa vụ" |
| `REQ-02-02` | ADF trên chuỗi gốc, báo statistic, p-value, kết luận. Đề kỳ vọng "không dừng"; nếu số liệu thật cho kết luận khác thì báo đúng kết quả đo được và nêu rõ khác kỳ vọng. | "ADF chuỗi gốc → không dừng" |
| `REQ-02-03` | Sai phân thường (`d = 1`) và sai phân mùa vụ (`D = 1`, `s = 12`); vẽ chuỗi sau sai phân và chạy ADF trên chuỗi này. | "Sai phân thường + mùa vụ" |
| `REQ-02-04` | ACF/PACF của chuỗi đã sai phân; đọc các lag thấp để xác định `(p, q)` và các lag mùa vụ (12, 24, 36) để xác định `(P, Q)`. | "ACF/PACF → xác định (p, q, P, Q)" |
| `REQ-02-05` | Chia theo `split.test_ratio = 0.2`: train 115 tháng từ 1949-01 đến 1958-07, test 29 tháng từ 1958-08 đến 1960-12; giữ nguyên thứ tự. Chẩn đoán để chọn bậc và fit SARIMA `(p,d,q)(P,D,Q)s` chỉ trên train; ghi AIC, BIC và chẩn đoán phần dư. | "Fit SARIMA"; quy ước chia 80/20 |
| `REQ-02-06` | Từ cuối tập train (`1958-07`), dự báo một lần cho cả 29 tháng test (`1958-08` đến `1960-12`) và đánh giá bằng MAE, RMSE (kèm MAPE). | "Forecast & đánh giá (MAE, RMSE)" |
| `REQ-02-07` | So sánh SARIMA với ARIMA trên cùng dữ liệu, cùng cách chia train/test, cùng chỉ số; vẽ Train/Test/ARIMA/SARIMA trên một biểu đồ và lập bảng so sánh. | "So sánh với ARIMA" |

**Giả định cần xác nhận cho `REQ-02-07`** (điểm chưa chốt số 2 ở [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §6.1): đề không nói ARIMA nào. Plan này lấy ARIMA fit trên dataset 2 (cùng train/test), bậc `(p, d, q)` chọn từ ACF/PACF của chuỗi sai phân thường (không sai phân mùa vụ), vì so với ARIMA của dataset 1 thì số đo không so sánh được.

### 1.3 Tiêu chí nghiệm thu

- [ ] Notebook `06_sarima_advanced` chạy từ đầu đến cuối không lỗi.
- [ ] Mỗi `REQ-02-01` đến `REQ-02-07` có bằng chứng (ô notebook, tệp trong `results/`, hoặc test).
- [ ] Bảng so sánh có ít nhất hai dòng (ARIMA, SARIMA) với MAE, RMSE, MAPE trên cùng 29 tháng test (`1958-08` đến `1960-12`). Cả hai mô hình chọn bậc và fit trên cùng 115 tháng train.
- [ ] Kết luận so sánh (mô hình nào tốt hơn theo từng chỉ số) dựa trên bảng số liệu đã chạy.
- [ ] Tham số `s`, `d`, `D`, `(p,q,P,Q)`, tham số ADF được ghi trong `summary.json`.
- [ ] Test của phase qua.

**Không thuộc phạm vi:** biến đổi log hoặc Box-Cox (đề không yêu cầu; nếu thêm thì phải ghi rõ là mở rộng ngoài đề), auto-ARIMA, mô hình ngoài ARIMA/SARIMA.

### 1.4 Câu bắt buộc khi giao việc cho agent

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

---

## 2. INPUT & OUTPUT CONTRACTS

### 2.1 Phần mở rộng module

| Module | Hàm | Đầu vào | Đầu ra |
|---|---|---|---|
| `stationarity` | `difference_series(series, order, seasonal_period, seasonal_order)` (đã có ở [`PHASE_01`](PHASE_01_ARIMA_DATASET1.md) §2.1) | `order = 1`, `seasonal_period = 12`, `seasonal_order = 1` | `Series` sau sai phân thường và mùa vụ, mất `order + seasonal_period × seasonal_order` điểm đầu (13 điểm) |
| `diagnostics` | `seasonal_lag_summary(table, period, n_cycles)` | `table` từ `acf_pacf_table`; `period = 12`; `n_cycles = 3` | `DataFrame` cho lag 12, 24, 36: `lag`, `acf`, `pacf`, `acf_outside_ci`, `pacf_outside_ci` |
| `sarima_model` | `fit_sarima(train, order, seasonal_order)` | `order = (p, d, q)`; `seasonal_order = (P, D, Q, s)` | `dict`: `order`, `seasonal_order`, `aic`, `bic`, `converged`, `resid`, `result` |
| `sarima_model` | `forecast_sarima(fit, steps, index)` | như `forecast_arima` | `Series` dự báo, index trùng index test |
| `sarima_model` | `compare_models(rows)` | `rows`: `dict` tên mô hình → `dict` chỉ số (`mae`, `rmse`, `mape`) | `DataFrame` mỗi dòng một mô hình, sắp theo `rmse` tăng dần |
| `visualization` | `plot_model_comparison(train, test, forecasts)` | `forecasts`: `dict` tên mô hình → `Series` | `Figure` Train, Test và các đường dự báo |

### 2.2 Đầu ra `results/exercise_6_sarima_advanced/`

| Loại | Nội dung |
|---|---|
| Biểu đồ `.png` | chuỗi gốc và mùa vụ; chuỗi sau sai phân thường + mùa vụ; ACF/PACF; phần dư SARIMA; so sánh Train/Test/ARIMA/SARIMA |
| Bảng `.csv` | kết quả ADF (gốc và sau sai phân); bảng ACF/PACF và `seasonal_lag_summary`; bảng so sánh mô hình |
| `summary.json` | `dataset_path`, `n_obs`, `start`, `end`, `freq`, `period`, `d`, `D`, ADF gốc và sau sai phân trên train (`statistic`, `p_value`, `is_stationary`, tham số), `order`, `seasonal_order`, `aic`, `bic`, `converged`, `residuals`, chỉ số của ARIMA và SARIMA, `train_size`, `test_size`, `train_start`, `train_end`, `test_start`, `test_end` |
| `REPORT.md` | kết quả 7 bước, bảng so sánh, kết luận so sánh (theo [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md)) |

---

## 3. EXECUTION PIPELINE

```text
config.yaml ─► data_loader (AirPassengers Lab 1) ─► chia theo seasonal.test_start
  train ─► plot_series                                                              [REQ-02-01]
        ─► run_adf (chuỗi gốc của train)                                             [REQ-02-02]
        ─► difference_series (d=1, D=1, s=12) ─► run_adf                             [REQ-02-03]
        ─► acf_pacf_table ─► seasonal_lag_summary ─► (p,q,P,Q)                         [REQ-02-04]
        ─► fit_sarima ─► residual_diagnostics                                        [REQ-02-05]
        ─► fit_arima (bậc từ chuỗi train sai phân thường)                             [REQ-02-07]
  mô hình đã fit ─► forecast_sarima / forecast_arima (12 bước)                        [REQ-02-06/07]
  dự báo + test 1960 ─► metrics ─► compare_models ─► plot_model_comparison             [REQ-02-06/07]
  kết quả ─► artifact_io ─► REPORT.md
```

Lệnh kiểm tra phase (sẽ tạo sau khi có code):

```bash
python -m pytest src/lab/lab_2/__tests__ -q
```

---

## 4. TECHNICAL SPECIFICATION & EDGE CASES

**Tham số** (từ [`PHASE_00_INFRASTRUCTURE.md`](PHASE_00_INFRASTRUCTURE.md) §2.1): `seasonal.period = 12`, `seasonal.d = 1`, `seasonal.D = 1`, `adf.*`, `acf_pacf.nlags = 40`, `split.test_ratio = 0.2`. Với 144 quan sát: 115 train và 29 test.

**Quy tắc kỹ thuật:**

- SARIMA nhận chuỗi **gốc** của train; `d` và `D` được thực hiện bên trong mô hình.
- `(p, q)` đọc từ các lag thấp (1 đến 11); `(P, Q)` đọc từ các lag mùa vụ 12, 24, 36. Mọi đề xuất phải kèm giải thích dựa trên biểu đồ và bảng.
- `skip_first` khi chẩn đoán phần dư là `d + D × s = 13` quan sát đầu.
- Chia theo tỷ lệ 80/20 trước khi chạy ADF, sai phân và ACF/PACF phục vụ chọn bậc. Giá trị thực trên tập test (29 tháng) chỉ dùng để đối chiếu dự báo đã tạo.
- Cả ARIMA và SARIMA dự báo 29 bước một lần từ cuối tập train (`1958-07`), với index tháng trùng tập test.

**Edge case và lỗi hay gặp:**

| Tình huống | Hành vi mong đợi |
|---|---|
| AIC/BIC giữa ARIMA và SARIMA | Không so trực tiếp: hai mô hình có bậc sai phân khác nhau (SARIMA có `D = 1`), nên khớp trên dữ liệu khác nhau. So sánh mô hình chỉ dựa trên chỉ số dự báo trên test. |
| Số quan sát train còn lại sau sai phân thường + mùa vụ | 102 điểm (115 − 13); `nlags = 40` vẫn nhỏ hơn n/2 cho ACF/PACF. |
| Train 115 điểm với bậc mùa vụ lớn | Ưu tiên bậc nhỏ; nếu mô hình không hội tụ thì ghi `converged = False` và nêu trong báo cáo. |
| SARIMA fit chậm hoặc cảnh báo hội tụ | Không tắt cảnh báo; ghi nhận trong `summary.json` và báo cáo. |
| ADF trên chuỗi gốc cho kết luận khác kỳ vọng của đề | Báo kết quả đo được kèm tham số ADF, nêu rõ khác kỳ vọng; không sửa số liệu để khớp. |
| Index dự báo không trùng index test | Test kiểm tra điều này cho cả `forecast_arima` và `forecast_sarima`. |

**Kiểm thử bắt buộc** (tối thiểu):

- `difference_series` với `order = 1`, `seasonal_period = 12`, `seasonal_order = 1` trên chuỗi tổng hợp có mùa vụ: đúng độ dài (mất 13 điểm) và loại được thành phần mùa vụ.
- `seasonal_lag_summary` trả đúng các lag 12, 24, 36.
- Kiểm tra 115 tháng train kết thúc tại `1958-07-01`, 29 tháng test liên tục từ `1958-08-01` đến `1960-12-01` và không giao nhau.
- `fit_sarima` trả đủ khóa; `forecast_sarima` có index trùng test.
- `compare_models` sắp xếp đúng và đủ cột.
- Đầu ra: `results/exercise_6_sarima_advanced/` có đủ tệp ở §2.2; notebook smoke chạy sạch lỗi.

---

## 5. ASSOCIATED LINKS

- Plan overview: [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
- Các phase liên quan: [`PHASE_00_INFRASTRUCTURE.md`](PHASE_00_INFRASTRUCTURE.md), [`PHASE_01_ARIMA_DATASET1.md`](PHASE_01_ARIMA_DATASET1.md), [`PHASE_03_FINAL_REPORT.md`](PHASE_03_FINAL_REPORT.md).
- Khung thư mục Lab 2: [`src/lab/lab_2/README.md`](../../../../src/lab/lab_2/README.md).
- Plan before process (sẽ tạo): `docs/plan/plan_before_process/lab2/`, map từng `REQ-02-xx` theo Rule 014 của [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md).
