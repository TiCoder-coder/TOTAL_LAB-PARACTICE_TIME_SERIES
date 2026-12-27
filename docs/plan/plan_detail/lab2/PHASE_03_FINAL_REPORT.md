# PHASE_03_FINAL_REPORT.md — Báo cáo tổng hợp Lab 2

- **Motivation/Background**: Quy tắc nhóm yêu cầu sau khi xong các bài tập phải tổng hợp thành báo cáo `.md`/HTML. Báo cáo là nơi người đọc thấy toàn bộ quy trình chọn `d`, `(p, q)`, `(P, Q)` và kết quả đánh giá.
- **Purpose**: Đặc tả nội dung, nguồn số liệu, đầu ra và tiêu chí nghiệm thu của báo cáo tổng hợp cho hạng mục `LAB2-EX7`.
- **Overview Pipeline**: Đọc `results/exercise_1..6` → tổng hợp thành báo cáo → kiểm tra số trong báo cáo khớp `summary.json` và mọi liên kết còn hoạt động.
- **Detailed Plan**: §1 Phạm vi và yêu cầu; §2 Hợp đồng đầu vào/đầu ra; §3 Luồng thực thi; §4 Đặc tả kỹ thuật & edge case; §5 Liên kết.
- **References**: [`.agents/templates/PHASE_DOC_TEMPLATE.md`](../../../../.agents/templates/PHASE_DOC_TEMPLATE.md), [`.agents/rules/MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`.agents/rules/RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md).
- **Created**: 2026-12-24T12:28:21+07:00
- **Last Updated**: 2026-12-24T12:42:00+07:00

`[STATUS: DRAFT]`

### Metadata

