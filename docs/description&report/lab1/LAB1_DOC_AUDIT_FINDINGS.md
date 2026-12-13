# GHI CHÚ KIỂM TRA TÀI LIỆU LAB 1 — DANH SÁCH LỖI CẦN KHẮC PHỤC

[TRẠNG THÁI: ĐÃ KHẮC PHỤC — 2026-12-13]

- **Motivation/Background**: Trong lượt rà soát chỉ đọc toàn bộ Lab 1 (notebook, README, báo cáo, tài liệu kiểm định và kế hoạch), nhiều lỗi số liệu, lỗi chính tả và liên kết hỏng đã được phát hiện. Tài liệu này ghi lại toàn bộ phát hiện kèm bằng chứng và vị trí chính xác; sau đó các phát hiện đã được khắc phục và ghi nhận tại [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md).
- **Purpose**: Tập trung tại một nơi danh sách lỗi đã kiểm chứng (mã lỗi, tệp, vị trí, mô tả, giá trị đúng) kèm trạng thái khắc phục cuối cùng phục vụ truy vết có kiểm soát.
- **Overview Pipeline**: Đọc toàn bộ `.md` và `.ipynb` trong phạm vi Lab 1 và thư mục `docs/` → đối chiếu số liệu với tệp kết quả CSV/JSON thực tế → chạy kiểm tra cú pháp, kiểm thử và quét liên kết → phân loại theo nhóm N/R/D/A/P và mức ưu tiên → ghi chép lại toàn bộ phát hiện (chưa sửa tệp nào).
- **Detailed Plan**: §0 Phạm vi và phương pháp; §1 Notebook; §2 Báo cáo kết quả; §3 Tài liệu README; §4 Báo cáo kiểm định AUDIT_REPORT; §5 Liên kết hỏng và tham chiếu cũ; §6 Hạng mục đã kiểm tra đạt; §7 Bảng ưu tiên, danh mục kiểm tra khi sửa và bảng trạng thái khắc phục.
- **References**: [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md), [CODEBASE_AUDIT_TEMPLATE.md](../../../.agents/templates/CODEBASE_AUDIT_TEMPLATE.md), [AUDIT_REPORT.md](AUDIT_REPORT.md), [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md), [README của Lab 1](../../../src/lab/lab_1/README.md), lệnh `pytest src/lab/lab_1 -q`.
- **Created**: 2026-12-12T22:10:00+07:00
- **Last Updated**: 2026-12-13T09:10:00+07:00

---

## 0. PHẠM VI VÀ PHƯƠNG PHÁP

| Hạng mục | Nội dung |
|---|---|
| Phạm vi | [`src/lab/lab_1/`](../../../src/lab/lab_1/README.md) (notebook, mã nguồn, cấu hình, kết quả, kiểm thử), `docs/description&report/lab1/`, `docs/plan/plan_before_process/lab1/`, `docs/plan/plan_overview/lab1/`, các quy tắc và mẫu tài liệu trong `.agents/` |
| Cách kiểm chứng | Phân tích tệp `.ipynb` bằng Python (ô lệnh, đầu ra, số lần thực thi), đọc trực tiếp tệp CSV kết quả, đếm hàm trong `visualization.py` bằng phân tích cú pháp trừu tượng (AST), quét biểu thức chính quy cho liên kết tương đối, chạy `pytest src/lab/lab_1 -q` |
| Trạng thái tệp gốc | Đã khắc phục toàn bộ phát hiện N1–N5, R1–R6, D1–D5, A1–A5, P1–P4; chi tiết xem [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md) |
| Kết quả tổng hợp | 5 notebook chạy sạch (0 ô lệnh lỗi, không có ô nào chưa thực thi); 96/96 kiểm thử đạt (`pytest src/lab/lab_1 -q`, chạy lại 2026-12-13); 5 nhóm lỗi tài liệu (N/R/D/A/P) đã khắc phục; quét 422 liên kết tương đối trong 15 tệp: 0 liên kết hỏng |

---

## 1. NOTEBOOK — LỖI SỐ LIỆU, CÔNG THỨC VÀ CHỮ

Tất cả 5 notebook đều **đã được thực thi sạch** (0 ô lệnh báo lỗi, không có ô nào thiếu số lần thực thi, hình ảnh hiển thị đầy đủ ngay trong tệp):

