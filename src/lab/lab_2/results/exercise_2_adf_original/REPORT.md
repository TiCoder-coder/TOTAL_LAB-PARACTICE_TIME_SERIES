# Lab 2 — Bài 2: Kiểm định ADF trên chuỗi gốc

- **Motivation/Background**: Bài 1 (EDA) mới chỉ đánh giá sơ bộ khả năng dừng của dataset 1 qua rolling statistics và ACF. Bài 2 dùng kiểm định ADF (Augmented Dickey-Fuller) để kết luận chính thức về tính dừng của chuỗi gốc, làm tiền đề xác định bậc sai phân `d` ở Bài 3.
- **Purpose**: Báo cáo kết quả `LAB2-EX2` (`REQ-01-04`): ADF statistic, p-value, giá trị tới hạn, kết luận dừng/không dừng và trả lời đủ 3 câu hỏi của đề với ngữ cảnh 5W1H.
- **Overview Pipeline**: [`config/config.yaml`](../../config/config.yaml) → [`config_loader`](../../src/config_loader/__init__.py) → [`data_loader`](../../src/data_loader/__init__.py) → [`stationarity.run_adf`](../../src/stationarity/__init__.py) → [`02_adf_original_series.ipynb`](../../notebook/02_adf_original_series.ipynb) → [`adf_result.csv`](adf_result.csv) + [`summary.json`](summary.json) + [`REPORT.md`](REPORT.md).
- **Detailed Plan**: §0 Cách chạy · §1 Cơ sở lý thuyết (Chương 3) · §2 Kết quả ADF (5W1H) · §3 Trả lời 3 câu hỏi của đề · §4 Phạm vi & liên kết.
- **References**: [`LAB2-PLAN.MD`](../../../../../docs/plan/plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`RESULTS_REPORTING.md`](../../../../../.agents/rules/RESULTS_REPORTING.md), [`NOTEBOOK_HEADER_CONVENTION.md`](../../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), `chapter3_part1.pdf` (Chương 3, tr. 15), `statsmodels.tsa.stattools.adfuller`.
- **Created**: 2026-12-27T17:15:00+07:00
- **Last Updated**: 2026-12-27T17:15:00+07:00

[STATUS: COMPLETED]

---

## 0. Cách chạy

```powershell
pip install -r src/lab/lab_2/requirements.txt
python -m nbconvert --to notebook --execute --inplace src/lab/lab_2/notebook/02_adf_original_series.ipynb
python -m pytest src/lab/lab_2 -q
```

Notebook nộp bài: [`02_adf_original_series.ipynb`](../../notebook/02_adf_original_series.ipynb) (đã thực thi, có output).

---

## 1. Cơ sở lý thuyết (Chương 3, mục "Kiểm định ADF", tr. 15)

| Khái niệm | Nội dung theo tài liệu |
|---|---|
| Mục đích | Xác định chuỗi thời gian dừng (stationary) hay không dừng (non-stationary). Chuỗi dừng có trung bình, phương sai và cấu trúc tự tương quan không đổi theo thời gian; đây là điều kiện tiên quyết của AR, MA, ARMA. |
| H₀ | Chuỗi **có nghiệm đơn vị (unit root)** → **không dừng**. H₁: chuỗi dừng. |
| Test Statistic | Càng âm thì khả năng chuỗi dừng càng cao; nếu nhỏ hơn critical value 5% → kết luận dừng với độ tin cậy 95%. |
| p-value | `p-value <= 0.05` → bác bỏ H₀, chuỗi dừng; `p-value > 0.05` → không bác bỏ H₀, chuỗi không dừng (có nghiệm đơn vị). |
| Hàm Python | `statsmodels.tsa.stattools.adfuller`, gọi qua [`stationarity.run_adf`](../../src/stationarity/adf.py). |

---

## 2. Kết quả ADF trên chuỗi gốc (5W1H)

> **5W1H — Kiểm định ADF trên chuỗi gốc dataset 1**
> - **What**: ADF statistic, p-value, used_lag, n_obs và các giá trị tới hạn 1%/5%/10% trên toàn bộ 204 quan sát gốc (`a10.csv`, `1991-07-01` → `2008-06-01`, freq `MS`), chưa sai phân.
> - **Why**: Trả lời `REQ-01-04` và 3 câu hỏi của Bài 2; quyết định chính thức chuỗi có dừng hay không để làm căn cứ chọn bậc sai phân `d` ở Bài 3.
> - **When**: Đo ngày 2026-12-27, lần thực thi cuối cùng của notebook; `random_seed = 42` từ config (không dùng RNG cho ADF); `alpha = 0.05`.
> - **Where**: [`summary.json`](summary.json), [`adf_result.csv`](adf_result.csv), [`02_adf_original_series.ipynb`](../../notebook/02_adf_original_series.ipynb); chạy local Python 3.13.2 (statsmodels 0.15.0), CPU.
> - **Who**: Lab 2 — `LAB2-EX2` — cho nhóm Lab 2 và giảng viên.
> - **How**: `stationarity.run_adf(series, alpha=0.05, regression="c", autolag="AIC", maxlag=None)` → `adfuller(..., result_object=False)`; dữ liệu nạp cache-first bởi `data_loader.load_series(config, "dataset1")`, không shuffle, không nội suy, không sửa raw data; không dùng train/test split (kiểm định trên toàn chuỗi gốc).