- **Phase ID**: `PHASE-03`
- **Phase Name**: Báo cáo tổng hợp Lab 2
- **Overview ID**: `LAB2-EX7`
- **Status**: To Do
- **Người phụ trách**: người nhận `LAB2-EX2`, làm thêm báo cáo này (theo [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3.1 và điểm chưa chốt số 6 ở §6.1)
- **Target Output**: `src/lab/lab_2/results/exercise_7_final_report/LAB2-REPORT.MD` (sẽ tạo)

---

## 1. SCOPE & OBJECTIVE

### 1.1 Background

Báo cáo không có thí nghiệm mới và không viết code xử lý mới. Nó đọc kết quả của Bài 1–5 ([`PHASE_01`](PHASE_01_ARIMA_DATASET1.md)) và bài nâng cao ([`PHASE_02`](PHASE_02_SARIMA_ADVANCED.md)).

### 1.2 Yêu cầu

| Mã | Yêu cầu |
|---|---|
| `REQ-03-01` | Báo cáo gồm các mục ở §2.1, theo thứ tự đó. |
| `REQ-03-02` | Mọi con số trong báo cáo lấy từ `summary.json` hoặc `.csv` trong `results/`, không viết từ trí nhớ. |
| `REQ-03-03` | Trả lời đầy đủ các câu hỏi của đề (20 câu ở Bài 1–5: 3 + 3 + 2 + 3 + 9, xem [`PHASE_01`](PHASE_01_ARIMA_DATASET1.md) §1.3) ở dạng tóm tắt, dẫn về `REPORT.md` của từng bài. |
| `REQ-03-04` | Có bảng so sánh ARIMA và SARIMA lấy từ `results/exercise_6_sarima_advanced/`. |
| `REQ-03-05` | Bài nào chưa hoàn thành hoặc chạy lỗi thì báo cáo ghi rõ "chưa hoàn thành", không điền số thay thế. |
| `REQ-03-06` | Mọi đường dẫn tệp trong báo cáo là liên kết hoạt động (theo [`MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md)). |

### 1.3 Tiêu chí nghiệm thu

- [ ] `LAB2-REPORT.MD` có header 7 trường và trạng thái đúng quy ước.
- [ ] Test đầu ra: tồn tại đủ `results/exercise_1..6`; liên kết trong báo cáo trỏ tới tệp có thật; các số chủ chốt (p-value ADF, `d`, AIC/BIC, MAE/RMSE/MAPE) trong báo cáo bằng số trong `summary.json`.
- [ ] Phần kết luận nêu rõ cách chọn `d`, `(p, q)`, `(P, Q)` và mô hình nào dự báo tốt hơn theo số liệu.

**Không thuộc phạm vi:** chạy lại thí nghiệm; thay đổi số liệu của bài khác.

**Định dạng** (đề xuất ở [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §6.1 điểm 6, chờ cả nhóm xác nhận): `.md` là bắt buộc. Bản HTML (nếu nhóm muốn) là phần thêm, sinh từ nội dung `.md` đó, không đổi số liệu.

### 1.4 Câu bắt buộc khi giao việc cho agent

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

---

## 2. INPUT & OUTPUT CONTRACTS

### 2.1 Cấu trúc báo cáo

| Mục | Nội dung | Nguồn số liệu |
|---|---|---|
| 1 | Mục tiêu và mô tả hai dataset (nguồn dataset 1 theo link của đề, nguồn dataset 2 từ Lab 1, số quan sát, khoảng thời gian, tần suất) | `exercise_1_eda/summary.json` và `exercise_6_sarima_advanced/summary.json` |
| 2 | Bài 1: EDA (xu hướng, mùa vụ, khả năng dừng) | `exercise_1_eda/` |
| 3 | Bài 2: ADF chuỗi gốc | `exercise_2_adf_original/summary.json` |
| 4 | Bài 3: sai phân và `d` | `exercise_3_differencing/summary.json` |
| 5 | Bài 4: ACF/PACF và đề xuất `(p, d, q)` | `exercise_4_acf_pacf/summary.json` |
| 6 | Bài 5: ARIMA (AIC/BIC, chẩn đoán phần dư, dự báo, chỉ số) | `exercise_5_arima/summary.json` |
| 7 | Bài nâng cao: SARIMA và so sánh với ARIMA trên AirPassengers của Lab 1, train 1949-01 đến 1959-12 và đánh giá dự báo 12 tháng năm 1960 | `exercise_6_sarima_advanced/summary.json` |
| 8 | Kết luận: quy trình chọn tham số và mô hình tốt hơn | tổng hợp các mục trên |

### 2.2 Đầu vào / đầu ra

- **Đầu vào:** `results/exercise_1_*` đến `results/exercise_6_*` (biểu đồ, `.csv`, `summary.json`, `REPORT.md`).
- **Đầu ra:** `results/exercise_7_final_report/LAB2-REPORT.MD`; bản HTML nếu nhóm chọn làm.

---

## 3. EXECUTION PIPELINE

```text
results/exercise_1..6 (summary.json, csv, png, REPORT.md) ─► tổng hợp theo §2.1 ─► LAB2-REPORT.MD
                                                           ─► test đầu ra (đủ tệp, liên kết, khớp số liệu)
```

Lệnh kiểm tra (sẽ tạo sau khi có báo cáo):

```bash
python -m pytest src/lab/lab_2/__tests__ -q
```

---

## 4. TECHNICAL SPECIFICATION & EDGE CASES

| Tình huống | Hành vi mong đợi |
|---|---|
| Một bài thiếu `summary.json` | Test đầu ra thất bại và nêu bài nào thiếu; báo cáo ghi "chưa hoàn thành" cho bài đó. |
| Số trong báo cáo khác `summary.json` | Test thất bại; sửa báo cáo theo `summary.json`, không sửa ngược lại. |
| Hai bài dùng tham số ADF khác nhau | Báo cáo ghi tham số của từng bài, không gộp thành một con số. |
| Kết quả không như kỳ vọng của đề (ví dụ ADF chuỗi gốc dataset 2 không cho "không dừng") | Báo kết quả đo được và nêu rõ khác kỳ vọng. |

---

## 5. ASSOCIATED LINKS

- Plan overview: [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
- Các phase nguồn: [`PHASE_00_INFRASTRUCTURE.md`](PHASE_00_INFRASTRUCTURE.md), [`PHASE_01_ARIMA_DATASET1.md`](PHASE_01_ARIMA_DATASET1.md), [`PHASE_02_SARIMA_ADVANCED.md`](PHASE_02_SARIMA_ADVANCED.md).
- Khung thư mục Lab 2: [`src/lab/lab_2/README.md`](../../../../src/lab/lab_2/README.md).
- Plan before process (sẽ tạo): `docs/plan/plan_before_process/lab2/`.