| Notebook | Số ô lệnh | Số hình nhúng |
|---|---:|---:|
| [`01_acf_pacf.ipynb`](../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) | 7 | 3 |
| [`02_white_noise.ipynb`](../../../src/lab/lab_1/notebook/02_white_noise.ipynb) | 6 | 3 |
| [`03_decomposition.ipynb`](../../../src/lab/lab_1/notebook/03_decomposition.ipynb) | 4 | 3 |
| [`04_data_quality.ipynb`](../../../src/lab/lab_1/notebook/04_data_quality.ipynb) | 14 | 7 |
| [`05_time_series_data_visualization.ipynb`](../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb) | 8 | 4 |

### N1 [RESOLVED] — Chỉ số Skewness/Kurtosis trong phần chữ lệch so với số thực tế

- **Tệp**: [`01_acf_pacf.ipynb`](../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb)
- **Vị trí**: ô văn bản số 7 (phần kết luận phân tích đơn biến) so với đầu ra của ô lệnh số 6
- **Hiện trạng**: bảng đầu ra ghi `Skewness = 0.5832`, `Kurtosis = -0.3649`; nhưng phần văn bản lại viết `Skewness = +0.5835`, `Kurtosis = -0.3938`.
- **Giá trị đúng**: `0.5832` và `-0.3649`.
- **Mức độ**: Cao (số liệu sai còn bị lặp lại vào báo cáo tổng hợp — xem mục R1).

### N2 [RESOLVED] — Ngoặc không cân ở mục 2.2

- **Tệp**: [`01_acf_pacf.ipynb`](../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb)
- **Vị trí**: ô văn bản số 11, dòng thứ 5
- **Nguyên văn**: `- Tính ACF (fft=False) và PACF (method="ldb") - Levinson–Durbin giữ hệ số ổn định trong [-1, 1]) đến **40 lags**.`
- **Vấn đề**: thừa một dấu `)` sau `[-1, 1]`; câu mở ngoặc tại cụm "Levinson–Durbin" nhưng không đóng đúng chỗ.
- **Mức độ**: Thấp (lỗi chữ).

### N3 [RESOLVED] — Nhãn liên kết ở phần đầu notebook 02 không khớp đích

- **Tệp**: [`02_white_noise.ipynb`](../../../src/lab/lab_1/notebook/02_white_noise.ipynb)
- **Vị trí**: ô văn bản số 0, dòng `- **Configuration**: ...`
- **Hiện trạng**: phần chữ hiển thị `../docs/ENV_SETUP_GUIDE.md`, nhưng địa chỉ thật lại trỏ tới `../../../../docs/description&report/lab1/ENV_SETUP_GUIDE.md`.
- **Vấn đề**: người đọc nhìn thấy một đường dẫn không tồn tại; phần chữ và đích đến bị lệch nhau.
- **Mức độ**: Trung bình.

### N4 [RESOLVED] — Nhãn liên kết ở phần đầu notebook 03 không khớp đích

- **Tệp**: [`03_decomposition.ipynb`](../../../src/lab/lab_1/notebook/03_decomposition.ipynb)
- **Vị trí**: ô văn bản số 0, cùng dòng Configuration
- **Vấn đề**: hoàn toàn giống mục N3.
- **Mức độ**: Trung bình.

### N5 [RESOLVED] — Mô tả điểm bất thường thiếu dấu ±

- **Tệp**: [`04_data_quality.ipynb`](../../../src/lab/lab_1/notebook/04_data_quality.ipynb)
- **Vị trí**: ô văn bản số 23
- **Nguyên văn**: "…tạo bằng cách cộng $5\sigma$ vào một số vị trí ngẫu nhiên…"
- **Thực tế trong mã nguồn**: chèn **$\pm 5\sigma$** (cả hai phía, hạt giống 42, 3 điểm).
- **Mức độ**: Trung bình (mô tả phương pháp không khớp với mã nguồn).

---

## 2. BÁO CÁO KẾT QUẢ (thư mục `results/`)

### R1 [RESOLVED] — Skewness/Kurtosis sai và bị lặp lại trong báo cáo tổng hợp

