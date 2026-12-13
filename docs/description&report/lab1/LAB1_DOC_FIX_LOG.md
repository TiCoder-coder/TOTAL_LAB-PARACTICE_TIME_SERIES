# GHI CHÚ SỬA CHỮA TÀI LIỆU LAB 1 — NHẬT KÝ THAY ĐỔI

- **Motivation/Background**: Sau khi rà soát tài liệu Lab 1 và lập danh sách lỗi tại [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md), nhóm lỗi ưu tiên P0–P2 đã được khắc phục nhưng chưa có bản ghi lưu vết riêng. Tài liệu này ghi lại chính xác những gì đã sửa để người đọc không phải suy ra từ lịch sử git.
- **Purpose**: Nhật ký các thay đổi tài liệu đã thực hiện trong đợt sửa ngày 2026-12-12/13, kèm lý do và bằng chứng xác minh.
- **Overview Pipeline**: Đọc danh sách lỗi trong [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md) → đối chiếu số liệu với artifact thực tế (`summary.json`, CSV, AST) → sửa từng tệp → xác minh lại chuỗi thay thế trên đĩa.
- **Detailed Plan**: §1 Phạm vi và nguyên tắc; §2 Thay đổi theo tệp; §3 Đối chiếu mã lỗi; §4 Chưa xử lý; §5 Hạng mục kiểm tra sau khi sửa.
- **References**: [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md), [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md), [AUDIT_REPORT.md](AUDIT_REPORT.md), [LAB1-REPORT.MD](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD).
- **Created**: 2026-12-13T00:55:00+07:00
- **Last Updated**: 2026-12-13T07:50:00+07:00

---

## 1. PHẠM VI VÀ NGUYÊN TẮC

| Hạng mục | Nội dung |
|---|---|
| Phạm vi | Chỉ sửa tài liệu: notebook markdown cell, `REPORT.md`, `README.md`, `LAB1-REPORT.MD`. **Không sửa code Python, không sửa số liệu kết quả, không chạy lại notebook.** |
| Nguồn lỗi | [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md) (mã N/R/D/A/P) |
| Cách xác minh | Mỗi thay thế được đếm trước khi ghi (đúng 1 lần) và đọc lại sau khi ghi; số liệu đối chiếu với `summary.json`/CSV thực tế |
| Trạng thái | Thư mục làm việc: 9 tệp bị sửa (chưa commit) |

---

## 2. THAY ĐỔI THEO TỆP

### 2.1 Notebook (`src/lab/lab_1/notebook/`)

| Tệp | Sửa | Trước → Sau |
|---|---|---|
| [`01_acf_pacf.ipynb`](../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) — ô văn bản 7 | N1: số liệu lệch với đầu ra ô lệnh 6 | `Skewness = +0.5835` → `+0.5832`; `Kurtosis = -0.3938` → `-0.3649` |
| [`01_acf_pacf.ipynb`](../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) — ô văn bản 11 | N2: ngoặc không cân | `trong \`[-1, 1]\`) đến` → `trong \`[-1, 1]\` đến` |
| [`01_acf_pacf.ipynb`](../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) | Header | Cập nhật `Last Updated` |
| [`02_white_noise.ipynb`](../../../src/lab/lab_1/notebook/02_white_noise.ipynb) — ô 0 | N3: nhãn link lệch đích | `[../docs/ENV_SETUP_GUIDE.md]` → `[ENV_SETUP_GUIDE.md]` (đích `../../../../docs/description&report/lab1/ENV_SETUP_GUIDE.md` giữ nguyên) |
| [`04_data_quality.ipynb`](../../../src/lab/lab_1/notebook/04_data_quality.ipynb) — ô 23 | N5: thiếu dấu ± | `$5\sigma$` → `$\pm 5\sigma$` |

### 2.2 Báo cáo kết quả (`src/lab/lab_1/results/`)

