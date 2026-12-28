# LAB2-EX4 — PRE-PROCESS PLAN (Plan Before Process)

- **Motivation/Background**: Bài 4 của đề yêu cầu vẽ ACF và PACF của chuỗi đã dừng rồi đề xuất `(p, d, q)`. Rule 010–016 của [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md) yêu cầu map từng yêu cầu sang bước, module, test và output, và làm rõ điểm chưa rõ trước khi triển khai.
- **Purpose**: Map `REQ-01-07`, `REQ-01-08` và 3 câu hỏi Bài 4 sang package `diagnostics`, notebook `04_acf_pacf_order`, artifact `results/exercise_4_acf_pacf/` và bộ kiểm thử.
- **Overview Pipeline**: `config.yaml` → `data_loader` → `difference_series` (bậc `d`) → `acf_pacf_table` → `find_cutoff_lag` → `plot_acf_pacf` → artifacts → `REPORT.md`.
- **Detailed Plan**: §1 Scope; §2 Requirement Mapping; §3 Files; §4 Execution Order; §5 Validation; §6 Điểm cần chốt; §7 Approval Gate.
- **References**: [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`LAB2_EX2_PREPROCESS_PLAN.md`](LAB2_EX2_PREPROCESS_PLAN.md), [`REPORT.md` Bài 3](../../../../src/lab/lab_2/results/exercise_3_differencing/REPORT.md), [`config.yaml`](../../../../src/lab/lab_2/config/config.yaml).
- **Created**: `2026-12-27T22:07:00+07:00`
- **Last Updated**: `2026-12-28T18:36:00+07:00`

[STATUS: COMPLETED]

---

## 1. SCOPE & OWNERSHIP

- **Phase ID**: `LAB2-EX4` (Bài 4 của `PHASE-01`), người phụ trách: Huy.
- **Nhánh**: `lab2.v6`, tạo từ `lab2.v5` (`6e9b841`).
- **Trong phạm vi**: ACF, PACF của chuỗi đã sai phân trên dataset 1; lag cắt cụt; đề xuất `(p, d, q)`.
- **Ngoài phạm vi**: fit ARIMA, AIC/BIC, residuals (`LAB2-EX5`); SARIMA và `seasonal_lag_summary` (`LAB2-EX6`); không sửa module hay kết quả của bài khác.
- **Đầu vào đã có**: `load_config`, `resolve_lab_paths`, `load_series`, `difference_series`, `save_figure`, `save_dataframe_csv`, `save_summary_json`, `ensure_exercise_output_dir`, `style_table`, `theme`.

---

## 2. REQUIREMENT MAPPING (Rule 014)

| Req | Yêu cầu | Bước | Module / File | Test | Output |
|---|---|---|---|---|---|
| `REQ-01-07` | Vẽ ACF và PACF của chuỗi đã dừng | B2, B3 | `diagnostics.acf_pacf_table`, `visualization.plot_acf_pacf` | `test_diagnostics.py`, smoke | `01_acf_pacf.png`, `acf_pacf_table.csv` |
| `REQ-01-08` | Đề xuất `(p, d, q)` từ vị trí cắt cụt | B1, B3 | `diagnostics.find_cutoff_lag`, notebook | `test_diagnostics.py` | `summary.json` |
| Câu 1, 2 | ACF, PACF cắt cụt ở lag nào | B4 | notebook, `REPORT.md` | `test_lab2_ex4_deliverables.py` | `REPORT.md` |
| Câu 3 | Gợi ý ARIMA(p,d,q) | B4 | notebook, `REPORT.md` | như trên | `REPORT.md` |

**Hợp đồng (theo `PHASE_01` §2.2, §2.4)**

- `acf_pacf_table(series, nlags, alpha)` trả `DataFrame` gồm `lag`, `acf`, `pacf`, `threshold`, `acf_outside_ci`, `pacf_outside_ci` cho lag 1 đến `nlags`; báo lỗi khi chuỗi có `NaN`, là hằng số, hoặc `nlags` ≥ n/2.
- `find_cutoff_lag(outside_flags)` trả số lag liên tiếp nằm ngoài ngưỡng tính từ lag 1; bằng 0 nếu lag 1 đã nằm trong ngưỡng.
- `plot_acf_pacf(table, nlags)` trả `Figure` gồm hai biểu đồ, **không vẽ lag 0**, dải tin cậy dùng đúng cột `threshold` để hình và bảng không lệch nhau.
- Tham số `nlags = 40`, `alpha = 0.05` lấy từ `acf_pacf.*`.

