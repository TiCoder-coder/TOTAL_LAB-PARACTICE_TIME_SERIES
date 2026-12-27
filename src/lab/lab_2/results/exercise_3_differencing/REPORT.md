# Lab 2 — Bài 3: Sai phân và kiểm định lại

- **Motivation/Background**: Bài 2 cho thấy chuỗi gốc dataset 1 chưa dừng.
- **Purpose**: Kiểm tra sai phân bậc 1 và chọn bậc `d` nhỏ nhất dựa trên ADF.
- **Overview Pipeline**: `config.yaml` → `data_loader` → `difference_series` → `run_adf` → artifacts.
- **Detailed Plan**: Bài 3 trong `PHASE_01_ARIMA_DATASET1.md`.
- **References**: [`PHASE_01_ARIMA_DATASET1.md`](../../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`summary.json`](summary.json), [`adf_by_d.csv`](adf_by_d.csv).
- **Created**: 2026-12-27T00:00:00+07:00
- **Last Updated**: 2026-12-27T00:00:00+07:00

[STATUS: COMPLETED]

## 5W1H

> **What**: Sai phân bậc 1 và ADF trên chuỗi sau sai phân.
> **Why**: Xác định chuỗi đã dừng chưa và chọn `d` cho ARIMA.
> **When**: Theo lần chạy notebook hiện tại, tham số lấy từ `config.yaml`.
> **Where**: `results/exercise_3_differencing/`.
> **Who**: LAB2-EX3.
> **How**: Dùng `difference_series`, `run_adf` và `select_differencing_order`, không shuffle và không sai phân mùa vụ.

## Kết luận

Các giá trị số và kết luận cuối cùng được lấy từ [`summary.json`](summary.json) và [`adf_by_d.csv`](adf_by_d.csv) sau khi notebook chạy. `d` là bậc sai phân nhỏ nhất có `p_value < alpha`.