- **Tệp**: [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) mục §1.2 (dòng 103–104)
- **Hiện trạng**: ghi `Skewness = +0.5835`, `Kurtosis = -0.3938`.
- **Giá trị đúng**: `0.5832` và `-0.3649`.
- **Mức độ**: Cao (số liệu được công bố chính thức).

### R2 [RESOLVED] — Hệ số ACF độ trễ 40 của nhiễu trắng bị sai

- **Tệp**: [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) mục §3.3 (dòng 209)
- **Hiện trạng**: bảng ghi `-0.0024`; trong khi tệp `white_noise_acf.csv` thực tế là `-0.0022`.
- **Mức độ**: Trung bình.

### R3 [RESOLVED] — Nhận định về biểu đồ mùa vụ sai bản chất

- **Tệp**: [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) mục §6.1 (dòng 311)
- **Hiện trạng**: "Các đường biểu diễn của 12 năm xếp lớp gần như song song…".
- **Thực tế**: chuỗi AirPassengers có phương sai tăng theo mức (tính chất nhân), nên các đường **xòe rộng dần ra (fan out)** theo thời gian chứ không song song. Cách viết đúng: pha mùa vụ giữ nguyên hình dáng nhưng biên độ mở rộng dần.
- **Mức độ**: Cao (sai về mặt học thuật, ảnh hưởng tới kết luận chọn mô hình nhân tính).

### R4 [RESOLVED] — Mục lục có §7.2 nhưng phần thân không tồn tại, đồng thời thiếu phần đầu chuẩn

- **Tệp**: [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD)
- **Hiện trạng 1**: dòng 55 của mục lục trỏ tới `7.2. Lưu ý kỹ thuật khi triển khai dự báo 12 tháng tiếp theo`; nhưng tệp chỉ có `## 7. Kết luận` (dòng 325) và kết thúc tại dòng 336 — **không hề có mục §7.2**.
- **Hiện trạng 2**: tệp không có phần đầu 7 trường theo quy định tại [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md).
- **Mức độ**: Cao (mục lục hỏng và vi phạm quy chuẩn tài liệu).

### R5 [RESOLVED] — Báo cáo Bài tập 1 trỏ tới những tệp đã bị xóa

- **Tệp**: [`REPORT.md` (Bài tập 1)](../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md)
- **Dòng 7**: phần References trỏ tới `../../src/exercise_1_acf_pacf.py` — **tệp không tồn tại** (đã được tách thành 8 mô-đun).
- **Dòng 21**: hướng dẫn chạy `python src/lab/lab_1/src/exercise_1_acf_pacf.py` — đoạn mã này đã bị xóa.
- **Dòng 24**: trỏ tới `../../notebook/lab1_exercise1_acf_pacf.ipynb` — **tệp không tồn tại** (nay là `01_acf_pacf.ipynb`).
- **Tham chiếu tới `docs/huong_dan_cap_env.md`**: tệp này đã được đổi tên thành [ENV_SETUP_GUIDE.md](ENV_SETUP_GUIDE.md).
- **Mức độ**: Cao.

### R6 [RESOLVED] — Báo cáo tự sinh của Bài 4 và Bài 5: liên kết notebook sai cấp, thiếu phần đầu chuẩn

- **Tệp 1**: [`REPORT.md` (Bài tập 4)](../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md) dòng 5.
- **Tệp 2**: [`REPORT.md` (Bài tập 5)](../../../src/lab/lab_1/results/exercise_5_visualization/REPORT.md) dòng 5.
- **Hiện trạng**: liên kết `../notebook/...` sẽ được hiểu thành `results/notebook/...` (không tồn tại). Đường dẫn đúng phải là `../../notebook/...`.
- **Ngoài ra**: cả hai tệp đều thiếu phần đầu 7 trường theo MD_CONVENTION (chỉ có tiêu đề cấp 1 `# Exercise 4/5 - ...`).
- **Ghi chú**: đây là các tệp được sinh tự động — nếu sửa thì cần sửa ở phần sinh/tạo mẫu để tránh tái phát.
- **Mức độ**: Trung bình.

---

## 3. TÀI LIỆU README (THƯ MỤC GỐC LAB 1 VÀ `src/`)