| Tệp | Sửa | Trước → Sau |
|---|---|---|
| [`exercise_1_acf_pacf/REPORT.md`](../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md) | R5: References trỏ tới tệp đã xóa | `../../src/exercise_1_acf_pacf.py`, `../../notebook/lab1_exercise1_acf_pacf.ipynb`, `../../docs/huong_dan_cap_env.md` → `../../src/README.md`, `../../src/autocorrelation.py`, `../../notebook/01_acf_pacf.ipynb`, `ENV_SETUP_GUIDE.md` |
| cùng tệp — §0 | R5: lệnh chạy script đã xóa | `python src/lab/lab_1/src/exercise_1_acf_pacf.py` → `python -m nbconvert --to notebook --execute --inplace src/lab/lab_1/notebook/01_acf_pacf.ipynb` |
| cùng tệp — §0, §4 | R5: nhắc notebook cũ + "Script" | `lab1_exercise1_acf_pacf.ipynb` → `01_acf_pacf.ipynb`; "Script và notebook" → "Module `autocorrelation.py` và notebook" |
| [`exercise_4_data_quality/REPORT.md`](../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md) | R6: link sai cấp + thiếu header 7 trường | Thêm 7 trường header; `../notebook/04_data_quality.ipynb` → `../../notebook/04_data_quality.ipynb` |
| [`exercise_5_visualization/REPORT.md`](../../../src/lab/lab_1/results/exercise_5_visualization/REPORT.md) | R6: như trên | Thêm 7 trường header; `../notebook/05_time_series_data_visualization.ipynb` → `../../notebook/05_time_series_data_visualization.ipynb` |
| [`exercise_6_final_report/LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) | R1: skewness/kurtosis | `+0.5835` / `-0.3938` → `+0.5832` / `-0.3649` (§1.2) |
| cùng tệp — §3.3 | R2: ACF(40) sai | `-0.0024` → `-0.0022` (khớp `white_noise_acf.csv`) |
| cùng tệp — §6.1 | R3: nhận định mùa vụ sai bản chất | "12 năm xếp lớp gần như song song…" → "giữ nguyên hình dáng (pha ổn định) nhưng xòe rộng dần (fan out)…" |
| cùng tệp | R4: mục lục hỏng + thiếu header | Thêm 7 trường header + `---`; đánh số `### 7.1. Trả lời câu hỏi nghiệp vụ` cho phần thân sẵn có; viết mới `### 7.2. Lưu ý kỹ thuật khi triển khai dự báo 12 tháng tiếp theo` (log-transform, SARIMA, chọn bậc bằng AIC/BIC, khoảng tin cậy, backtesting hold-out 12 tháng, phần dư phải gần white noise) |

### 2.3 README

| Tệp | Sửa | Trước → Sau |
|---|---|---|
| [`src/lab/lab_1/README.md`](../../../src/lab/lab_1/README.md) — §7.1 | D2: tên cột đầu vào | `Month,Passengers` → `Month,#Passengers` |
| cùng tệp — §7.2 | D1: ví dụ đầu ra sai cột và sai giá trị | `lag,acf,pacf,ci_bound` → `lag,ACF,PACF,ACF_significant_95pct,PACF_significant_95pct`; `PACF(12) = -0.0753` → `-0.1354`; `PACF(24) = -0.0266` → `0.0480` |
| cùng tệp — §3 | D3: số hàm vẽ lỗi thời | "7 hàm vẽ công khai… + 1 helper" → "18 hàm vẽ công khai… + 1 helper nội bộ `_draw_acf_with_bound`" |
| cùng tệp — §5.3 | D4: bảng thiếu Bài 5, 6 | Bổ sung `Exercise 5`, `Exercise 6` |
| cùng tệp | Header | Cập nhật `Last Updated` |
| [`src/lab/lab_1/src/README.md`](../../../src/lab/lab_1/src/README.md) | D5: đếm sai số hàm | "13 hàm vẽ chuẩn hóa (bao gồm 4 hàm Bài 5)" → "18 hàm vẽ công khai (bao gồm 4 hàm Bài 5) + 1 hàm phụ nội bộ `_draw_acf_with_bound`" |

---

## 3. ĐỐI CHIẾU MÃ LỖI

| Mã | Nội dung | Trạng thái |
|---|---|---|
| N1, N2, N3, N4, N5 | Notebook (số liệu, ngoặc, nhãn link, `±5σ`) | `RESOLVED` |
| R1, R2, R3, R4, R5, R6 | Báo cáo kết quả | `RESOLVED` |
| D1, D2, D3, D4, D5 | README | `RESOLVED` |
| A1, A2, A3, A4, A5 | AUDIT_REPORT thiếu phạm vi/cấu trúc | `RESOLVED` |
| P1, P2, P3, P4 | Liên kết hỏng trong `docs/plan/` | `RESOLVED` — xác minh bởi option a |

---

## 4. CHƯA XỬ LÝ

- **A1–A5 (đã xử lý ở lượt rà soát lại)**: [`AUDIT_REPORT.md`](AUDIT_REPORT.md) được viết lại theo [`CODEBASE_AUDIT_TEMPLATE.md`](../../../.agents/templates/CODEBASE_AUDIT_TEMPLATE.md) với 13 chương; bổ sung Phụ lục A kiểm định Bài 2/Bài 3; cập nhật 8 mô-đun; thu hẹp tuyên bố "0 broken links" vào phạm vi `src/lab/lab_1/`.
- **P1–P4**: các tệp kế hoạch trong [`docs/plan/`](../../plan/) đã được cập nhật đường dẫn/tên tệp (lượt này sửa nốt 7 liên kết còn lại trong kế hoạch Bài 1).

---

## 5. HẠNG MỤC KIỂM TRA SAU KHI SỬA

- [x] `LAB1-REPORT.MD` có `+0.5832`, `-0.3649`, `-0.0022`, mục `7.1`/`7.2` và header 7 trường.
- [x] `exercise_4/5 REPORT.md` có header 7 trường và link `../../notebook/...` đúng cấp.
- [x] README ghi `Month,#Passengers`, cột CSV đầu ra thật và 18 hàm công khai.
- [x] `pytest src/lab/lab_1 -q` → **96 passed** (chạy lại ngày 2026-12-13 sau khi sửa N5).
- [x] Bổ sung kiểm định Bài 2/Bài 3 và cấu trúc 13 chương cho [`AUDIT_REPORT.md`](AUDIT_REPORT.md); 88 liên kết nội bộ trong báo cáo đều hợp lệ.
- [x] Quét 422 liên kết tương đối trong 15 tệp tài liệu liên quan: 0 liên kết hỏng.
- [x] `pytest src/lab/lab_1 -q` → **96 passed** (chạy lại lần cuối ngày 2026-12-13).
