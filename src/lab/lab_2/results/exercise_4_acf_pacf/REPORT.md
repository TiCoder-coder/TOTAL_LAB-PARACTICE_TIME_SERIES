# Lab 2 — Bài 4: Phân tích ACF & PACF — Diệp Từ Huy

- **Motivation/Background**: Bài 5 cần `(p, d, q)` để fit ARIMA. Bài 4 đọc `p`, `q` từ PACF và ACF của chuỗi đã sai phân, với `d = 1`.
- **Purpose**: Báo cáo kết quả `LAB2-EX4` (`REQ-01-07`, `REQ-01-08`): biểu đồ và bảng ACF/PACF, lag cắt cụt, danh sách mô hình đề xuất và trả lời 3 câu hỏi của đề.
- **Overview Pipeline**: [`config.yaml`](../../config/config.yaml) → [`data_loader`](../../src/data_loader/__init__.py) → [`difference_series`](../../src/stationarity/differencing.py) → [`diagnostics`](../../src/diagnostics/__init__.py) → [`plot_acf_pacf`](../../src/visualization/acf_pacf.py) → [`04_acf_pacf_order.ipynb`](../../notebook/04_acf_pacf_order.ipynb) → artifacts.
- **Detailed Plan**: §0 Cách chạy · §1 Chọn bậc `d` · §2 ACF và PACF · §3 Trả lời 3 câu hỏi · §4 Giới hạn & bàn giao cho Bài 5.
- **References**: [`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`LAB2_EX4_PREPROCESS_PLAN.md`](../../../../../docs/plan/plan_before_process/lab2/LAB2_EX4_PREPROCESS_PLAN.md), [`REPORT.md` Bài 3](../exercise_3_differencing/REPORT.md), `chapter3_part1.pdf` (Chương 3, tr. 14–15), [fpp3 §9.1](https://otexts.com/fpp3/stationarity.html), [Nau, Duke](https://people.duke.edu/~rnau/arimrule.htm).
- **Created**: 2026-12-28T01:50:00+07:00
- **Last Updated**: 2026-12-28T18:36:00+07:00

[STATUS: COMPLETED]

---

## 0. Cách chạy

```powershell
pip install -r src/lab/lab_2/requirements.txt
python -m nbconvert --to notebook --execute --inplace src/lab/lab_2/notebook/04_acf_pacf_order.ipynb
python -m pytest src/lab/lab_2 -q
```

---

## 1. Bậc sai phân `d`

> **5W1H — So sánh `d = 1` và `d = 2`**
> - **What**: KPSS, ACF lag 1 và độ lệch chuẩn của chuỗi sai phân bậc 1 và 2.
> - **Why**: Đề yêu cầu vẽ ACF/PACF trên chuỗi đã dừng, nên cần chốt `d` trước.
> - **When**: Đo ngày 2026-12-28 trên toàn bộ dataset 1 (1991-07 đến 2008-06).
> - **Where**: [`differencing_checks.csv`](differencing_checks.csv); chạy local Python 3.12.0, statsmodels 0.15.0, CPU.
> - **Who**: Diệp Từ Huy, cho nhóm Lab 2 và giảng viên.
> - **How**: KPSS `regression = "c"`, `nlags = "auto"`, ngưỡng 5%.

| Chỉ tiêu | `d = 1` | `d = 2` | Ý nghĩa |
|---|---:|---:|---|
| KPSS (ngưỡng 5%: `0.463`) | `0.1341` | `0.1627` | Thấp hơn ngưỡng: không bác bỏ H₀ "dừng" |
| ACF lag 1 | `-0.3651` | `-0.6346` | Nhỏ hơn −0,5: dấu hiệu sai phân thừa |
| Độ lệch chuẩn | `2.2421` | `3.7053` | Tăng khi sai phân thêm: dấu hiệu sai phân thừa |

**Lựa chọn: `d = 1`.** KPSS không bác bỏ tính dừng ở `d = 1`, còn `d = 2` có dấu hiệu sai phân thừa. Hai mô hình ví dụ của đề, `ARIMA(1,1,1)` và `ARIMA(2,1,1)`, cũng dùng `d = 1`. [Bài 3](../exercise_3_differencing/REPORT.md) để `d` chưa chốt với hai ứng viên 1 và 2: ADF đơn lẻ cho `d = 2` (tại `d = 1`, p = 0,1167), nhưng phần dư ADF ở cả hai bậc còn tự tương quan và `d = 2` có dấu hiệu sai phân thừa.

---

## 2. ACF và PACF của chuỗi sai phân bậc 1

> **5W1H — ACF/PACF**
> - **What**: ACF và PACF lag 1–40 của 203 quan sát sau sai phân bậc 1.
> - **Why**: ACF cho `q`, PACF cho `p`.
> - **When**: Đo ngày 2026-12-28, cùng lần chạy notebook với §1.
> - **Where**: [`01_acf_pacf.png`](01_acf_pacf.png), [`acf_pacf_table.csv`](acf_pacf_table.csv), [`summary.json`](summary.json).
> - **Who**: Diệp Từ Huy, cho người làm Bài 5.
> - **How**: `statsmodels` `acf`, `pacf(method="ywm")`; ngưỡng ±1,96/√203 = ±0,1376; không vẽ lag 0.

![ACF và PACF của chuỗi sai phân bậc 1](01_acf_pacf.png)

| Lag | ACF | PACF | Vượt ngưỡng |
|---:|---:|---:|---|
| 1 | `-0.3651` | `-0.3651` | ACF, PACF |
| 2 | `0.0060` | `-0.1470` | PACF |
| 3 | `-0.1033` | `-0.1822` | PACF |
| 4 | `-0.0170` | `-0.1564` | PACF |
| 5 | `0.0311` | `-0.0740` | Không |
| 12 | `0.7569` | `0.4332` | ACF, PACF (mùa vụ) |
| 24 | `0.6152` | `0.0453` | ACF (mùa vụ) |
| 36 | `0.5395` | `0.0729` | ACF (mùa vụ) |

**Đối chiếu với `d = 2`.** Bài 3 giữ cả hai bậc làm ứng viên, nên ACF/PACF của `d = 2` được tính với cùng `nlags` và `alpha` ([`02_acf_pacf_d2.png`](02_acf_pacf_d2.png), [`acf_pacf_table_d2.csv`](acf_pacf_table_d2.csv)).

| `d` | ACF cắt cụt | PACF cắt cụt | ACF lag 1 | ACF lag 12 |
|---:|---:|---:|---:|---:|
| 1 | 1 | 4 | `-0.3651` | `0.7569` |
| 2 | 2 | 7 | `-0.6346` | `0.7459` |

![ACF và PACF của chuỗi sai phân bậc 2](02_acf_pacf_d2.png)

Ở `d = 2`, cả hai lag cắt cụt đều lớn hơn nên mô hình đọc ra nhiều tham số hơn, trong khi ACF lag 12 gần như không giảm. Đề xuất ở §3 dùng `d = 1`.

---

## 3. Trả lời 3 câu hỏi của đề (Bài 4)

1. **ACF cắt cụt ở lag nào?** **Lag 1.** ACF(1) = `-0.3651` vượt ngưỡng ±0,1376, ACF(2) = `0.0060` nằm trong ngưỡng. Gợi ý `q = 1`.
2. **PACF cắt cụt ở lag nào?** **Lag 4 theo cách đếm**, nhưng lag 2–4 (`-0.1470`, `-0.1822`, `-0.1564`) chỉ vượt ngưỡng ít. PACF giống giảm dần hơn là cắt cụt; theo Chương 3 tr. 14, đó không phải AR thuần.
3. **Gợi ý mô hình ARIMA(p,d,q)?** **ARIMA(0,1,1)** là mô hình đọc trực tiếp từ biểu đồ (ACF cắt ở lag 1, PACF giảm dần). So sánh thêm ARIMA(1,1,1), ARIMA(2,1,1) và ARIMA(4,1,1) ở Bài 5.

---

## 4. Giới hạn & bàn giao cho Bài 5

- Chuỗi sai phân bậc 1 vẫn còn mùa vụ 12 tháng (ACF lag 12, 24, 36). ARIMA không mùa vụ sẽ không giải thích hết, nên phần dư ở Bài 5 nhiều khả năng còn tự tương quan. SARIMA thuộc `LAB2-EX6`.
- ACF/PACF tính trên toàn chuỗi 204 quan sát theo đề, gồm cả phần test của Bài 5. Bài 5 nên chọn mô hình bằng AIC/BIC trên tập train.
- Danh sách mô hình nằm ở khóa `proposed_orders` trong [`summary.json`](summary.json); bậc `d` nằm ở `acf_pacf.d` trong [`config.yaml`](../../config/config.yaml).
- AIC/BIC chỉ so sánh được giữa các mô hình cùng `d`.
