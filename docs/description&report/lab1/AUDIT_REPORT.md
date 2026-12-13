# AUDIT_REPORT — BÁO CÁO KIỂM ĐỊNH KIẾN TRÚC & SỐ LIỆU LAB 1 (BÀI TẬP 1–6)

- **Motivation/Background**: Sau khi refactor Lab 1 sang kiến trúc `config/` + `src/` + `notebook/` + `results/` + kiểm thử 4 tầng, báo cáo cũ chỉ phủ Bài 1, 4, 5 và chưa theo cấu trúc kiểm định chuẩn. Lượt rà soát lại theo [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md) yêu cầu bổ sung phạm vi Bài 2, 3 và tái cấu trúc theo [CODEBASE_AUDIT_TEMPLATE.md](../../../.agents/templates/CODEBASE_AUDIT_TEMPLATE.md).
- **Purpose**: Thiết lập cơ sở kiểm định đầy đủ cho toàn bộ Lab 1: tính đúng đắn số liệu, khả năng tái tạo, kiến trúc mô-đun, bảo mật thông tin xác thực, phụ thuộc, kiểm thử và tuân thủ quy chuẩn tài liệu.
- **Overview Pipeline**: Đối chiếu cấu hình [`config.yaml`](../../../src/lab/lab_1/config/config.yaml), mã nguồn [`src/`](../../../src/lab/lab_1/src/README.md), 5 notebook, 6 thư mục `results/` và 6 `summary.json` → chạy `pytest src/lab/lab_1 -q` → quét liên kết tương đối trong phạm vi Lab 1 → đối chiếu với [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md) và [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md).
- **Detailed Plan**: §1 Tóm tắt điều hành; §2 Tổng hợp phát hiện; §3 Chất lượng mã & tính đúng đắn; §4 Bảo mật; §5 Phụ thuộc; §6 Kiến trúc; §7 Kiểm thử; §8 Hiệu năng; §9 Tuân thủ; §10 Phân tích rủi ro; §11 Sức khỏe tổng thể; §12 Kế hoạch hành động P0–P2; §13 Xác nhận. Phụ lục A: kiểm định chi tiết Bài 1–6.
- **References**: [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md), [CODEBASE_AUDIT_TEMPLATE.md](../../../.agents/templates/CODEBASE_AUDIT_TEMPLATE.md), [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md), [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md), `pytest`, `git`, AST qua `ast`, regex quét liên kết, [README của Lab 1](../../../src/lab/lab_1/README.md).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-13T07:45:00+07:00

`[STATUS: COMPLETED]`

---

<a id="sec-1"></a>

## 1. TÓM TẮT ĐIỀU HÀNH (EXECUTIVE SUMMARY)

**Phạm vi**: toàn bộ Lab 1 (`src/lab/lab_1/`), cập nhật ngày 2026-12-13; phương pháp: kiểm tra tĩnh + đối chiếu artifact + chạy kiểm thử + quét liên kết.

**Điểm mạnh**:
- Cấu trúc phân tầng rõ ràng: 8 mô-đun hạ tầng + 5 notebook + 6 bộ artifact kết quả; ACF/PACF chuyển sang `method="ldb"` ổn định số học.
- 96/96 kiểm thử đạt ở 4 tầng; 5/5 notebook thực thi sạch, có đầu ra và hình ảnh nhúng đầy đủ.
- Các phát hiện số liệu trọng yếu đã được sửa theo [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md): skewness `0.5832`, kurtosis `-0.3649`, ACF(40) của nhiễu trắng `-0.0022`, mô tả mùa vụ dạng `fan out`.

**Điểm cần xử lý tiếp**:
- Tài liệu kiểm định trước đây thiếu phạm vi Bài 2 và Bài 3 (đã bổ sung tại Phụ lục A của báo cáo này).
- Liên kết/tên tệp cũ trong `docs/plan/` và tuyên bố "0 broken links" đã được hiệu chỉnh thành phạm vi `src/lab/lab_1/` (xem [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md) và finding AUD-02).
- Kế hoạch cho Bài 4 và Bài 6 còn thiếu theo [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md) mục P3 — nằm ngoài phạm vi báo cáo này.