---

## 3. FILES

**Tạo mới trong `src/lab/lab_2/`**

- `src/diagnostics/__init__.py`, `acf_pacf.py`, `differencing_checks.py`, `validation.py`, `README.md`
- `src/visualization/acf_pacf.py`
- `src/__tests__/test_diagnostics.py`
- `notebook/04_acf_pacf_order.ipynb`
- `notebook/__tests__/test_04_acf_pacf_smoke.py`
- `__tests__/test_lab2_ex4_deliverables.py`
- `results/exercise_4_acf_pacf/`: `README.md`, `01_acf_pacf.png`, `acf_pacf_table.csv`, `differencing_checks.csv`, `02_acf_pacf_d2.png`, `acf_pacf_table_d2.csv`, `summary.json`, `REPORT.md`

**Sửa file dùng chung**

- `src/visualization/__init__.py`: thêm một dòng export `plot_acf_pacf`. `LAB2-EX5`, `LAB2-EX6` cũng sẽ sửa file này nên có thể phải gộp khi merge.
- `config/config.yaml`: thêm khóa `acf_pacf.d: 1` để bậc `d` không bị hardcode trong notebook.

---

## 4. EXECUTION ORDER

1. **B1**: package `diagnostics` và unit test.
2. **B2**: `plot_acf_pacf`.
3. **B3**: notebook, chạy để sinh artifact.
4. **B4**: `REPORT.md` trả lời 3 câu hỏi bằng số đo từ `summary.json`.
5. **B5**: test notebook và deliverables, chạy toàn bộ test của Lab 2.
6. **B6**: báo cáo kết quả; commit và push do phiên GitHub làm sau khi Huy đồng ý.

---

## 5. VALIDATION

- Unit test: nhiễu trắng cho lag cắt cụt 0; AR(1) cho PACF cắt ở lag 1; MA(1) cho ACF cắt ở lag 1; `nlags` ≥ n/2 và `NaN` thì báo lỗi; `find_cutoff_lag` trên cờ giả lập.
- Số trong `acf_pacf_table.csv` được đối chiếu lại với `statsmodels.acf`, `pacf` gọi trực tiếp.
- `python -m pytest src/lab/lab_2 -q`.
- Môi trường: dữ liệu do `data_loader` tải vào `data/raw/` (gitignore); Lab 2 không dùng `.env`.

---

## 6. ĐIỂM CẦN HUMAN CHỐT

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

### D1. Bậc sai phân `d` dùng cho Bài 4

[`REPORT.md` Bài 3](../../../../src/lab/lab_2/results/exercise_3_differencing/REPORT.md) (bản `49fb010`) để `d` chưa chốt với ứng viên 1 và 2; riêng ADF cho `d = 2`. Số đo trên cùng dataset `a10.csv` (ngưỡng ±0,138):

| Chỉ tiêu | `d = 1` | `d = 2` |
|---|---|---|
| ADF p-value (`autolag = AIC`) | 0,117 | 3,5e-18 |
| ACF lag 1 | −0,37 | −0,63 |
| ACF cắt cụt | lag 1 | lag 2 |
| PACF cắt cụt | lag 4 | lag 7 |

- **Đã chốt (Huy, 2026-12-27): `d = 1`.** Căn cứ: KPSS không bác bỏ tính dừng ở `d = 1`; ở `d = 2`, ACF lag 1 nhỏ hơn −0,5 và độ lệch chuẩn tăng từ 2,24 lên 3,71, là dấu hiệu sai phân thừa.
- **Đối chiếu:** theo `PHASE_01` §2.1 (bản `49fb010`), notebook đọc `candidate_d` của Bài 3 và vẽ thêm ACF/PACF cho `d = 2`; đề xuất mô hình vẫn dùng `d = 1`.
- **Còn mở:** Bài 3 chưa chốt `d`. Nhóm cần thống nhất trước khi làm Bài 5 và báo cáo tổng hợp.

### D2. Lag mùa vụ

ACF của cả hai bậc còn đỉnh lớn ở lag 12, 24, 36. **Đề xuất**: chỉ đọc lag cắt cụt trong phần không mùa vụ, ghi rõ trong báo cáo rằng chuỗi còn mùa vụ, không xử lý ở bài này.

---

## 7. APPROVAL GATE

Huy duyệt plan và chốt D1 với `d = 1` ngày 2026-12-27. Commit và push do phiên GitHub làm sau khi Huy đồng ý.
