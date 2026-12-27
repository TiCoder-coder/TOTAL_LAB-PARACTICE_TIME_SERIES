# PHASE_01_ARIMA_DATASET1.md — Bài 1–5: EDA, kiểm định ADF, sai phân, ACF/PACF và ARIMA trên dataset 1

- **Motivation/Background**: Bài 1–5 của đề cùng làm việc trên dataset 1 và hợp lại thành quy trình chuẩn bị rồi đánh giá một mô hình ARIMA. Cần một đặc tả duy nhất để các module (`stationarity`, `diagnostics`, `arima_model`, `visualization`) có giao diện thống nhất và mọi câu hỏi của đề đều được trả lời bằng số liệu thật.
- **Purpose**: Đặc tả yêu cầu (`REQ-01-xx`) của Bài 1–5 theo đúng đề, hợp đồng vào/ra của các module liên quan, đầu ra bắt buộc và tiêu chí nghiệm thu, cho hạng mục `LAB2-EX1` đến `LAB2-EX5`.
- **Overview Pipeline**: Đọc đề `excercise_stats_models.pdf` → mỗi gạch đầu dòng nhiệm vụ và mỗi câu hỏi của đề thành một yêu cầu có mã → gán module, đầu ra và cách kiểm.
- **Detailed Plan**: §1 Phạm vi, yêu cầu theo bài và câu hỏi bắt buộc; §2 Hợp đồng đầu vào/đầu ra của module và đầu ra từng bài; §3 Luồng thực thi; §4 Đặc tả kỹ thuật & edge case; §5 Liên kết.
- **References**: [`.agents/templates/PHASE_DOC_TEMPLATE.md`](../../../../.agents/templates/PHASE_DOC_TEMPLATE.md), [`.agents/rules/NOTEBOOK_HEADER_CONVENTION.md`](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [`.agents/rules/RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md), `statsmodels` (`adfuller`, `acf`, `pacf`, `ARIMA`, `acorr_ljungbox`), `pandas`, `matplotlib`.
- **Created**: 2026-12-24T12:28:21+07:00
- **Last Updated**: 2026-12-27T16:18:00+07:00

`[STATUS: IN PROGRESS]`

### Metadata

- **Phase ID**: `PHASE-01`
- **Phase Name**: Bài 1–5 trên dataset 1 (ARIMA)
- **Overview ID**: `LAB2-EX1`, `LAB2-EX2`, `LAB2-EX3`, `LAB2-EX4`, `LAB2-EX5`
- **Status**: In Progress (Bài 1 `[X]`; Bài 2–5 `[ ]`)
- **Người phụ trách**: Bài 1 **Trương Hoài Tú** (kèm `LAB2-INF`); Bài 2–5 mỗi bài một người, xem bảng ở §1.5 (theo [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3.1)
- **Target Modules** (trong `src/lab/lab_2/`): `src/stationarity`, `src/diagnostics`, `src/arima_model`, `src/visualization`; dùng thêm `src/config_loader`, `src/data_loader`, `src/metrics`, `utils` từ [`PHASE_00_INFRASTRUCTURE.md`](PHASE_00_INFRASTRUCTURE.md) (đã hoàn thành)
- **Notebook** (trong `src/lab/lab_2/notebook/`): `01_eda_dataset1` `[X]`, `02_adf_original_series`, `03_differencing_adf`, `04_acf_pacf_order`, `05_arima_forecast_evaluation`

---

## 1. SCOPE & OBJECTIVE

### 1.1 Background

Dataset 1 là chuỗi theo tháng (204 quan sát, 1991-07 đến 2008-06). Đề yêu cầu: nhận diện chuỗi dừng/không dừng, thực hiện và diễn giải kiểm định ADF, xác định `d`, kết hợp ADF với ACF/PACF để đề xuất `(p, d, q)`, rồi chia train/test, fit ARIMA, chẩn đoán phần dư, dự báo và đánh giá.

### 1.2 Yêu cầu theo bài

Cột "Nguồn đề" trích nhiệm vụ của đề. Mỗi yêu cầu tương ứng một ô trong notebook hoặc một hàm trong module.

| Mã | Bài | Yêu cầu | Nguồn đề |
|---|---|---|---|
| `REQ-01-01` | 1 | Load dataset 1 bằng `data_loader`. | "Load dữ liệu" |
| `REQ-01-02` | 1 | Chuỗi dùng `DatetimeIndex` làm index. | "Chuyển date thành index thời gian" |
| `REQ-01-03` | 1 | Vẽ đồ thị chuỗi thời gian. | "Vẽ đồ thị chuỗi thời gian" |
| `REQ-01-04` | 2 | Chạy ADF trên chuỗi gốc, báo ADF statistic, p-value, kết luận dừng/không dừng. | "Giá trị ADF statistic / p-value / Kết luận" |
| `REQ-01-05` | 3 | Sai phân bậc 1 và vẽ lại chuỗi sau sai phân. | "Sai phân bậc 1 / Vẽ lại đồ thị" |
| `REQ-01-06` | 3 | Chạy ADF lần 2 trên chuỗi sai phân; xác định `d`. | "Kiểm định ADF lần 2", "Giá trị d" |
| `REQ-01-07` | 4 | Vẽ ACF và PACF của chuỗi đã dừng. | "Vẽ ACF và PACF của chuỗi đã dừng" |
| `REQ-01-08` | 4 | Đề xuất `(p, d, q)` từ vị trí cắt cụt của ACF/PACF. | "Đề xuất (p, d, q)" |
| `REQ-01-09` | 5 | Chia train 80% / test 20%, giữ nguyên thứ tự thời gian, không shuffle. | "Chia dữ liệu… không shuffle" |
| `REQ-01-10` | 5 | Fit 1–2 mô hình ARIMA trên train; ghi AIC và BIC. | "Fit mô hình… ghi lại AIC và BIC" |
| `REQ-01-11` | 5 | Chẩn đoán phần dư: vẽ residuals theo thời gian, ACF của residuals; kiểm tra mean ≈ 0 và tự tương quan. | "Residual Diagnostics" |
| `REQ-01-12` | 5 | Dự đoán trên test; vẽ Train, Test (thực tế), Forecast. | "Dự đoán… Vẽ đồ thị" |
| `REQ-01-13` | 5 | Đánh giá bằng MAE, RMSE, MAPE. | "Chỉ số đánh giá bắt buộc" |
| `REQ-01-14` | 1–5 | Trả lời đủ các câu hỏi ở §1.3, mỗi câu dẫn số liệu thật từ kết quả đã chạy. | "Câu hỏi cần trả lời" |

### 1.3 Câu hỏi bắt buộc (nguyên văn theo đề)

| Bài | Câu hỏi |
|---|---|
| 1 | (1) Chuỗi có xu hướng không? (2) Có dấu hiệu mùa vụ không? (3) Chuỗi có khả năng dừng không? |
| 2 | (1) H₀ của ADF là gì? (2) p-value cho biết điều gì? (3) Chuỗi có dừng không? |
| 3 | (1) Sau sai phân, chuỗi đã dừng chưa? (2) Giá trị `d` trong ARIMA là bao nhiêu? |
| 4 | (1) ACF cắt cụt ở lag nào? (2) PACF cắt cụt ở lag nào? (3) Gợi ý mô hình ARIMA(p,d,q)? |
| 5 | (1) Vì sao không được shuffle dữ liệu chuỗi thời gian? Test set dùng để làm gì? (2) Ý nghĩa của `p, d, q` đã chọn? (3) Mô hình có hội tụ không? (4) Residuals có phải white noise không? (5) Nếu residuals còn tự tương quan thì điều chỉnh gì? (6) Dự đoán có bám sát xu hướng không? (7) Sai lệch lớn nhất xảy ra ở đâu? (8) Chỉ số nào nhạy với outlier nhất? (9) RMSE lớn hay nhỏ nói lên điều gì? |

### 1.4 Tiêu chí nghiệm thu

- [x] 5 notebook chạy từ đầu đến cuối không lỗi; đường dẫn máy cá nhân không xuất hiện trong output — **Bài 1 `[X]`** ([`01_eda_dataset1.ipynb`](../../../../src/lab/lab_2/notebook/01_eda_dataset1.ipynb), 6 code cell / 0 lỗi / 3 ảnh inline); Bài 2–5 `[ ]`.
- [x] `REQ-01-01` đến `REQ-01-03` có bằng chứng: ô notebook, tệp trong `results/exercise_1_eda/`, và test — Bài 1 `[X]`; `REQ-01-04` đến `REQ-01-14` `[ ]`.
- [x] Mọi kết luận trong notebook và `REPORT.md` của Bài 1 lấy từ số liệu đã chạy ([`summary.json`](../../../../src/lab/lab_2/results/exercise_1_eda/summary.json)); Bài 2–5 `[ ]`.
- [ ] Tham số ADF dùng để ra kết luận được ghi trong `summary.json` (thuộc Bài 2–3).
- [x] Test module và test đầu ra của Bài 1 qua (toàn Lab 2: `34 passed`); Bài 2–5 `[ ]`.

**Không thuộc phạm vi:** mô hình mùa vụ SARIMA (xem [`PHASE_02_SARIMA_ADVANCED.md`](PHASE_02_SARIMA_ADVANCED.md)); tối ưu tham số tự động (auto-ARIMA); báo cáo tổng hợp.

### 1.5 Phân công theo bài

Mỗi bài do một người phụ trách, tự viết hàm, test, notebook và `REPORT.md` của bài đó. Bảng dưới khớp với [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3.1; người phụ trách điền ở overview.

| Bài | Mã overview | Hàm sở hữu | Notebook | Thư mục `results/` |
|---|---|---|---|---|
| 1 | `LAB2-EX1` | `visualization.plot_series` (kèm hạ tầng ở [`PHASE_00`](PHASE_00_INFRASTRUCTURE.md)) | `01_eda_dataset1` `[X]` | `exercise_1_eda/` `[X]` |
| 2 | `LAB2-EX2` | `stationarity.run_adf` | `02_adf_original_series` | `exercise_2_adf_original/` |
| 3 | `LAB2-EX3` | `stationarity.difference_series`, `stationarity.select_differencing_order` | `03_differencing_adf` | `exercise_3_differencing/` |
| 4 | `LAB2-EX4` | `diagnostics.acf_pacf_table`, `diagnostics.find_cutoff_lag`, `visualization.plot_acf_pacf` | `04_acf_pacf_order` | `exercise_4_acf_pacf/` |
| 5 | `LAB2-EX5` | `arima_model` (`split_train_test`, `fit_arima`, `forecast_arima`), `diagnostics.residual_diagnostics`, `visualization.plot_residual_diagnostics`, `visualization.plot_forecast` | `05_arima_forecast_evaluation` | `exercise_5_arima/` |

Mỗi module là một package; mỗi người chỉ thêm hoặc sửa file con của mình để tránh xung đột khi merge.

### 1.6 Câu bắt buộc khi giao việc cho agent

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

---

## 2. INPUT & OUTPUT CONTRACTS

### 2.1 Module `stationarity`

| Hàm | Đầu vào | Đầu ra |
|---|---|---|
| `run_adf(series, alpha, regression, autolag, maxlag)` | `Series` không có `NaN`; tham số lấy từ `adf.*` | `dict`: `statistic`, `p_value`, `used_lag`, `n_obs`, `critical_values` (`1%`, `5%`, `10%`), `is_stationary` (`p_value < alpha`), `regression`, `autolag`, `null_hypothesis` |
| `difference_series(series, order, seasonal_period, seasonal_order)` | `Series`; `order` ≥ 0; mặc định không sai phân mùa vụ | `Series` đã sai phân, bỏ các điểm đầu bị `NaN` |
| `select_differencing_order(series, alpha, max_d, regression, autolag, maxlag)` | `Series`; `max_d` từ `adf.max_d` | `(d, bảng)`: `d` nhỏ nhất làm ADF có `p_value < alpha` (hoặc `None` nếu đến `max_d` vẫn chưa dừng); bảng `DataFrame` gồm `d`, `statistic`, `p_value`, `is_stationary` cho từng `d` đã thử |

### 2.2 Module `diagnostics`

| Hàm | Đầu vào | Đầu ra |
|---|---|---|
| `acf_pacf_table(series, nlags, alpha)` | `Series` đã dừng; `nlags` < n/2 | `DataFrame`: `lag`, `acf`, `pacf`, `acf_outside_ci`, `pacf_outside_ci`; kèm ngưỡng tin cậy |
| `find_cutoff_lag(outside_flags)` | Dãy cờ `outside_ci` theo lag 1, 2, … | `int`: số lag liên tiếp nằm ngoài ngưỡng tính từ lag 1; bằng 0 nếu lag 1 đã nằm trong ngưỡng |
| `residual_diagnostics(resid, skip_first, ljung_box_lags, alpha)` | Phần dư của mô hình; `skip_first` = số quan sát đầu bị bỏ | `dict`: `mean`, `std`, `ljung_box` (`lag` → `lb_stat`, `lb_pvalue`), `is_white_noise` (mọi `lb_pvalue ≥ alpha`) |

`find_cutoff_lag` chỉ là công cụ hỗ trợ đọc biểu đồ. Đề xuất `(p, q)` cuối cùng phải được giải thích trong notebook, dựa trên biểu đồ và bảng.

### 2.3 Module `arima_model`

| Hàm | Đầu vào | Đầu ra |
|---|---|---|
| `split_train_test(series, test_ratio)` | `Series`; `test_ratio` từ `split.test_ratio` | `(train, test)`; `n_train = floor(n × (1 − test_ratio))`; giữ thứ tự, không xáo trộn |
| `fit_arima(train, order)` | `train`; `order = (p, d, q)` | `dict`: `order`, `aic`, `bic`, `converged` (từ `mle_retvals`), `resid`, `result` (đối tượng đã fit) |
| `forecast_arima(fit, steps, index)` | kết quả `fit_arima`; `steps = len(test)`; `index` = index của test | `Series` dự báo nhiều bước một lần, có index trùng index của test |

### 2.4 Module `visualization`

Mỗi hàm trả về `matplotlib.figure.Figure`, không tự lưu file (việc lưu/tải thuộc `utils`).

| Hàm | Nội dung |
|---|---|
| `plot_series(series, title)` | Đường chuỗi thời gian (Bài 1, Bài 3). |
| `plot_acf_pacf(table, nlags)` | ACF và PACF cạnh nhau, kèm dải tin cậy (Bài 4). |
| `plot_residual_diagnostics(resid, nlags)` | Phần dư theo thời gian và ACF của phần dư (Bài 5). |
| `plot_forecast(train, test, forecast)` | Ba đường Train, Test (thực tế), Forecast (Bài 5). |

### 2.5 Đầu ra theo từng bài

Mỗi thư mục có: biểu đồ `NN_<mô tả>.png`, bảng `.csv`, `summary.json`, `REPORT.md` (nêu mục tiêu, số liệu, trả lời câu hỏi của bài, theo [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md)).

| Bài | Thư mục `results/` | Biểu đồ | Bảng | Các khóa chính của `summary.json` |
|---|---|---|---|---|
| 1 | `exercise_1_eda/` | chuỗi gốc | thống kê mô tả | `n_obs`, `start`, `end`, `freq` |
| 2 | `exercise_2_adf_original/` | (không bắt buộc) | kết quả ADF | `statistic`, `p_value`, `used_lag`, `critical_values`, `is_stationary`, `regression`, `autolag` |
| 3 | `exercise_3_differencing/` | chuỗi sau sai phân | ADF theo từng `d` | `d`, bảng ADF theo `d`, tham số ADF |
| 4 | `exercise_4_acf_pacf/` | ACF/PACF | `acf_pacf_table` | `nlags`, `acf_cutoff`, `pacf_cutoff`, `proposed_orders` |
| 5 | `exercise_5_arima/` | phần dư, Train/Test/Forecast | AIC/BIC các mô hình, dự báo, chỉ số | `train_size`, `test_size`, từng mô hình: `order`, `aic`, `bic`, `converged`; `mae`, `rmse`, `mape`; `residuals` (`mean`, `ljung_box`) |

---

## 3. EXECUTION PIPELINE

```text
config.yaml ─► data_loader ─► [Bài 1] plot_series
                           ─► [Bài 2] run_adf
                           ─► [Bài 3] difference_series ─► run_adf ─► select_differencing_order (d)
                           ─► [Bài 4] acf_pacf_table ─► find_cutoff_lag ─► plot_acf_pacf ─► đề xuất (p, d, q)
                           ─► [Bài 5] split_train_test ─► fit_arima ─► residual_diagnostics
                                                       ─► forecast_arima ─► metrics ─► plot_forecast
                           ─► utils (png, csv, summary.json) ─► REPORT.md
```

Lệnh kiểm tra phase (từ gốc repo, sẽ tạo sau khi có code):

```bash
python -m pytest src/lab/lab_2 -q
# 35 passed (Bài 1 + LAB2-INF)
```

---

## 4. TECHNICAL SPECIFICATION & EDGE CASES

**Tham số** (lấy từ [`PHASE_00_INFRASTRUCTURE.md`](PHASE_00_INFRASTRUCTURE.md) §2.1): `adf.alpha = 0.05`, `adf.regression = c`, `adf.autolag = AIC`, `adf.max_d = 2`, `acf_pacf.nlags = 40`, `split.test_ratio = 0.2`, `arima.candidates = [[1,1,1],[2,1,1]]`, `diagnostics.ljung_box_lags = [10, 20]`.

**Quy tắc kỹ thuật:**

- ADF: H₀ là chuỗi có nghiệm đơn vị (không dừng); `p_value < alpha` thì bác bỏ H₀ và kết luận dừng.
- ARIMA nhận chuỗi **gốc** của train; sai phân được thực hiện bên trong mô hình qua `d`. Mô hình không được fit trên chuỗi đã sai phân thủ công.
- Dự báo: một lần cho toàn bộ tập test (`steps = len(test)`), không cập nhật theo từng bước.
- Với `d = 0`, statsmodels thêm hằng số mặc định; với `d ≥ 1` thì không. Ghi nhận trong `summary.json`.
- Mô hình ứng viên mặc định theo ví dụ của đề; nếu ACF/PACF thực tế gợi ý khác, thay bằng ứng viên phù hợp và nêu lý do trong notebook.

**Edge case và lỗi hay gặp:**

| Tình huống | Hành vi mong đợi |
|---|---|
| Kết luận ADF đổi theo `regression`, `autolag` hoặc `maxlag` | Ghi tham số đã dùng vào `summary.json` và `REPORT.md`; p-value sát `alpha` thì nêu rõ là sát ngưỡng và dẫn thêm bằng chứng từ biểu đồ. |
| Chuỗi hằng hoặc quá ngắn cho ADF | `run_adf` ném lỗi nêu rõ, không trả kết quả vô nghĩa. |
| Phần dư quan sát đầu rất lớn khi `d ≥ 1` (quan sát đầu bằng đúng giá trị đầu của chuỗi do khởi tạo) | `residual_diagnostics` bỏ `skip_first = d` phần dư đầu khi tính mean, ACF và Ljung-Box; ghi rõ trong báo cáo. Đã kiểm trên dữ liệu mô phỏng: phần dư đầu của `d = 1` bằng giá trị đầu chuỗi. |
| AIC/BIC của các mô hình có `d` khác nhau | Không so sánh trực tiếp, vì hai mô hình khớp trên dữ liệu khác nhau. Chỉ so AIC/BIC giữa các mô hình cùng `d`. |
| Mô hình không hội tụ | Ghi cờ `converged = False` vào `summary.json` và nêu trong báo cáo; không âm thầm bỏ qua cảnh báo. |
| `nlags` ≥ n/2 khi tính PACF | statsmodels ném `ValueError`; `acf_pacf_table` kiểm trước và báo lỗi nêu giới hạn. |
| ACF/PACF trên chuỗi sai phân mất các điểm đầu | `nlags` lấy theo độ dài chuỗi sau sai phân. |
| MAPE khi test có giá trị 0 | Xem `metrics` ở [`PHASE_00_INFRASTRUCTURE.md`](PHASE_00_INFRASTRUCTURE.md) §4. |
| Index dự báo không trùng index của test | `forecast_arima` bảo đảm index dự báo trùng test; test kiểm điều này. |

**Kiểm thử bắt buộc** (tối thiểu):

- `stationarity`: chuỗi random walk cho `is_stationary = False`; chuỗi nhiễu trắng cho `True`; `d = 1` với random walk; `difference_series` đúng độ dài.
- `diagnostics`: `find_cutoff_lag` trên cờ giả lập; `residual_diagnostics` trên nhiễu trắng cho `is_white_noise = True`.
- `arima_model`: `split_train_test` giữ thứ tự và đúng kích thước (204 → 163 train, 41 test); `fit_arima` trả đủ khóa; index dự báo trùng test.
- Đầu ra: mỗi `results/exercise_N_*` có đủ tệp liệt kê ở §2.5 và `summary.json` có đủ khóa.
- Notebook smoke: 5 notebook chạy sạch lỗi.

---

## 5. ASSOCIATED LINKS

- Plan overview: [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
- Phase hạ tầng: [`PHASE_00_INFRASTRUCTURE.md`](PHASE_00_INFRASTRUCTURE.md); phase tiếp theo: [`PHASE_02_SARIMA_ADVANCED.md`](PHASE_02_SARIMA_ADVANCED.md), [`PHASE_03_FINAL_REPORT.md`](PHASE_03_FINAL_REPORT.md).
- Khung thư mục Lab 2: [`src/lab/lab_2/README.md`](../../../../src/lab/lab_2/README.md).
- Plan before process cho Bài 1 (đã lập, Human duyệt 2026-12-27): [`LAB2_INF_EX1_PREPROCESS_PLAN.md`](../../plan_before_process/lab2/LAB2_INF_EX1_PREPROCESS_PLAN.md), map `REQ-01-01`–`REQ-01-03` sang bước, module, test và output (Rule 014 của [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md)). Các bài 2–5 sẽ lập plan riêng khi triển khai.
- Báo cáo kiểm định: [`results/exercise_1_eda/REPORT.md`](../../../../src/lab/lab_2/results/exercise_1_eda/REPORT.md), [`CODE_BASE_AUDIT.md`](../../../../docs/description&report/labs/lab2/CODE_BASE_AUDIT.md).