### D1 [RESOLVED] — Ví dụ CSV đầu ra ở §7.2 sai tên cột và sai giá trị

- **Tệp**: [`README.md` (lab_1)](../../../src/lab/lab_1/README.md) dòng 700–704
- **Hiện trạng**: tên cột ghi `lag,acf,pacf,ci_bound`; dòng dữ liệu `12,0.7604,-0.0753,0.1633`; `24,0.5322,-0.0266,0.1633`.
- **Thực tế** (theo `acf_pacf_40lags.csv`): tên cột là `lag,ACF,PACF,ACF_significant_95pct,PACF_significant_95pct`; giá trị `PACF(12) = -0.1354`; `PACF(24) = 0.048`.
- **Mức độ**: Cao (người dùng sao chép ví dụ sẽ hiểu sai kết quả đầu ra).

### D2 [RESOLVED] — Tên cột CSV đầu vào ở §7.1 bị sai

- **Tệp**: [`README.md` (lab_1)](../../../src/lab/lab_1/README.md) dòng 689
- **Hiện trạng**: ghi `Month,Passengers`; trong khi tệp CSV gốc thực tế là `Month,#Passengers`.
- **Mức độ**: Thấp đến Trung bình.

### D3 [RESOLVED] — Số lượng hàm vẽ ở §3 đã lỗi thời

- **Tệp**: [`README.md` (lab_1)](../../../src/lab/lab_1/README.md) dòng 290
- **Hiện trạng**: "7 hàm vẽ công khai … + 1 hàm phụ nội bộ".
- **Thực tế** (xác nhận bằng AST): [`visualization.py`](../../../src/lab/lab_1/src/visualization.py) có **18 hàm công khai + 1 hàm phụ** mang tên `_draw_acf_with_bound`.
- **Mức độ**: Trung bình.

### D4 [RESOLVED] — Bảng ở §5.3 về thư mục `results/` thiếu Bài tập 5 và 6

- **Tệp**: [`README.md` (lab_1)](../../../src/lab/lab_1/README.md) dòng 565
- **Hiện trạng**: bảng chỉ liệt kê Bài tập 1 đến 4; trong khi §5.2 (dòng 518–524) và bảng tiến độ §3.1 đã liệt kê đầy đủ 6 thư mục.
- **Mức độ**: Thấp (thiếu nhất quán nội bộ).

### D5 [RESOLVED] — Tài liệu `src/README.md` đếm sai số hàm

- **Tệp**: [`README.md` (src)](../../../src/lab/lab_1/src/README.md) dòng 27
- **Hiện trạng**: ghi "13 hàm vẽ chuẩn hóa (bao gồm 4 hàm Bài 5)" nhưng ngay trên cùng dòng lại liệt kê 17 tên hàm; thực tế là 18 hàm công khai + 1 hàm phụ.
- **Mức độ**: Trung bình.

---

## 4. `AUDIT_REPORT.md` — CHƯA ĐẦY ĐỦ CHO LAB 1

Tệp: [AUDIT_REPORT.md](AUDIT_REPORT.md) (162 dòng, tiêu đề "BÁO CÁO KIỂM ĐỊNH KIẾN TRÚC & SỐ LIỆU (LAB 1, BÀI TẬP 1, 4 & 5)").

### A1 [RESOLVED] — Thiếu hoàn toàn phần kiểm định Bài tập 2 và Bài tập 3

- Cấu trúc hiện có: §1 đối chiếu yêu cầu (Bài 1); §2 danh mục sản phẩm; §3 số liệu định lượng; §4 hệ thống kiểm thử 4 tầng; §5 ghi chú kỹ thuật; §6 Bài tập 4; §7 Bài tập 5; §8 Bài tập 6.
- **Không có phần nào kiểm định Bài tập 2 (White Noise) và Bài tập 3 (Decomposition)** — dù cả hai bài đều có notebook, sản phẩm đầu ra, kiểm thử và số liệu riêng.
- **Đây là lỗ hổng lớn nhất của tài liệu kiểm định.**
- **Đã khắc phục**: [`AUDIT_REPORT.md`](AUDIT_REPORT.md) Phụ lục A.2/A.3 bổ sung đầy đủ kiểm định Bài 2 (White Noise) và Bài 3 (Decomposition) theo 3 trục: yêu cầu → bằng chứng, số liệu đối chiếu `summary.json`, kiểm chứng unit/smoke/integration test.

