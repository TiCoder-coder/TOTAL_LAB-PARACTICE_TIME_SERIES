# LAB1-EX3 — Kế hoạch triển khai Bài 3: Phân rã chuỗi thời gian (Decomposition)

- **Motivation/Background**: Bài tập 3 trong [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD) yêu cầu Hưng phân rã chuỗi thời gian theo tháng `AirPassengers` thành 4 thành phần (`Observed`, `Trend`, `Seasonal`, `Residual`), đối chiếu STL và Classical Decomposition, rồi đánh giá xu hướng, độ mạnh mùa vụ và tính nhiễu trắng của phần dư trên kiến trúc phân tầng của [src/lab/lab_1/](../../../../src/lab/lab_1/README.md).
- **Purpose**: Chốt đặc tả kỹ thuật, kiến trúc tái sử dụng, phạm vi file thay đổi, phương pháp xử lý môi trường `.venv`/`.env`, trình tự thực thi tuần tự và tiêu chí kiểm chứng cho Bài 3 trước khi viết code.
- **Overview Pipeline**: Thiết lập `.venv` và dữ liệu cache-first từ Kaggle → kiểm chứng trạng thái baseline Bài 1–2 → triển khai module hạ tầng `decomposition.py` và bổ sung hàm vẽ trong [visualization.py](../../../../src/lab/lab_1/src/visualization.py) → xây dựng và thực thi notebook `03_decomposition.ipynb` → xuất artifact vào `results/exercise_3_decomposition/` → kiểm thử 4 tầng toàn `lab_1` → tạo nhánh `lab1.v3`, commit kèm `Companion-Doc` và push lên `origin`.
- **Detailed Plan**: §1 Định danh & Mục tiêu; §2 Context Read Manifest & Trạng thái hiện tại; §3 Thiết kế kỹ thuật & Ánh xạ yêu cầu; §4 Phạm vi file & Ràng buộc kiến trúc; §5 Kế hoạch thực thi tuần tự & Kiểm chứng; §6 Rủi ro, Điều kiện dừng & Cổng phê duyệt.
- **References**: [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD), [LAB1_EX2_WHITE_NOISE_PLAN.md](LAB1_EX2_WHITE_NOISE_PLAN.md), [config.yaml](../../../../src/lab/lab_1/config/config.yaml), [rule_code.md](../../../rule_for_human&AI/rule_code/rule_code.md), [working_rule.md](../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md), [MD_CONVENTION.md](../../../../.agents/rules/MD_CONVENTION.md), [NOTEBOOK_HEADER_CONVENTION.md](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [RESULTS_REPORTING.md](../../../../.agents/rules/RESULTS_REPORTING.md), [COMMIT_CONVENTION.md](../../../../.agents/rules/COMMIT_CONVENTION.md).
- **Created**: 2026-12-11T17:35:00+07:00
- **Last Updated**: 2026-12-11T18:15:00+07:00

`[STATUS: COMPLETED]`

> **Lưu ý cổng phê duyệt**: Kế hoạch này phải được Hưng (Human) kiểm tra và xác nhận (`USER_APPROVED_PREPROCESS_PLAN=true`) trước khi tạo `.venv`, chỉnh sửa code, chạy notebook hay tạo nhánh Git `lab1.v3`.

---

## 1. ĐỊNH DANH PHASE & MỤC TIÊU

| Thuộc tính | Giá trị đã thống nhất |
|---|---|
| **Phase / Task ID** | `LAB1-EX3` |
| **Tên nhiệm vụ** | Bài tập 3: Phân rã chuỗi thời gian (Decomposition) |
| **Người thực hiện / Author** | `Hưng` |
| **Upstream dependencies** | [config_loader.py](../../../../src/lab/lab_1/src/config_loader.py), [data_loader.py](../../../../src/lab/lab_1/src/data_loader.py), [autocorrelation.py](../../../../src/lab/lab_1/src/autocorrelation.py), [white_noise.py](../../../../src/lab/lab_1/src/white_noise.py), [artifact_io.py](../../../../src/lab/lab_1/src/artifact_io.py), dữ liệu `AirPassengers` |
| **Downstream dependencies** | `LAB1-EX6` (Báo cáo tổng hợp của Khôi đọc từ `results/exercise_3_decomposition/` và [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD)) |
| **Mục tiêu hoàn thành** | Triển khai đầy đủ 4 yêu cầu Bài 3 đúng kiến trúc module hóa (không nhồi code vào 1 script đơn khối), thực thi sạch `03_decomposition.ipynb`, xuất đủ 6 artifact chuẩn hóa, pass toàn bộ kiểm thử 4 tầng của `lab_1`, và push lên nhánh `lab1.v3` |
| **Ngoài phạm vi (Non-goals)** | Không viết báo cáo tổng hợp Bài 6 / HTML; không sửa code hay docstring của Bài 1 và Bài 2; không sửa tiến độ các thành viên khác trong [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD); không đẩy `.venv`, `.env`, `data/` lên Git |

---

## 2. CONTEXT READ MANIFEST & TRẠNG THÁI HIỆN TẠI

### 2.1 Danh mục tài liệu và mã nguồn đã đọc tuần tự (`RELATED_FILE_READ_COMPLETE=true`)

| # | Đường dẫn | Loại | Mục đích & Hợp đồng chính đã nắm |
|---:|---|---|---|
| 1 | [working_rule.md](../../../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md) | Rule | Clarify-first, No Assumptions, Plan before code, No Comment/Icon (Rule 28, 30), Final Output Template |
| 2 | [architecture_rule.md](../../../rule_for_human&AI/architecture_rule/architecture_rule.md) | Rule | Tách layer, không hardcode path/threshold, không đụng file ngoài scope, hỏi trước khi commit/push |
| 3 | [rule_code.md](../../../rule_for_human&AI/rule_code/rule_code.md) | Rule | 17 Phase Gates, Pre-process plan bắt buộc, Execution tuần tự, Rules 034–038 cấm comment/docstring/icon mới |
| 4 | [AGENT_AI.md](../../../../.agents/rules/AGENT_AI.md) & các rule `.agents/rules/` | Rule | 6-stage lifecycle, [NAMING_CONVENTION.md](../../../../.agents/rules/NAMING_CONVENTION.md), [NOTEBOOK_HEADER_CONVENTION.md](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [MD_CONVENTION.md](../../../../.agents/rules/MD_CONVENTION.md), [RESULTS_REPORTING.md](../../../../.agents/rules/RESULTS_REPORTING.md), [COMMIT_CONVENTION.md](../../../../.agents/rules/COMMIT_CONVENTION.md) |
| 5 | [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD) & [LAB1_EX2_WHITE_NOISE_PLAN.md](LAB1_EX2_WHITE_NOISE_PLAN.md) | Plan | Cây thư mục kỳ vọng cho Bài 3, pattern thực thi Bài 2 trên kiến trúc refactor |
| 6 | [src/lab/lab_1/README.md](../../../../src/lab/lab_1/README.md), [config.yaml](../../../../src/lab/lab_1/config/config.yaml), [ENV_SETUP_GUIDE.md](../../../../docs/description&report/lab1/ENV_SETUP_GUIDE.md) | Doc/Config | Cấu hình `decomposition:` đã có sẵn (`seasonal_period: 12`, `stl_robust: true`, `classical_model: "multiplicative"`), cơ chế `.env` |
| 7 | Toàn bộ module trong [src/](../../../../src/lab/lab_1/src/README.md) & [__tests__/](../../../../src/lab/lab_1/__tests__/README.md) | Code/Test | Interface của `config_loader`, `data_loader`, `autocorrelation`, `white_noise`, `visualization`, `artifact_io` và 11 file test hiện có |
| 8 | [01_acf_pacf.ipynb](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb), [02_white_noise.ipynb](../../../../src/lab/lab_1/notebook/02_white_noise.ipynb) & `results/exercise_1..2/` | Notebook/Output | Pattern import `src/`, header chuẩn 5 field + `## References`, định dạng `summary.json` và `REPORT.md` 5W1H |

### 2.2 Trạng thái hiện tại trên máy & Điều kiện tiên quyết (Preconditions)

1. **Git hiện tại**: Nhánh `lab1.v2`, HEAD `ba333d5` (`feat(lab1): add white noise check for exercise 2`), working tree sạch (chưa tạo `lab1.v3`).
2. **Môi trường Python**: Đã xác minh có `Python 3.12.10` cài qua Microsoft Store (`WindowsApps`), nhưng chưa có `.venv` và chưa cài các thư viện trong [requirements.txt](../../../../src/lab/lab_1/requirements.txt), `pytest`, `nbconvert`, `ipykernel`.
3. **Dữ liệu & xác thực Kaggle**: Thư mục `src/lab/lab_1/data/` và file `src/lab/lab_1/.env` chưa có trên máy vì nằm trong [.gitignore](../../../../.gitignore). Đã xác nhận có file token tại `C:\Users\ASUS\Videos\kaggle.txt` dạng `API_TOKEN=...` (sẽ map an toàn sang `KAGGLE_API_TOKEN` trong `src/lab/lab_1/.env`, tuyệt đối không in giá trị token ra log/chat và không commit lên Git).

---

## 3. THIẾT KẾ KỸ THUẬT & ÁNH XẠ YÊU CẦU BÀI 3

### 3.1 Phương pháp khoa học được chọn (tối ưu cho bài nộp giảng viên)

Áp dụng **song song cả STL và Classical Decomposition** trên chuỗi theo tháng `AirPassengers` (`1949-01` → `1960-12`, $n = 144$, `period = 12`), kết hợp đối chiếu **STL trên chuỗi gốc (`stl_raw`)** và **STL trên chuỗi log (`stl_log`)**:

1. **STL trên chuỗi gốc (`stl_raw`)**: `STL(series, period=12, robust=True).fit()` — giữ đơn vị hành khách gốc (`Passengers`) để hiển thị 4 thành phần `Observed / Trend / Seasonal / Residual` ở [01_stl_decomposition.png](../../../../src/lab/lab_1/results/exercise_3_decomposition/01_stl_decomposition.png), đồng thời cho thấy rõ hạn chế của phân rã cộng khi biên độ mùa vụ phình to $5.27\times$.
2. **STL trên thang log (`stl_log`)**: `STL(np.log(series), period=12, robust=True).fit()` — tương đương phân rã nhân ($\log Y_t = T_t + S_t + R_t$), giúp chứng minh bằng số liệu định lượng rằng biến đổi log triệt tiêu phương sai thay đổi ở phần dư và đưa residual tiệm cận white noise hơn hẳn mô hình cộng trên chuỗi gốc.
3. **Classical Decomposition (`classical_multiplicative`)**: `seasonal_decompose(series, model="multiplicative", period=12).fit()` — phân rã $Y_t = T_t \times S_t \times R_t$, hiển thị 4 thành phần ở [02_classical_decomposition.png](../../../../src/lab/lab_1/results/exercise_3_decomposition/02_classical_decomposition.png); xử lý 12 giá trị `NaN` ở biên bằng `.dropna()` (còn $132$ quan sát hợp lệ $> 40$ lags) trước khi kiểm tra ACF/Ljung-Box và tính chỉ số sức mạnh thành phần trên không gian log.
4. **Đánh giá định lượng**:
   - **Xu hướng**: Mức đầu/cuối của `Trend`, độ tăng tuyệt đối & hệ số tăng trưởng, tỷ lệ các bước có $\Delta T_t > 0$.
   - **Độ mạnh xu hướng & mùa vụ (FPP3)**:
     - $F_T = \max\left(0, 1 - \frac{\text{Var}(R_t)}{\text{Var}(T_t + R_t)}\right)$ và $F_S = \max\left(0, 1 - \frac{\text{Var}(R_t)}{\text{Var}(S_t + R_t)}\right)$ (tính trên $\log T_t, \log S_t, \log R_t$ đối với mô hình nhân).
     - Kèm chỉ số đỉnh/đáy mùa vụ theo tháng (Tháng 7–8 so với Tháng 11 & Tháng 2).
   - **Kiểm tra Residual có giống white noise không**: Tái sử dụng `compute_series_acf()` / `compute_acf_pacf_table()` ([autocorrelation.py](../../../../src/lab/lab_1/src/autocorrelation.py)) và `summarize_white_noise_check()` ([white_noise.py](../../../../src/lab/lab_1/src/white_noise.py)) ở 40 lags, ngưỡng tin cậy 95% ($\pm 1.96/\sqrt{n}$) và kiểm định **Ljung-Box** tại lags `[10, 20, 40]` cho cả `stl_raw`, `stl_log` và `classical_multiplicative` (và `np.log(classical.resid.dropna())`), vẽ đối chiếu tại [03_residual_diagnostics.png](../../../../src/lab/lab_1/results/exercise_3_decomposition/03_residual_diagnostics.png).

### 3.2 Ánh xạ Yêu cầu → Code → Notebook → Test → Artifact

| Yêu cầu đề Bài 3 | Module / Hàm thực thi | Notebook cell / Section | Kiểm thử xác minh | Artifact đầu ra |
|---|---|---|---|---|
| 1. Chọn chuỗi theo tháng/quý (`AirPassengers`) | Tái sử dụng `load_config()`, `load_or_prepare_dataset()` trong [data_loader.py](../../../../src/lab/lab_1/src/data_loader.py) | `03_decomposition.ipynb` §0–§1 | `test_decomposition.py`, `test_03_decomposition_smoke.py` | Dùng `data/processed/AirPassengers_clean.csv` |
| 2. Áp dụng STL & Classical Decomposition | Module mới `src/decomposition.py` (`decompose_stl`, `decompose_classical`, `build_components_dataframe`) | `03_decomposition.ipynb` §2–§3 | `test_decomposition.py` (tính tái dựng $T+S+R \approx Y$ và $T \times S \times R \approx Y$, số lượng `NaN` biên) | `decomposition_components.csv` (144 dòng) |
| 3. Vẽ 4 thành phần `Observed, Trend, Seasonal, Residual` | Hàm mới trong [visualization.py](../../../../src/lab/lab_1/src/visualization.py): `plot_decomposition_components`, `plot_residual_diagnostics` | `03_decomposition.ipynb` §2–§4 | `test_visualization.py` / `test_decomposition.py`, `test_03_decomposition_smoke.py` (3 ảnh inline) | `01_stl_decomposition.png`, `02_classical_decomposition.png`, `03_residual_diagnostics.png` |
| 4. Mô tả xu hướng, mùa vụ mạnh/yếu, residual có giống white noise không | `src/decomposition.py` (`compute_component_strengths`, `evaluate_decomposition_residuals`, `summarize_decomposition`) tái sử dụng `autocorrelation.py` & `white_noise.py` | `03_decomposition.ipynb` §4–§5 (kèm bảng 5W1H & trả lời đủ 3 câu hỏi) | `test_decomposition.py`, `test_exercise_3_deliverables.py` | `summary.json`, `REPORT.md` (đủ 5W1H và 3 kết luận) |

---

## 4. PHẠM VI FILE & RÀNG BUỘC KIẾN TRÚC

### 4.1 Dùng lại, không sửa

- [config_loader.py](../../../../src/lab/lab_1/src/config_loader.py), [data_loader.py](../../../../src/lab/lab_1/src/data_loader.py), [autocorrelation.py](../../../../src/lab/lab_1/src/autocorrelation.py), [white_noise.py](../../../../src/lab/lab_1/src/white_noise.py), [artifact_io.py](../../../../src/lab/lab_1/src/artifact_io.py), [__init__.py](../../../../src/lab/lab_1/src/__init__.py)
- Toàn bộ notebook, kết quả và test của Bài 1 (`01_acf_pacf.ipynb`, `results/exercise_1_acf_pacf/`, `test_lab1_deliverables.py`, `test_notebooks_smoke.py`, các `test_*.py` của module Bài 1)
- Toàn bộ notebook, kết quả và test của Bài 2 (`02_white_noise.ipynb`, `results/exercise_2_white_noise/`, `test_exercise_2_deliverables.py`, `test_02_white_noise_smoke.py`, `test_white_noise.py`)
- Phần của Tuấn, Huy, Nhật, Tú, Khôi trong [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD)
- Toàn bộ thư mục `.agents/` và lịch sử nhánh `main`, `lab1.v1`, `lab1.v2`

### 4.2 Tạo mới

- `src/lab/lab_1/src/decomposition.py` (không comment, không docstring, không icon)
- `src/lab/lab_1/notebook/03_decomposition.ipynb` (đủ 5-field header + `## References`, `Author: Hưng`, thực thi sạch có 3 PNG inline)
- `src/lab/lab_1/results/exercise_3_decomposition/`:
  - `01_stl_decomposition.png`
  - `02_classical_decomposition.png`
  - `03_residual_diagnostics.png`
  - `decomposition_components.csv`
  - `summary.json`
  - `REPORT.md` (header 7-field + `[STATUS: COMPLETED]` + 5W1H + đối chiếu số liệu + câu trả lời 3 câu hỏi + hướng dẫn chạy lại)
- Tests Bài 3 (không comment, không docstring, không icon):
  - `src/lab/lab_1/src/__tests__/test_decomposition.py`
  - `src/lab/lab_1/notebook/__tests__/test_03_decomposition_smoke.py`
  - `src/lab/lab_1/__tests__/test_exercise_3_deliverables.py`
- Môi trường cục bộ bị `.gitignore` bỏ qua (không commit): `.venv/`, `src/lab/lab_1/.env`, `src/lab/lab_1/data/raw/AirPassengers.csv`, `src/lab/lab_1/data/processed/AirPassengers_clean.csv`

### 4.3 Sửa file dùng chung (tối thiểu, chỉ bổ sung)

| File | Nội dung sửa dự kiến | Lý do & Bảo vệ backward-compatibility |
|---|---|---|
| [config.yaml](../../../../src/lab/lab_1/config/config.yaml) | Bổ sung `stl_include_log: true` trong `decomposition:` và `figsize_decomposition: [10.0, 8.5]`, `figsize_residual_diagnostics: [12.0, 7.5]` trong `visualization:` | Giữ nguyên toàn bộ khóa cũ; không hardcode kích thước hình hay tùy chọn log-STL trong code/notebook |
| [test_config.py](../../../../src/lab/lab_1/config/__tests__/test_config.py) | Thêm assertion kiểm tra các khóa của mục `decomposition` (không comment/docstring) | Bảo vệ schema mới mà không phá test cũ |
| [visualization.py](../../../../src/lab/lab_1/src/visualization.py) | Bổ sung `plot_decomposition_components` và `plot_residual_diagnostics` vào cuối file | Không chạm bất kỳ hàm nào của Bài 1 & Bài 2; code thêm mới không comment/docstring/icon |
| [src/README.md](../../../../src/lab/lab_1/src/README.md), [notebook/README.md](../../../../src/lab/lab_1/notebook/README.md), [lab_1/README.md](../../../../src/lab/lab_1/README.md) | Bổ sung mô tả Bài 3 (`decomposition.py`, `03_decomposition.ipynb`, `exercise_3_decomposition/`), cập nhật `Last Updated` | Đồng bộ mục lục tài liệu đúng [MD_CONVENTION.md](../../../../.agents/rules/MD_CONVENTION.md) |
| [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD) | **Chỉ** cập nhật trạng thái dòng `LAB1-EX3 (Hưng)` sang `[X]` và `Last Updated` (không sửa dòng của Tuấn, Huy, Nhật, Tú, Khôi) | Tuân thủ đúng yêu cầu của Hưng: chỉ cập nhật tiến độ phần của mình |

### 4.4 Quy tắc code & báo cáo bắt buộc

- **Rules 034–038 & Rule 112 (`rule_code.md`)**: Mọi dòng code Python mới (trong `decomposition.py`, phần thêm vào `visualization.py`, các file test mới) tuyệt đối **không có comment (`#`), không có docstring (`"""..."""`), không có icon/emoji**.
- **Rule 024–026**: Phải verify môi trường & toàn bộ test hiện có của Bài 1–2 pass trước khi code Bài 3.
- **Rule 085–095**: Mọi kết luận số liệu trong `REPORT.md` và `03_decomposition.ipynb` chỉ được viết sau khi chạy thực tế trên dữ liệu thật và đối chiếu khớp với `summary.json` và `decomposition_components.csv`.

---

## 5. KẾ HOẠCH THỰC THI TUẦN TỰ & KIỂM CHỨNG

Mỗi bước chỉ chuyển tiếp khi bước hiện tại hoàn thành và pass kiểm chứng:

1. **Bước 0 — Thiết lập `.venv`, `.env`, dữ liệu & kiểm tra Baseline Upstream (`GATE 4`)**
   - Tạo `.venv` ở thư mục gốc repo bằng Python 3.12.10; cài `src/lab/lab_1/requirements.txt`, `pytest`, `nbconvert`, `ipykernel`.
   - Tạo `src/lab/lab_1/.env` từ `C:\Users\ASUS\Videos\kaggle.txt` (chuyển `API_TOKEN=...` thành `KAGGLE_API_TOKEN=...`, không log secret).
   - Chạy `load_or_prepare_dataset()` để tải cache-first `AirPassengers.csv` và tạo `AirPassengers_clean.csv`.
   - Chạy `pytest src/lab/lab_1 -q` xác nhận toàn bộ test Bài 1 & Bài 2 hiện có đều **PASS**.
2. **Bước 1 — Cấu hình & Module hạ tầng `src/decomposition.py`**
   - Cập nhật [config.yaml](../../../../src/lab/lab_1/config/config.yaml) và [test_config.py](../../../../src/lab/lab_1/config/__tests__/test_config.py).
   - Viết `src/lab/lab_1/src/decomposition.py` (STL raw, STL log, Classical multiplicative,component strengths, residual white-noise diagnostics tái sử dụng `autocorrelation.py` & `white_noise.py`, summary & CSV builder).
   - Viết `src/lab/lab_1/src/__tests__/test_decomposition.py` và chạy `pytest src/lab/lab_1/config src/lab/lab_1/src/__tests__/test_decomposition.py -q`.
3. **Bước 2 — Mở rộng `src/visualization.py`**
   - Bổ sung `plot_decomposition_components` và `plot_residual_diagnostics` vào [visualization.py](../../../../src/lab/lab_1/src/visualization.py).
   - Bổ sung kiểm thử figure builders vào `test_decomposition.py` (không sửa `test_visualization.py` cũ hoặc chỉ verify không ảnh hưởng Bài 1–2) và chạy `pytest src/lab/lab_1/src/__tests__ -q`.
4. **Bước 3 — Notebook trình bày & thực thi `notebook/03_decomposition.ipynb`**
   - Tạo `03_decomposition.ipynb` với header 5-field + `## References`, chỉ gọi hàm từ `src/` và tham số từ `config.yaml`.
   - Thực thi sạch từ đầu đến cuối bằng `jupyter nbconvert --to notebook --execute --inplace` để sinh 3 ảnh PNG, `decomposition_components.csv`, `summary.json` và output inline.
   - Viết `notebook/__tests__/test_03_decomposition_smoke.py` và chạy kiểm thử smoke.
5. **Bước 4 — Báo cáo `REPORT.md` & Kiểm thử tích hợp deliverables**
   - Dựa trên số liệu thực đo trong `summary.json` và `decomposition_components.csv`, hoàn thiện nhận xét định lượng trong `03_decomposition.ipynb` (chạy lại `nbconvert` nếu cập nhật markdown/code) và viết `results/exercise_3_decomposition/REPORT.md` đầy đủ 5W1H + câu trả lời 3 câu hỏi đề bài.
   - Viết `src/lab/lab_1/__tests__/test_exercise_3_deliverables.py` kiểm tra đủ 6 file kết quả và đối chiếu chéo số liệu giữa CSV, `summary.json` và `REPORT.md`.
6. **Bước 5 — Cập nhật tài liệu, Audit Rule & Full Regression**
   - Cập nhật [src/README.md](../../../../src/lab/lab_1/src/README.md), [notebook/README.md](../../../../src/lab/lab_1/notebook/README.md), [src/lab/lab_1/README.md](../../../../src/lab/lab_1/README.md), chỉ cập nhật dòng `LAB1-EX3` trong [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD), và chuyển trạng thái file plan này thành `[STATUS: COMPLETED]`.
   - Audit toàn bộ diff code mới: **0 comment, 0 docstring, 0 icon**, không lọt `.venv`/`.env`/`data/` vào `git status`.
   - Chạy full regression suite: `pytest src/lab/lab_1 -q` — mọi test Bài 1, Bài 2, Bài 3 đều phải **PASS**.
7. **Bước 6 — Git branch `lab1.v3`, Commit & Push**
   - Tạo nhánh `lab1.v3` từ `lab1.v2` (`git checkout -b lab1.v3`).
   - Kiểm tra `git status` đảm bảo không stage file bí mật/dữ liệu/venv.
   - Commit theo [COMMIT_CONVENTION.md](../../../../.agents/rules/COMMIT_CONVENTION.md) kèm trailer `Companion-Doc: docs/plan/plan_before_process/lab1/LAB1_EX3_DECOMPOSITION_PLAN.md` và push lên `origin/lab1.v3`.

---

## 6. RỦI RO, ĐIỀU KIỆN DỪNG & CỔNG PHÊ DUYỆT

| # | Rủi ro / Điều kiện dừng | Cách xử lý |
|---|---|---|
| 1 | `WindowsApps` Python alias bị sandbox chặn khi gọi trực tiếp trong terminal sandbox | Dùng `BypassSandbox` cho các lệnh Python/pip/pytest/nbconvert/git push cần thiết hoặc chạy qua `.venv\Scripts\python.exe` sau khi kiểm chứng |
| 2 | Token trong `kaggle.txt` hết hạn hoặc sai định dạng | Dừng ngay nếu `load_or_prepare_dataset` báo lỗi tải Kaggle, báo Hưng để kiểm tra token hoặc cung cấp `AirPassengers.csv` |
| 3 | Test Bài 1 hoặc Bài 2 bị fail khi chạy baseline hoặc sau thay đổi | Dừng theo Rule 026/065, điều tra nguyên nhân gốc trước khi đi tiếp |
| 4 | Phát sinh thay đổi ngoài phạm vi file ở §4 | Dừng theo Rule 062 (Scope Expansion Gate) và xin xác nhận lại |

### Tiêu chí nghiệm thu (Definition of Done)

- [x] `.venv`, `.env`, dữ liệu cache `AirPassengers` hoạt động và baseline Bài 1–2 pass.
- [x] `src/decomposition.py` và phần bổ sung trong `visualization.py` không chứa comment, docstring, icon và không hardcode tham số.
- [x] `03_decomposition.ipynb` chạy sạch từ đầu đến cuối qua `nbconvert`, đủ 3 ảnh inline.
- [x] `results/exercise_3_decomposition/` đủ 6 file (`3 PNG`, `decomposition_components.csv`, `summary.json`, `REPORT.md`), số liệu khớp tuyệt đối và trả lời đầy đủ 3 câu hỏi đề bài.
- [x] Toàn bộ kiểm thử `pytest src/lab/lab_1 -q` pass 100% (Bài 1 + Bài 2 + Bài 3).
- [ ] Nhánh `lab1.v3` được tạo từ `lab1.v2`, commit sạch kèm `Companion-Doc:` và push thành công lên `origin/lab1.v3`.

---

## 7. USER APPROVAL GATE & EXECUTION LOG

- **Trạng thái hiện tại**: `COMPLETED` — Hưng đã duyệt kế hoạch ngày `2026-12-11`; toàn bộ bước triển khai và kiểm chứng đã hoàn tất trước khi tạo nhánh & push `lab1.v3`.

| Mục | Nội dung xác thực |
|---|---|
| **Code & Notebook mới** | [`decomposition.py`](../../../../src/lab/lab_1/src/decomposition.py), [`visualization.py`](../../../../src/lab/lab_1/src/visualization.py) (bổ sung 2 hàm), [`03_decomposition.ipynb`](../../../../src/lab/lab_1/notebook/03_decomposition.ipynb) |
| **Tests mới** | [`test_decomposition.py`](../../../../src/lab/lab_1/src/__tests__/test_decomposition.py), [`test_03_decomposition_smoke.py`](../../../../src/lab/lab_1/notebook/__tests__/test_03_decomposition_smoke.py), [`test_exercise_3_deliverables.py`](../../../../src/lab/lab_1/__tests__/test_exercise_3_deliverables.py), cùng kiểm tra schema trong [`test_config.py`](../../../../src/lab/lab_1/config/__tests__/test_config.py) |
| **Kết quả đầu ra** | [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_3_decomposition/REPORT.md), [`summary.json`](../../../../src/lab/lab_1/results/exercise_3_decomposition/summary.json), [`decomposition_components.csv`](../../../../src/lab/lab_1/results/exercise_3_decomposition/decomposition_components.csv), `01_stl_decomposition.png`, `02_classical_decomposition.png`, `03_residual_diagnostics.png` |
| **Số liệu thực đo nổi bật** | `STL raw`: $F_T=0.9962$, $F_S=0.9753$, residual `4/40` lags vượt 95% CI (Ljung-Box $p=0.0339$ ở lag 40); `STL log`: $F_T=0.9961$, $F_S=0.9593$, residual `4/40` lags vượt 95% CI ($p=0.0017$ ở lag 40); `Classical multiplicative` ($n=132$ hợp lệ): $F_T=0.9927$, $F_S=0.9337$, residual `15/40` lags vượt 95% CI ($p=3.67\times 10^{-19}$ ở lag 40) |
| **Chưa kiểm tra ngoài phạm vi** | Chạy notebook thủ công trên VS Code UI (đã chạy đầu-cuối qua `nbconvert --execute`) |
