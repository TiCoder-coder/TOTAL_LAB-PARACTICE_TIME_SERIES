# Lab 2 — Bài 3: Sai phân và kiểm định lại

- **Motivation/Background**: Bài 2 cho thấy chuỗi gốc dataset 1 chưa dừng.
- **Purpose**: Kiểm tra sai phân bậc 1 và xác định bằng chứng cần thiết để bàn giao `d`.
- **Overview Pipeline**: `config.yaml` → `data_loader` → sai phân → ADF/KPSS → chẩn đoán phần dư và độ nhạy → bàn giao.
- **Detailed Plan**: Bài 3 trong `PHASE_01_ARIMA_DATASET1.md`.
- **References**: [`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`summary.json`](summary.json), [`adf_by_d.csv`](adf_by_d.csv).
- **Created**: 2026-12-27T00:00:00+07:00
- **Last Updated**: 2026-12-27T00:00:00+07:00

[STATUS: COMPLETED]

## 5W1H

> - **What** — 204 quan sát tháng của Dataset 1 và các chuỗi sai phân.
> - **Why** — Đánh giá ứng viên `d` trước khi đọc ACF/PACF ở Bài 4.
> - **When** — Lần chạy notebook được lưu hiện tại, trên dữ liệu 1991-07 đến 2008-06.
> - **Where** — [summary.json](summary.json), [adf_by_d.csv](adf_by_d.csv), [adf_residual_checks.csv](adf_residual_checks.csv).
> - **Who** — Võ Anh Nhật, nhóm Lab 2.
> - **How** — ADF mốc với hằng số, AIC và mức ý nghĩa 5%. KPSS quanh mức trung bình với độ trễ tự động. Dò tự tương quan phần dư ADF bằng ACF, Ljung–Box và Breusch–Godfrey ở mốc 12/24 tháng.

## Kết luận

**Bàn giao Bài 4 — Chưa chốt `d`.** Quy tắc ADF mốc chọn `d=2`, còn đánh giá tổng hợp giữ `d=1` và `d=2` làm ứng viên. Ưu tiên xem `d=1` trước vì `d=2` có dấu hiệu sai phân thừa.

- **Độ nhạy của ADF.** Với `d=1`, p-value là 0.1167 theo AIC và BIC, 0.000108 tại lag cố định 12 và 0.3252 tại lag cố định 24. Với `d=2`, p-value mốc là 3.54 × 10⁻¹⁸. KPSS ở cả hai bậc cho p > 0.10. [Bảng độ nhạy ADF](adf_sensitivity.csv) · [Bảng ADF/KPSS](adf_by_d.csv)
- **Phần dư của ADF.** Trong đặc tả mốc, ACF phần dư tại lag 12 lần lượt là −0.207 và −0.235 ở `d=1` và `d=2`. Cả hai bậc còn dấu hiệu tự tương quan tại các mốc kiểm tra. Ngay cả với lag ADF cố định 24, khi Ljung–Box chưa bác bỏ ở hai bậc, kiểm định Breusch–Godfrey dạng F vẫn bác bỏ. [Bảng kiểm tra phần dư](adf_residual_checks.csv) · [Đồ thị ACF phần dư](02_adf_residual_acf.png)
- **Dấu hiệu sai phân thừa.** Trên cùng 202 tháng, từ `d=1` sang `d=2`, độ lệch chuẩn tăng từ 2.247 lên 3.705 và ACF lag 1 giảm từ −0.365 xuống −0.635. ACF tại lag 12 của chuỗi vẫn khoảng +0.75. [Bảng so sánh](overdifferencing.csv) · [Đồ thị cùng thang đo](03_differenced_comparison.png)
- **Độ nhạy mùa vụ.** Với `D=1, s=12`, ACF lag 12 giảm rõ. ADF và KPSS cùng ủng hộ tính dừng ở thang gốc với `d=1` và thang log với `d=0`, nhưng phần dư ADF vẫn còn dấu hiệu tự tương quan. Hai cấu hình này là bằng chứng thăm dò riêng theo thang đo. [Bảng độ nhạy mùa vụ](seasonal_sensitivity.csv)

Bài 4 đọc `decision_status` và `candidate_d` từ [summary.json](summary.json), vẽ ACF/PACF theo từng ứng viên và ghi rõ chuỗi dùng để đề xuất `(p,d,q)`. Khi đánh giá mô hình, lặp lại bước chọn ứng viên trên train để giữ test cho đánh giá cuối.