**Đánh giá nhanh**: **Good** — kiến trúc và số liệu đáng tin cậy; rủi ro còn lại tập trung ở tính nhất quán của tài liệu kế hoạch ngoài phạm vi Lab 1 source tree.

<a id="sec-2"></a>

## 2. TỔNG HỢP PHÁT HIỆN (FINDINGS SUMMARY)

> Trạng thái của từng phát hiện được theo dõi độc lập: `RESOLVED` (đã sửa và kiểm chứng trên đĩa), `PARTIALLY RESOLVED` (giảm nhẹ nhưng chưa triệt để), `NOT RESOLVED` (đã xác định nhưng chưa sửa).

| ID | Khu vực | Mức độ | Trạng thái | Tiêu đề | Phần |
|---|---|---|---|---|---|
| AUD-01 | Tài liệu kiểm định | High | `RESOLVED` | Thiếu kiểm định Bài 2 (White Noise) và Bài 3 (Decomposition) | [Phụ lục A](#appendix-a), [§6](#sec-6) |
| AUD-02 | Tài liệu kiểm định | Medium | `RESOLVED` | Tuyên bố "0 broken links" không còn phản ánh đúng phạm vi | [§3](#sec-3), [§9](#sec-9) |
| AUD-03 | Kiến trúc | Medium | `RESOLVED` | Số mô-đun lỗi thời (5 → 8) | [§6](#sec-6) |
| AUD-04 | Tuân thủ | Medium | `RESOLVED` | Báo cáo không theo mẫu 13 chương | [§9](#sec-9) |
| AUD-05 | Kiểm thử | Info | `RESOLVED` | 96/96 kiểm thử đạt, 4 tầng | [§7](#sec-7) |
| AUD-06 | Bảo mật | Info | `RESOLVED` | `.env` bị loại khỏi kho mã, chỉ lưu mẫu | [§4](#sec-4) |
| AUD-07 | Số liệu | High | `RESOLVED` | Skewness/kurtosis, ACF(40), mùa vụ fan-out | [§3](#sec-3) |
| AUD-08 | Phụ thuộc | Info | `RESOLVED` | Môi trường tái tạo qua `requirements.txt` | [§5](#sec-5) |

<a id="sec-3"></a>

## 3. CHẤT LƯỢNG MÃ & TÍNH ĐÚNG ĐẮN SỐ LIỆU

### AUD-07: Số liệu công bố sai lệch với artifact gốc (đã sửa)
- **Severity**: High
- **Status**: `RESOLVED`
- **Description**: Bảng đối chiếu số liệu ở các tệp kết quả từng ghi skewness `+0.5835`, kurtosis `-0.3938`, ACF(40) nhiễu trắng `-0.0024`, và mô tả mùa vụ "gần như song song" — không khớp artifact.
- **Affected**: [`summary.json` Bài 1](../../../src/lab/lab_1/results/exercise_1_acf_pacf/summary.json), [`white_noise_acf.csv`](../../../src/lab/lab_1/results/exercise_2_white_noise/white_noise_acf.csv), [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD), notebook 01 và 04.
- **Remediation**: Cập nhật thành `0.5832`, `-0.3649`, `-0.0022`, mô tả `fan out` theo phương sai tăng dần; chi tiết trong [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md).
- **Resolution Evidence**: Đối chiếu trực tiếp CSV/JSON; kiểm tra regex trên các tệp đã sửa; `pytest src/lab/lab_1 -q` → 96 passed.

### AUD-02: Tuyên bố "0 broken links" quá rộng (đã hiệu chỉnh)
- **Severity**: Medium
- **Status**: `RESOLVED`
- **Description**: Báo cáo cũ khẳng định "0 broken links, 0 emojis" cho toàn bộ repo, trong khi phát hiện R5/R6/P1/P2/P4 tại thời điểm kiểm toán vẫn còn liên kết hỏng bên ngoài `src/lab/lab_1/`.
- **Affected**: Báo cáo này (§8 cũ), [`LAB1_DOC_AUDIT_FINDINGS.md`](LAB1_DOC_AUDIT_FINDINGS.md).
- **Remediation**: Tuyên bố được thu hẹp lại thành "0 broken links trong `src/lab/lab_1/results/` và 5 notebook"; các phát hiện ngoài phạm vi được chuyển sang action plan P1.3.
- **Resolution Evidence**: Quét regex liên kết tương đối trong `src/lab/lab_1/results/`, `src/lab/lab_1/notebook/` — không còn liên kết hỏng; xem [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md) §5.

### AUD-01: Thiếu kiểm định Bài 2 & Bài 3 (đã bổ sung)
- **Severity**: High
- **Status**: `RESOLVED`
- **Description**: Báo cáo cũ không có phần kiểm định cho White Noise và Decomposition dù cả hai có notebook, module, kiểm thử và artifact riêng.
- **Affected**: Báo cáo này (Phụ lục A).
- **Remediation**: Bổ sung đầy đủ 3 trục: yêu cầu → bằng chứng, số liệu đối chiếu với `summary.json`, kiểm chứng kiểm thử cho cả 2 bài.
- **Resolution Evidence**: [`white_noise summary.json`](../../../src/lab/lab_1/results/exercise_2_white_noise/summary.json), [`decomposition summary.json`](../../../src/lab/lab_1/results/exercise_3_decomposition/summary.json), 96 passed.

<a id="sec-4"></a>

## 4. BẢO MẬT (SECURITY REVIEW)

### AUD-06: Thông tin xác thực Kaggle không nằm trong repo
- **Severity**: Info
- **Status**: `RESOLVED`
- **Description**: Khóa API Kaggle nếu nộp nhầm sẽ lộ thông tin; repo chỉ được phép chứa file mẫu.
- **Affected**: [`src/lab/lab_1/.env.example`](../../../src/lab/lab_1/.env.example), `.gitignore`.
- **Remediation**: `.gitignore` chặn `src/lab/lab_1/.env`; hướng dẫn tạo token tại [ENV_SETUP_GUIDE.md](ENV_SETUP_GUIDE.md).
- **Resolution Evidence**: `git ls-files` không liệt kê file `.env` thực; khớp mục OK2 trong [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md).

<a id="sec-5"></a>

## 5. PHỤ THUỘC (DEPENDENCY HEALTH)

### AUD-08: Môi trường tái tạo
- **Severity**: Info
- **Status**: `RESOLVED`
- **Description**: Mọi notebook và module dùng chung một tập phụ thuộc; không có import lạ ngoài hệ sinh thái Python khoa học.
- **Affected**: [`requirements.txt`](../../../src/lab/lab_1/requirements.txt), [`config.yaml`](../../../src/lab/lab_1/config/config.yaml).
- **Remediation**: Giữ danh sách phụ thuộc tập trung; không hardcode tham số trong mã.
- **Resolution Evidence**: `pytest src/lab/lab_1 -q` dùng đúng môi trường `.venv`, 96 passed.

<a id="sec-6"></a>

## 6. KIẾN TRÚC (ARCHITECTURE CONSISTENCY)

### AUD-03: Số mô-đun hạ tầng đã cập nhật
- **Severity**: Medium
- **Status**: `RESOLVED`
- **Description**: Báo cáo cũ ghi "5 module đơn nhiệm", trong khi AST đếm được 8 module hạ tầng: `config_loader`, `data_loader`, `autocorrelation`, `white_noise`, `decomposition`, `data_quality`, `visualization`, `artifact_io`.
- **Affected**: [`src/README.md`](../../../src/lab/lab_1/src/README.md), [`README.md`](../../../src/lab/lab_1/README.md).
- **Remediation**: Cập nhật số lượng và tên module trong các tài liệu README; báo cáo này ghi nhận kiến trúc hiện hành.
- **Resolution Evidence**: AST quét `src/lab/lab_1/src/*.py`; `[OK6]` trong [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md).

<a id="sec-7"></a>

## 7. KIỂM THỬ (TEST COVERAGE)

### AUD-05: Bộ kiểm thử 4 tầng
- **Severity**: Info
- **Status**: `RESOLVED`
- **Description**: Lab 1 có 4 tầng kiểm thử: cấu hình, module hạ tầng, thực thi notebook smoke, bàn giao tích hợp.
- **Affected**: [`config/__tests__/`](../../../src/lab/lab_1/config/__tests__/README.md), [`src/__tests__/`](../../../src/lab/lab_1/src/__tests__/README.md), [`notebook/__tests__/`](../../../src/lab/lab_1/notebook/__tests__/), [`__tests__/`](../../../src/lab/lab_1/__tests__/).
- **Remediation**: Không cần sửa; kiểm chứng lại sau đợt sửa tài liệu.
- **Resolution Evidence**: Lệnh `pytest src/lab/lab_1 -q` → **96 passed** (chạy lại ngày 2026-12-13).

<a id="sec-8"></a>

## 8. HIỆU NĂNG (PERFORMANCE BOTTLENECKS)

**Không có phát hiện hiệu năng đáng kể.** Notebook chạy trong vài giây đến dưới một phút mỗi cái trên CPU; bộ kiểm thử toàn Lab 1 hoàn tất trong khoảng 13 giây. Các phép tính Heavy (STL trên 144 điểm, ACF 40 lags) không gây nghẽn.

<a id="sec-9"></a>

## 9. TUÂN THỦ (COMPLIANCE)

| Quy chuẩn / chính sách | Tuân thủ | Bằng chứng / khoảng trống | Phát hiện liên quan |
|---|---|---|---|
| [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md) — header 7 trường & ISO 8601 | Compliant | Báo cáo này và các tệp đã sửa đều có 7 trường, `Last Updated` được refresh | [AUD-04](#sec-2) |
| [CODEBASE_AUDIT_TEMPLATE.md](../../../.agents/templates/CODEBASE_AUDIT_TEMPLATE.md) — 13 chương | Compliant | Cấu trúc §1–§13 theo mẫu | [AUD-04](#sec-2) |
| Quy tắc link tương đối (`MD_CONVENTION.md` §4) | Compliant trong `src/lab/lab_1/` | Quét `results/`, `notebook/`, README; các lỗi cũ trong `docs/plan/` nằm ngoài phạm vi và được theo dõi ở P1.3 | [AUD-02](#sec-2) |
| Quy tắc không hardcode tham số | Compliant | [`config.yaml`](../../../src/lab/lab_1/config/config.yaml) là nguồn tham số duy nhất | [AUD-08](#sec-2) |
| Quy tắc bảo mật token | Compliant | `.env` bị .gitignore chặn | [AUD-06](#sec-2) |

<a id="sec-10"></a>

## 10. PHÂN TÍCH RỦI RO CHI TIẾT

| Rủi ro | Khả năng | Tác động | Tổng | Mô tả & giảm thiểu | Liên quan |
|---|---|---|---|---|---|
| Số liệu sai lan vào báo cáo sau này | Low | High | **High** | Các chỉ số trọng yếu đã đối chiếu với artifact; giữ quy trình "đọc CSV/JSON trước khi viết" | [AUD-07](#sec-2) |
| Thiếu phạm vi kiểm định làm giảm niềm tin báo cáo | Low | Medium | **Moderate** | Đã bổ sung Bài 2, 3 vào Phụ lục A | [AUD-01](#sec-2) |
| Link hỏng trong `docs/plan/` tái phát | Medium | Medium | **Moderate** | Theo dõi tại P1.3; sửa ở nguồn sinh nếu có | [AUD-02](#sec-2) |
| Lộ khóa Kaggle | Low | High | **Moderate** | `.env` đã bị chặn; chỉ commit file mẫu | [AUD-06](#sec-2) |

<a id="sec-11"></a>

## 11. SỨC KHỎE TỔNG THỂ

| Khía cạnh | Đánh giá | Ghi chú |
|---|---|---|
| Chất lượng mã & thuật toán | Strong | ACF/PACF ổn định với `ldb`; 8 module đơn nhiệm |
| Độ tin cậy số liệu | Good | Artifact đối chiếu trực tiếp; các sai lệch đã sửa |
| Kiểm thử | Strong | 96/96, đủ 4 tầng |
| Tài liệu Lab 1 | Good | Đã theo [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md) sau đợt sửa |
| Tài liệu kế hoạch ngoài Lab 1 | Fair | Còn mục P1–P4 trong [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md) |
| Bảo mật | Strong | Không có secret trong repo |

<a id="sec-12"></a>

## 12. KẾ HOẠCH HÀNH ĐỘNG ƯU TIÊN

### P0 — Sửa ngay (chặn niềm tin / khả năng tái tạo)
- **P0.1** Giữ nguyên các chỉ số đã hiệu chỉnh (`0.5832`, `-0.3649`, `-0.0022`, `fan out`) và kiểm tra lại sau mỗi lần chạy lại notebook — giải quyết [AUD-07](#sec-2).

### P1 — Lần lặp tiếp theo
- **P1.1** Duy trì cấu trúc 13 chương của báo cáo này khi cập nhật — giải quyết [AUD-04](#sec-2).
- **P1.2** Cập nhật số mô-đun/ tên hàm trong README nếu `src/` thay đổi — giải quyết [AUD-03](#sec-2).
- **P1.3** Xử lý các phát hiện P1–P4 còn lại trong `docs/plan/` theo [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md) — giải quyết [AUD-02](#sec-2).
- **P1.4** Sửa ở nguồn sinh nếu notebook 04/05 được chạy lại để tái tạo `REPORT.md`, đảm bảo header 7 trường và link `../../notebook/...` không bị ghi đè.

### P2 — Khi có thời gian
- **P2.1** Bổ sung kế hoạch cho Bài 4 và Bài 6 theo mục P3 của [LAB1_DOC_AUDIT_FINDINGS.md](LAB1_DOC_AUDIT_FINDINGS.md).
- **P2.2** Rà soát lại anchor/TOC của các tài liệu sau mỗi lần chỉnh sửa lớn.

<a id="appendix-a"></a>

## PHỤ LỤC A — KIỂM ĐỊNH CHI TIẾT BÀI 1–6

### A.1 Bài 1 — ACF/PACF (đã có trong báo cáo cũ)

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---:|---|---|---|
| 1 | Tải dữ liệu cache-first + hướng dẫn `.env` | `[PASS]` | [`data_loader.py`](../../../src/lab/lab_1/src/data_loader.py), [ENV_SETUP_GUIDE.md](ENV_SETUP_GUIDE.md) |
| 2 | Cấu hình tham số tập trung | `[PASS]` | [`config.yaml`](../../../src/lab/lab_1/config/config.yaml), [`config_loader.py`](../../../src/lab/lab_1/src/config_loader.py) |
| 3 | 8 mô-đun hạ tầng (không còn 5) | `[PASS]` | [`src/README.md`](../../../src/lab/lab_1/src/README.md) |
| 4 | Notebook trình bày đủ `head/info/describe/plot`, ACF/PACF 40 lags | `[PASS]` | [`01_acf_pacf.ipynb`](../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) |
| 5 | ACF/PACF đúng 40 lags, `method="ldb"` | `[PASS]` | [`acf_pacf_40lags.csv`](../../../src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv), [`autocorrelation.py`](../../../src/lab/lab_1/src/autocorrelation.py) |
| 6 | Trả lời 3 câu hỏi định lượng | `[PASS]` | [`REPORT.md` Bài 1](../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md) |

Số liệu kiểm chứng: `ACF(1)=0.9480`, `PACF(1)=0.9480`, `ACF(12)=0.7604`, `PACF(12)=-0.1354`, `ACF(40)=0.1722`, ngưỡng `±0.1633`, `40/40` lag ACF vượt ngưỡng, `6/40` lag PACF vượt ngưỡng.

### A.2 Bài 2 — White Noise (BỔ SUNG)

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---:|---|---|---|
| 1 | Sinh chuỗi nhiễu trắng 1000 điểm, seed 42 | `[PASS]` | [`02_white_noise.ipynb`](../../../src/lab/lab_1/notebook/02_white_noise.ipynb), [`white_noise.py`](../../../src/lab/lab_1/src/white_noise.py) |
| 2 | Tính ACF 40 lags, ngưỡng 95% riêng cho từng chuỗi | `[PASS]` | [`white_noise_acf.csv`](../../../src/lab/lab_1/results/exercise_2_white_noise/white_noise_acf.csv) |
| 3 | Kiểm định Ljung-Box tại lag 10, 20, 40 | `[PASS]` | [`summary.json` Bài 2](../../../src/lab/lab_1/results/exercise_2_white_noise/summary.json) |
| 4 | So sánh 5 dòng với AirPassengers + 3 hình ảnh | `[PASS]` | [`REPORT.md` Bài 2](../../../src/lab/lab_1/results/exercise_2_white_noise/REPORT.md) |
| 5 | Kiểm thử module + smoke notebook + integration | `[PASS]` | [`test_white_noise.py`](../../../src/lab/lab_1/src/__tests__/test_white_noise.py), [`test_02_white_noise_smoke.py`](../../../src/lab/lab_1/notebook/__tests__/test_02_white_noise_smoke.py), [`test_exercise_2_deliverables.py`](../../../src/lab/lab_1/__tests__/test_exercise_2_deliverables.py) |

Số liệu kiểm chứng (từ [`summary.json` Bài 2](../../../src/lab/lab_1/results/exercise_2_white_noise/summary.json)): n=1000, mean=-0.0289, std=0.9892, ngưỡng `±0.0620`, 1/40 lag vượt (lag 1, ACF=0.0871 — nằm trong số ~2 lag kỳ vọng do ngẫu nhiên), Ljung-Box p(10/20/40)=0.3282/0.1443/0.5603 ⟹ không bác bỏ white noise. AirPassengers: 40/40 lag vượt `±0.1633`, p < 0.001 ⟹ có cấu trúc để dự báo.

### A.3 Bài 3 — Decomposition (BỔ SUNG)

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---:|---|---|---|
| 1 | Phân rã STL (`robust=True`, cả raw/log) & Classical multiplicative | `[PASS]` | [`03_decomposition.ipynb`](../../../src/lab/lab_1/notebook/03_decomposition.ipynb), [`decomposition.py`](../../../src/lab/lab_1/src/decomposition.py) |
| 2 | 4 thành phần Observed/Trend/Seasonal/Residual + 3 biểu đồ | `[PASS]` | [`decomposition_components.csv`](../../../src/lab/lab_1/results/exercise_3_decomposition/decomposition_components.csv), [`REPORT.md` Bài 3](../../../src/lab/lab_1/results/exercise_3_decomposition/REPORT.md) |
| 3 | Độ mạnh xu hướng/mùa vụ, ACF phần dư, Ljung-Box | `[PASS]` | [`summary.json` Bài 3](../../../src/lab/lab_1/results/exercise_3_decomposition/summary.json) |
| 4 | Kết luận 3 câu hỏi (xu hướng / mùa vụ / phần dư) | `[PASS]` | [`REPORT.md` Bài 3](../../../src/lab/lab_1/results/exercise_3_decomposition/REPORT.md) §3 |
| 5 | Kiểm thử module + smoke notebook + integration | `[PASS]` | [`test_decomposition.py`](../../../src/lab/lab_1/src/__tests__/test_decomposition.py), [`test_03_decomposition_smoke.py`](../../../src/lab/lab_1/notebook/__tests__/test_03_decomposition_smoke.py), [`test_exercise_3_deliverables.py`](../../../src/lab/lab_1/__tests__/test_exercise_3_deliverables.py) |

Số liệu kiểm chứng (từ [`summary.json` Bài 3](../../../src/lab/lab_1/results/exercise_3_decomposition/summary.json)): STL raw $F_T=0.9962$, $F_S=0.9753$, phần dư 4/40 lag vượt `±0.1633` (`ACF(12)=-0.0592`); STL log $F_T=0.9961$, $F_S=0.9593$, phần dư 4/40 lag vượt; Classical multiplicative $F_T=0.9927$, $F_S=0.9337$, phần dư 15/40 lag vượt `±0.1706`, `ACF(12)=0.2939` ⟹ mùa vụ mang tính nhân, cần `log` + SARIMA cho dự báo.

### A.4 Bài 4 — Data Quality

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---:|---|---|---|
| 1 | Giả lập 12 điểm thiếu (8.33%), seed 42 | `[PASS]` | [`data_quality.py`](../../../src/lab/lab_1/src/data_quality.py), [`04_data_quality.ipynb`](../../../src/lab/lab_1/notebook/04_data_quality.ipynb) |
| 2 | So sánh Forward-fill & Interpolation | `[PASS]` | [`REPORT.md` Bài 4](../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md) — MAE/RMSE 19.50/27.32 vs 16.56/21.09 |
| 3 | Rolling statistics, 3 detector ngoại lệ, thử nghiệm `±5σ` | `[PASS]` | [`summary.json` Bài 4](../../../src/lab/lab_1/results/exercise_4_data_quality/summary.json), [`REPORT.md` Bài 4](../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md) |
| 4 | Header 7 trường & link `../../notebook/...` trong report sinh | `[PASS]` | [`04_data_quality.ipynb`](../../../src/lab/lab_1/notebook/04_data_quality.ipynb) ô sinh báo cáo |

### A.5 Bài 5 — Visualization

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---:|---|---|---|
| 1 | Line chart, rolling mean/std, seasonal plot, heatmap | `[PASS]` | [`05_time_series_data_visualization.ipynb`](../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb), [`visualization.py`](../../../src/lab/lab_1/src/visualization.py) |
| 2 | Kết luận 3 câu hỏi + 4 hình + CSV | `[PASS]` | [`REPORT.md` Bài 5](../../../src/lab/lab_1/results/exercise_5_visualization/REPORT.md), [`summary.json` Bài 5](../../../src/lab/lab_1/results/exercise_5_visualization/summary.json) |
| 3 | 18 hàm vẽ công khai + 1 hàm phụ (AST) | `[PASS]` | [`visualization.py`](../../../src/lab/lab_1/src/visualization.py), [`README.md`](../../../src/lab/lab_1/README.md) |
| 4 | Header 7 trường & link đúng cấp trong report sinh | `[PASS]` | [`05_time_series_data_visualization.ipynb`](../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb) ô sinh báo cáo |

### A.6 Bài 6 — Final Report

| # | Yêu cầu | Trạng thái | Bằng chứng |
|---:|---|---|---|
| 1 | Tổng hợp đủ §1–§7, có §7.1 & §7.2 | `[PASS]` | [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) |
| 2 | Header 7 trường; số liệu đúng artifact | `[PASS]` | [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD), [LAB1_DOC_FIX_LOG.md](LAB1_DOC_FIX_LOG.md) |
| 3 | Luồng Raw → Univariate → Cleaning → So sánh | `[PASS]` | [`LAB1-REPORT.MD`](../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD) §1–§6 |
| 4 | Toàn bộ 96 kiểm thử đạt | `[PASS]` | `pytest src/lab/lab_1 -q` |

<a id="sec-13"></a>

## 13. XÁC NHẬN & KÝ TÊN

- **Người lập báo cáo**: Agent hỗ trợ rà soát tài liệu Lab 1.
- **Thời điểm**: 2026-12-13T07:45:00+07:00.
- **Phạm vi xác nhận**: Đã kiểm chứng các phát hiện AUD-01 đến AUD-08 bằng đối chiếu artifact trên đĩa và lệnh `pytest src/lab/lab_1 -q` (96 passed). Các phát hiện P1–P4 trong `docs/plan/` nằm ngoài phạm vi báo cáo này được chuyển tiếp theo action plan P1.3/P2.1.
- **Quy tắc áp dụng**: [MD_CONVENTION.md](../../../.agents/rules/MD_CONVENTION.md), [CODEBASE_AUDIT_TEMPLATE.md](../../../.agents/templates/CODEBASE_AUDIT_TEMPLATE.md).
- **Signature**: `Documentation Audit Agent — Lab 1 — 2026-12-13 (+07:00)`.

[⬆ Quay lại đầu trang](#audit_report--báo-cáo-kiểm-định-kiến-trúc--số-liệu-lab-1-bài-tập-1-6)