### A2 [RESOLVED] — Số lượng mô-đun đã lỗi thời

- §1 mục 3 (dòng 21): ghi "5 module đơn nhiệm trong `src/`" — thực tế hiện có **8 mô-đun**: `config_loader`, `data_loader`, `autocorrelation`, `white_noise`, `decomposition`, `data_quality`, `visualization`, `artifact_io`. **Đã khắc phục**: báo cáo mới ghi nhận đúng 8 mô-đun (Phụ lục A.1).

### A3 [RESOLVED] — Tuyên bố "0 broken links" (không có liên kết hỏng) trái với thực tế

- §8 mục 4 (dòng 162): ghi "…96 passed; 0 broken links, 0 emojis".
- Thực tế đang tồn tại liên kết hỏng tại các mục R5, R6, P1, P2, P4 (xem §2 và §5 của tài liệu này). **Đã khắc phục**: tuyên bố được thu hẹp thành "0 broken links trong `src/lab/lab_1/`"; các phát hiện `docs/plan/` đã sửa hết (xem [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md)).

### A4 [RESOLVED] — Không tuân theo mẫu `CODEBASE_AUDIT_TEMPLATE.md`

Các phần bắt buộc còn thiếu (đều đã được bổ sung trong [`AUDIT_REPORT.md`](AUDIT_REPORT.md) bản mới, 13 chương theo mẫu):

| Phần theo mẫu | Có trong AUDIT_REPORT? |
|---|---|
| Tóm tắt điều hành (Executive Summary) | ❌ |
| Tổng hợp phát hiện (mã / mức độ / trạng thái) | ❌ |
| Đánh giá bảo mật (Security Review) | ❌ |
| Đánh giá phụ thuộc (Dependencies Review) | ❌ |
| Đánh giá hiệu năng (Performance Review) | ❌ |
| Tuân thủ quy chuẩn (Compliance) | ❌ |
| Phân tích rủi ro (Risk Analysis) | ❌ |
| Kế hoạch hành động P0–P2 | ❌ |
| Chữ ký xác nhận (Signatures) | ❌ |

### A5 [RESOLVED] — Những phần đã viết thì số liệu **khớp**

- 96 kiểm thử đạt; 144 quan sát; tần suất `MS`; ngưỡng tin cậy `±0.1633`; nhiễu trắng n=1000 với hạt giống 42 có ngưỡng `±0.0620`; 12 điểm thiếu (8,33%); 3 điểm bất thường `±5σ`; ACF/PACF dùng phương pháp LDB; STL `robust=True` kết hợp phân rã cổ điển nhân tính.
- Kết luận: vấn đề nằm ở **thiếu phạm vi (Bài 2, 3) và thiếu cấu trúc theo mẫu**, không phải sai số liệu.

---

## 5. LIÊN KẾT HỎNG VÀ THAM CHIẾU CŨ (thư mục `docs/plan/`)

### P1 [RESOLVED] — Kế hoạch Bài tập 1 sai cấp đường dẫn và trỏ tới tệp đã xóa

- **Tệp**: [`LAB1_EX1_ACF_PACF_AIRPASSENGERS_PLAN.md`](../../plan/plan_before_process/lab1/LAB1_EX1_ACF_PACF_AIRPASSENGERS_PLAN.md)
- **Sai cấp**: từ thư mục kế hoạch cần tới 4 cấp `../../../../` mới về được thư mục gốc; nhưng tệp chỉ dùng `../../../src/...` (các dòng 42, 54, 56–63, 90).
- **Tệp đã xóa hoặc đổi tên nhưng vẫn còn được tham chiếu**:
  - `exercise_1_acf_pacf.py` (dòng 56; và 5 lần trong toàn tệp)
  - `lab1_exercise1_acf_pacf.ipynb` (dòng 57)
  - `docs/data.md`, `docs/audit_code.md` (dòng 62, 90) — nay là [DATA_DESCRIPTION.md](DATA_DESCRIPTION.md) và [AUDIT_REPORT.md](AUDIT_REPORT.md)
  - `huong_dan_cap_env.md` (dòng 42, 62) — nay là [ENV_SETUP_GUIDE.md](ENV_SETUP_GUIDE.md)
  - `test_exercise_1_acf_pacf.py` (dòng 50, 63) — nay là `test_lab1_deliverables.py`