| Chỉ số | Giá trị thực đo | Ý nghĩa / cách tính |
|---|---:|---|
| `ADF statistic` | `3.145186` | Giá trị t của hồi quy ADF; dương và lớn hơn mọi ngưỡng tới hạn → ủng hộ H₀ (có nghiệm đơn vị) |
| `p-value` | `1.000000` | `> alpha = 0.05` → không bác bỏ H₀ |
| `used_lag` | `15` | Số lag bổ sung do `autolag = "AIC"` chọn tự động |
| `n_obs_adf` | `188` | Số quan sát hiệu lực sau khi bỏ 16 điểm đầu (204 − 15 − 1) |
| `Critical Value 1%` | `-3.465620` | `3.145186 > -3.465620` → không bác bỏ H₀ ở 1% |
| `Critical Value 5%` | `-2.877040` | `3.145186 > -2.877040` → không bác bỏ H₀ ở 5% |
| `Critical Value 10%` | `-2.575032` | `3.145186 > -2.575032` → không bác bỏ H₀ ở 10% |
| `is_stationary` | `False` | Kết luận: **không dừng** |

Đối chiếu với Bài 1 ([`REPORT.md`](../exercise_1_eda/REPORT.md)): trung bình 12 tháng đầu `3.4945` → 12 tháng cuối `23.1710`, rolling std tăng `0.6300` → `2.9587`, `ACF(1) = 0.9289` — EDA và ADF cùng kết luận chuỗi gốc không dừng.

---

## 3. Trả lời 3 câu hỏi của đề (Bài 2)

1. **H₀ của ADF là gì?** H₀ (null hypothesis): **chuỗi có nghiệm đơn vị (unit root), tức là chuỗi không dừng**; H₁ là chuỗi dừng. Theo Chương 3 trang 15, ta chỉ bác bỏ H₀ (kết luận dừng) khi `p-value <= alpha = 0.05` hoặc ADF statistic nhỏ hơn giá trị tới hạn 5% (`-2.877040`). Ở đây `statistic = 3.145186 > -2.877040` và `p-value = 1.000000 > 0.05` nên **không bác bỏ H₀**.
2. **p-value cho biết điều gì?** p-value là xác suất thu được giá trị ADF statistic cực đoan như đã quan sát **giả sử H₀ đúng** (chuỗi thực sự có nghiệm đơn vị); nó đo mức độ bằng chứng chống lại H₀, **không phải** xác suất H₀ đúng. `p-value = 1.000000` có nghĩa là dữ liệu gốc hoàn toàn phù hợp với giả thuyết có nghiệm đơn vị: theo ngưỡng `p-value > 0.05` của Chương 3, kết luận chuỗi không dừng.
3. **Chuỗi có dừng không?** **Không dừng (non-stationary).** ADF statistic `3.145186` lớn hơn cả ba ngưỡng tới hạn 1%/5%/10%, `p-value = 1.000000 > 0.05`, `is_stationary = False`. Chuỗi có xu hướng tăng và phương sai không hằng định ([`01_original_series.png`](../exercise_1_eda/01_original_series.png), [`02_rolling_statistics.png`](../exercise_1_eda/02_rolling_statistics.png)), nên cần lấy sai phân bậc 1 ở Bài 3 để đưa về dừng trước khi fit ARIMA.

---

## 4. Phạm vi & liên kết

- Bài 2 chỉ chạy ADF trên **chuỗi gốc**; sai phân và ADF lần 2 thuộc `LAB2-EX3`, ACF/PACF thuộc `LAB2-EX4`, ARIMA thuộc `LAB2-EX5` ([`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) §1.5).
- Module [`stationarity`](../../src/stationarity/__init__.py) chỉ gồm `run_adf` ở bài này; `difference_series` và `select_differencing_order` do `LAB2-EX3` bổ sung sau. Unit test tại [`test_stationarity.py`](../../src/__tests__/test_stationarity.py).
- Tham số ADF (`alpha`, `regression`, `autolag`, `maxlag`) lấy từ [`config/config.yaml`](../../config/config.yaml); không hardcode trong code.