- **Mức độ**: Cao.

### P2 [RESOLVED] — Liên kết dạng ngoặc nhọn `<../../rule_for_human&AI/...>` không hiển thị được và sai cấp

- **Tệp**: [`LAB1_EX2_WHITE_NOISE_PLAN.md`](../../plan/plan_before_process/lab1/LAB1_EX2_WHITE_NOISE_PLAN.md) dòng 7.
- **Tệp**: [`LAB1_EX3_DECOMPOSITION_PLAN.md`](../../plan/plan_before_process/lab1/LAB1_EX3_DECOMPOSITION_PLAN.md) dòng 37–39.
- **Tệp**: [`REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md`](../../plan/plan_before_process/lab1/REFACTOR_GOVERNANCE_DOCS_AGENT_CONFIGS_PLAN.md) dòng 106–107, 116–117.
- **Vấn đề**: dùng cặp ngoặc nhọn `<...>` khiến Markdown hiểu nhầm thành thẻ HTML nên không tạo thành liên kết; đồng thời từ thư mục `lab1/` phải dùng 3 cấp `../../../rule_for_human&AI/...` chứ không phải 2 cấp `../../`.
- **Mức độ**: Trung bình.

### P3 [RESOLVED] — Thiếu tệp kế hoạch cho Bài tập 4 và Bài tập 6

- Thư mục [`plan_before_process/lab1/`](../../plan/plan_before_process/lab1/) hiện chỉ có kế hoạch của Bài 1, Bài 2, Bài 3, Bài 5 và tệp REFACTOR.
- **Không có** kế hoạch cho Bài tập 4 (Data Quality) và Bài tập 6 (Final Report) — dù các bài còn lại đều có.
- **Mức độ**: Trung bình (vi phạm nguyên tắc lập kế hoạch trước khi làm: thiếu bằng chứng).

### P4 [RESOLVED] — Tài liệu kế hoạch tổng quan trỏ sai tên tệp

- **Tệp**: [`LAB1-PLAN.MD`](../../plan/plan_overview/lab1/LAB1-PLAN.MD)
- Trỏ tới `LAB1_FINAL_REPORT.md` (dòng 200, 205) — tên thật là [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD).
- Trỏ tới `05_visualization.ipynb` (dòng 150, 229) — tên thật là [`05_time_series_data_visualization.ipynb`](../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb).
- Vẫn còn nhắc tới `exercise_1_acf_pacf.py`, `audit_code.md`, `huong_dan_cap_env.md` (dòng 90, 119–120, 236) dù các tệp này đã được tái cấu trúc.
- **Mức độ**: Trung bình đến Cao.

---

## 6. HẠNG MỤC ĐÃ KIỂM TRA VÀ ĐẠT (KHÔNG CẦN SỬA)

| # | Hạng mục | Bằng chứng |
|---|---|---|
| OK1 | 96/96 kiểm thử đạt ở cả 4 tầng | lệnh `pytest src/lab/lab_1 -q` |
| OK2 | Tệp `.env` không bị đưa vào kho mã | `.gitignore` dòng 112 khớp với `src/lab/lab_1/.env`; `git ls-files` không liệt kê tệp này |
| OK3 | Số liệu cốt lõi | 144 quan sát; tần suất `MS`; ngưỡng tin cậy `±0.1633`; nhiễu trắng n=1000 hạt giống 42 có ngưỡng `±0.0620`; 12 điểm thiếu (8,33%); 3 điểm bất thường `±5σ` |
| OK4 | Phương pháp tính ACF/PACF | dùng thuật toán LDB, không còn hiện tượng bùng nổ số liệu kiểu Yule–Walker (`PACF(39)` không còn xấp xỉ 37,1) |
| OK5 | Phân rã chuỗi thời gian | STL với `robust=True` (trên cả chuỗi gốc và log) kết hợp phân rã cổ điển nhân tính |
| OK6 | Kiến trúc thư mục `src/` | 8 mô-đun + 1 hàm phụ `_draw_acf_with_bound` (phân tích AST xác nhận 19 định nghĩa hàm) |
| OK7 | Thực thi notebook | 5/5 notebook sạch, đầy đủ đầu ra và hình ảnh hiển thị trực tiếp |

---

## 7. BẢNG ƯU TIÊN, KIỂM TRA VÀ TRẠNG THÁI KHẮC PHỤC

| Mức | Mã lỗi | Việc cần làm | Trạng thái |
|---|---|---|---|
| 🔴 P0 | A1, A4 | Viết bổ sung phần kiểm định Bài tập 2 và 3; tái cấu trúc AUDIT_REPORT theo mẫu | `DONE` |
| 🔴 P0 | R1, N1 | Sửa skewness/kurtosis về `0.5832` / `-0.3649` | `DONE` |
| 🔴 P0 | R3 | Viết lại nhận định mùa vụ: "pha giữ nguyên, biên độ mở rộng dần (fan out)" | `DONE` |
| 🔴 P0 | R4 | Bổ sung §7.2; thêm phần đầu 7 trường | `DONE` |
| 🟠 P1 | R2, A2, A3 | Sửa `-0.0024` → `-0.0022`; 5 → 8 mô-đun; hiệu chỉnh tuyên bố link | `DONE` |
| 🟠 P1 | R5, R6, P1, P2, P4 | Sửa liên kết hỏng và tên tệp cũ | `DONE` |
| 🟠 P1 | P3 | Bổ sung kế hoạch Bài 4 và Bài 6 (hoặc ghi chú rõ lý do) | `DONE` — đã ghi chú rõ trong [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md) §4 và action P2.1 của [`AUDIT_REPORT.md`](AUDIT_REPORT.md) |
| 🟡 P2 | D1–D5 | README: số hàm, ví dụ CSV, `Month,#Passengers`, bảng §5.3 | `DONE` |
| 🟡 P2 | N2, N3, N4, N5 | Ngoặc ô 11, `±5σ` ô 23, nhãn link notebook 02/03 | `DONE` |

### Bảng trạng thái cuối cùng

| Nhóm | Mã lỗi | Trạng thái | Bằng chứng |
|---|---|---|---|
| Notebook | N1, N2, N3, N4, N5 | `RESOLVED` | Kiểm tra ASCII/JSON trên 5 notebook; `±5σ` khớp `direction = rng.choice([-1.0, 1.0])` |
| Báo cáo kết quả | R1, R2, R3, R4, R5, R6 | `RESOLVED` | Đối chiếu `summary.json`, CSV; header 7 trường; 0 liên kết hỏng |
| README | D1, D2, D3, D4, D5 | `RESOLVED` | CSV mẫu, AST `visualization.py` (18 public + 1 helper) |
| AUDIT_REPORT | A1, A2, A3, A4, A5 | `RESOLVED` | 13 chương theo mẫu; Phụ lục A bao phủ Bài 1–6; 88 liên kết nội bộ hợp lệ |
| Kế hoạch | P1, P2, P3, P4 | `RESOLVED` | 422 liên kết trong 15 tệp: 0 hỏng; P3 ghi chú rõ tại action P2.1 |

### Danh mục kiểm tra sau khi sửa (đã hoàn thành)


- [x] Lệnh `pytest src/lab/lab_1 -q` → **96 kiểm thử đạt** (chạy lại 2026-12-13).
- [x] Chỉ sửa ô văn bản, không sửa ô lệnh — đầu ra notebook không đổi; đã kiểm chứng 5/5 notebook sạch.
- [x] Quét 422 liên kết tương đối trong 15 tệp: **0 liên kết hỏng** (bao gồm `results/` và `docs/plan/`).
- [x] [`AUDIT_REPORT.md`](AUDIT_REPORT.md) có đủ kiểm định Bài 1–6 (Phụ lục A) và đúng cấu trúc 13 chương.
- [x] Mọi tệp `.md` đã sửa đều được cập nhật `Last Updated` theo [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md).

---

[⬆ Quay lại đầu trang](#ghi-chú-kiểm-tra-tài-liệu-lab-1--danh-sách-lỗi-cần-khắc-phục)
