# LAB2-PLAN — KẾ HOẠCH THỰC HIỆN LAB 2 (TIME SERIES: KIỂM ĐỊNH ADF & MÔ HÌNH ARIMA/SARIMA)

- **Motivation/Background**: Lab 2 là bài thực hành "Kiểm định ADF & Chuẩn bị mô hình ARIMA/SARIMA" (đề `excercise_stats_models.pdf`). Plan này chốt phạm vi, hạ tầng dùng chung và các điểm còn mở trước khi chia việc.
- **Purpose**: Chuẩn hóa phạm vi, phân rã yêu cầu của đề thành các hạng mục có ID, cấu trúc triển khai và đầu ra kỳ vọng của Lab 2, làm đầu vào để chia task cho cả nhóm.
- **Overview Pipeline**: Đọc đề → tách thành Bài 1–5 (dataset 1) + bài nâng cao SARIMA (dataset 2) → bổ sung hạ tầng dùng chung và báo cáo tổng hợp theo quy tắc nhóm → liệt kê các điểm chưa chốt. Phần đặc tả chi tiết từng bước nằm ở plan detail (phụ trách: Hưng).
- **Detailed Plan**: §1 At a Glance & Tiến độ; §2 Tổng quan & Nguyên tắc chung; §3 Phân rã yêu cầu của đề và phân công; §4 Cấu trúc thư mục kỳ vọng; §5 Đầu ra cuối cùng; §6 Điểm chưa chốt và liên kết sang plan detail.
- **References**: [`LAB1-PLAN.MD`](../lab1/LAB1-PLAN.MD), [`.agents/rules/MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`.agents/rules/NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`.agents/rules/RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`.agents/rules/NOTEBOOK_HEADER_CONVENTION.md`](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [`.agents/templates/PROJECT_ROADMAP_TEMPLATE.md`](../../../../.agents/templates/PROJECT_ROADMAP_TEMPLATE.md), [`.agents/templates/PHASE_DOC_TEMPLATE.md`](../../../../.agents/templates/PHASE_DOC_TEMPLATE.md), [`.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`](../../../../.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md), [`src/lab/lab_2/README.md`](../../../../src/lab/lab_2/README.md).
- **Created**: 2026-12-24T11:57:03+07:00
- **Last Updated**: 2026-12-28T22:00:00+07:00

`[STATUS: ACTIVE]`

---

## 1. AT A GLANCE & TIẾN ĐỘ

**Progress: `7 / 8` hạng mục hoàn thành** — Đã hoàn thành hạ tầng (`LAB2-INF`), Bài 1–5 (`LAB2-EX1` đến `LAB2-EX5`) và bài nâng cao SARIMA (`LAB2-EX6`). Còn lại báo cáo tổng hợp (`LAB2-EX7`).

```text
█████████████░░   7/8 (87.5%)   █ = done, ░ = remaining
```

1. **LAB2-INF — Hạ tầng dùng chung** (cấu hình, tải dữ liệu, chỉ số đánh giá, vẽ/lưu kết quả) — `[X]` Đã hoàn thành ([`config.yaml`](../../../../src/lab/lab_2/config/config.yaml), [`src/`](../../../../src/lab/lab_2/src/README.md), [`artifact_io.py`](../../../../src/lab/lab_2/utils/artifact_io.py))
2. **LAB2-EX1 — Bài 1: Khám phá dữ liệu (EDA)** — `[X]` Đã hoàn thành ([`01_eda_dataset1.ipynb`](../../../../src/lab/lab_2/notebook/01_eda_dataset1.ipynb), [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_1_eda/REPORT.md))
3. **LAB2-EX2 — Bài 2: Kiểm định ADF trên chuỗi gốc** — `[X]` Đã hoàn thành ([`02_adf_original_series.ipynb`](../../../../src/lab/lab_2/notebook/02_adf_original_series.ipynb), [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_2_adf_original/REPORT.md))
4. **LAB2-EX3 — Bài 3: Sai phân & kiểm định lại** — `[X]` Đã hoàn thành ([`03_differencing_adf.ipynb`](../../../../src/lab/lab_2/notebook/03_differencing_adf.ipynb), [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_3_differencing/REPORT.md))
5. **LAB2-EX4 — Bài 4: Phân tích ACF & PACF, đề xuất (p, d, q)** — `[X]` Đã hoàn thành ([`04_acf_pacf_order.ipynb`](../../../../src/lab/lab_2/notebook/04_acf_pacf_order.ipynb), [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_4_acf_pacf/REPORT.md))
6. **LAB2-EX5 — Bài 5: Thiết lập ARIMA, dự đoán, đánh giá** — `[X]` Đã hoàn thành ([`05_arima_forecast_evaluation.ipynb`](../../../../src/lab/lab_2/notebook/05_arima_forecast_evaluation.ipynb), [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_5_arima/REPORT.md))
7. **LAB2-EX6 — Bài nâng cao: SARIMA trên dataset 2** — `[X]` Đã hoàn thành ([`06_sarima_advanced.ipynb`](../../../../src/lab/lab_2/notebook/06_sarima_advanced.ipynb), [`REPORT.md`](../../../../src/lab/lab_2/results/exercise_6_sarima_advanced/REPORT.md))
8. **LAB2-EX7 — Báo cáo tổng hợp Lab 2** — `[ ]`

> Status legend: `[X]` done · `[~]` in progress / needs refactor · `[ ]` not started · `[!]` blocked.

**Next:** Triển khai `LAB2-EX6` (SARIMA trên dataset 2 theo [`PHASE_02_SARIMA_ADVANCED.md`](../../plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md)) và tổng hợp `LAB2-EX7` ([`PHASE_03_FINAL_REPORT.md`](../../plan_detail/lab2/PHASE_03_FINAL_REPORT.md)).

---

## 2. TỔNG QUAN & NGUYÊN TẮC CHUNG

| Hạng mục | Quy ước (nguồn) |
|---|---|
| **Chủ đề** | Nhận diện chuỗi dừng/không dừng, kiểm định ADF, xác định `d`, kết hợp ADF với ACF/PACF, chuẩn bị dữ liệu cho ARIMA/SARIMA, đánh giá mô hình (6 mục tiêu trong đề). |
| **Dataset 1 (Bài 1–5)** | "Monthly Retail Sales" — tải theo link của đề: `https://raw.githubusercontent.com/selva86/datasets/master/a10.csv`. Dùng cho toàn bộ Bài 1–5. |
| **Dataset 2 (bài nâng cao)** | AirPassengers dùng lại từ Lab 1 (144 quan sát, 1949–1960, tháng, `s = 12`). |
| **Nguồn dữ liệu** | Dataset 1 lấy theo link của đề. Dataset 2 đọc trực tiếp bản gốc `src/lab/lab_1/data/raw/AirPassengers.csv` của Lab 1. |
| **Chia dữ liệu** | Bài 5 và Bài nâng cao: train 80% / test 20% (`split.test_ratio = 0.2`), giữ thứ tự thời gian, **không shuffle**. Với AirPassengers (144 tháng): train 115 tháng (1949-01 đến 1958-07), test 29 tháng (1958-08 đến 1960-12). |
| **Chỉ số đánh giá bắt buộc** | MAE, RMSE, MAPE (Bài 5). Bài nâng cao yêu cầu tối thiểu MAE, RMSE. |
| **Tham số gợi ý của đề (SARIMA)** | `s = 12`, `d = 1` (loại trend), `D = 1` (loại mùa vụ). |
| **Nguyên tắc trình bày** | Mỗi bài là một notebook mỏng gọi module trong `src/`; không viết script riêng cho từng bài; tham số đặt trong `config/config.yaml`, không hardcode. Sau khi xong các bài, tổng hợp thành báo cáo `.md`/HTML (quy tắc nhóm). |
| **Quy trình mỗi bài** | Plan before process → người phụ trách duyệt → code → test → `REPORT.md`. Plan phải map từng yêu cầu của plan detail sang bước, module, test và output (Rule 014 trong [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md)). Viết plan xong thì dừng chờ duyệt. |
| **Câu bắt buộc khi viết requirement/giao việc cho agent** | "Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh." |
| **Cách chia task** | **Mỗi người một bài** (6 bài của đề cho 6 người; chốt 2026-12-24); xem §3.1. |
| **Nhánh làm việc** | `lab2.v<index>`; ai push nhánh phải báo lên Zalo. |
| **Phân vai lập plan** | Plan overview: **Huy**. Plan detail: **Hưng**. |

---

## 3. PHÂN RÃ YÊU CẦU CỦA ĐỀ VÀ PHÂN CÔNG

Cột "Nhiệm vụ" lấy nguyên các mục của đề; cột "Câu hỏi phải trả lời" là các câu đề yêu cầu, sẽ được trả lời trong notebook và `REPORT.md` của từng bài, dựa trên số liệu thật.

| ID | Thành viên | Bài tập | Nhiệm vụ (theo đề) | Câu hỏi phải trả lời (theo đề) | Trạng thái | Deadline |
|---|---|---|---|---|---|---|
| `LAB2-INF` | `Chưa phân` | **Hạ tầng dùng chung** (bổ sung, không có trong đề) | Đọc cấu hình, tải dataset 1 theo link của đề, đọc dataset 2 từ Lab 1, tính MAE/RMSE/MAPE, vẽ và lưu kết quả; dùng chung cho EX1–EX6. | — | `[X]` ([`config.yaml`](../../../../src/lab/lab_2/config/config.yaml), [`src/`](../../../../src/lab/lab_2/src/README.md)) | `Chưa chốt` |
| `LAB2-EX1` | `Chưa phân` | **Bài 1: Khám phá dữ liệu (EDA)** (dataset 1) | Load dữ liệu; chuyển `date` thành index thời gian; vẽ đồ thị chuỗi thời gian. | Chuỗi có xu hướng không? Có dấu hiệu mùa vụ không? Chuỗi có khả năng dừng không? | `[X]` ([notebook](../../../../src/lab/lab_2/notebook/01_eda_dataset1.ipynb), [report](../../../../src/lab/lab_2/results/exercise_1_eda/REPORT.md)) | `Chưa chốt` |
| `LAB2-EX2` | `Chưa phân` | **Bài 2: Kiểm định ADF trên chuỗi gốc** | Chạy ADF trên chuỗi gốc; báo ADF statistic, p-value, kết luận dừng/không dừng. | H₀ của ADF là gì? p-value cho biết điều gì? Chuỗi có dừng không? | `[X]` ([notebook](../../../../src/lab/lab_2/notebook/02_adf_original_series.ipynb), [report](../../../../src/lab/lab_2/results/exercise_2_adf_original/REPORT.md)) | `Chưa chốt` |
| `LAB2-EX3` | `Chưa phân` | **Bài 3: Sai phân & kiểm định lại** | Sai phân bậc 1; vẽ lại chuỗi sau sai phân; ADF lần 2. | Sau sai phân chuỗi đã dừng chưa? Giá trị `d` trong ARIMA là bao nhiêu? | `[X]` ([notebook](../../../../src/lab/lab_2/notebook/03_differencing_adf.ipynb), [report](../../../../src/lab/lab_2/results/exercise_3_differencing/REPORT.md)) | `Chưa chốt` |
| `LAB2-EX4` | `Chưa phân` | **Bài 4: Phân tích ACF & PACF** | Vẽ ACF và PACF của chuỗi đã dừng; đề xuất `(p, d, q)`. | ACF cắt cụt ở lag nào? PACF cắt cụt ở lag nào? Gợi ý mô hình ARIMA(p,d,q)? | `[X]` ([notebook](../../../../src/lab/lab_2/notebook/04_acf_pacf_order.ipynb), [report](../../../../src/lab/lab_2/results/exercise_4_acf_pacf/REPORT.md)) | `Chưa chốt` |
| `LAB2-EX5` | `Chưa phân` | **Bài 5: ARIMA — dự đoán — đánh giá** | (1) Chia train 80%/test 20%, không shuffle. (2) Đề xuất 1–2 mô hình ARIMA từ ACF/PACF, fit trên train, ghi AIC và BIC. (3) Chẩn đoán phần dư: residuals theo thời gian, ACF của residuals, mean ≈ 0, tự tương quan. (4) Dự đoán trên test, vẽ Train/Test thực tế/Forecast. (5) Đánh giá bằng MAE, RMSE, MAPE. | 9 câu: vì sao không shuffle và test set dùng để làm gì; ý nghĩa `p, d, q`; mô hình có hội tụ không; residuals có phải white noise không; nếu còn tự tương quan thì điều chỉnh gì; dự đoán có bám xu hướng không; sai lệch lớn nhất ở đâu; chỉ số nào nhạy với outlier nhất; RMSE lớn hay nhỏ nói lên điều gì. | `[X]` ([notebook](../../../../src/lab/lab_2/notebook/05_arima_forecast_evaluation.ipynb), [report](../../../../src/lab/lab_2/results/exercise_5_arima/REPORT.md)) | `Chưa chốt` |
| `LAB2-EX6` | `Chưa phân` | **Bài nâng cao: SARIMA** (dataset 2) | (1) Vẽ chuỗi, nhận diện mùa vụ. (2) ADF chuỗi gốc. (3) Sai phân thường + mùa vụ. (4) ACF/PACF xác định `(p, q, P, Q)`. (5) Fit SARIMA. (6) Forecast và đánh giá MAE, RMSE. (7) So sánh với ARIMA. | Đề kỳ vọng ADF chuỗi gốc là không dừng; các câu hỏi khác của bài này do đề không nêu, sẽ chốt ở plan detail. | `[ ]` | `Chưa chốt` |
| `LAB2-EX7` | `Chưa phân` | **Báo cáo tổng hợp Lab 2** (theo quy tắc nhóm, không có trong đề) | Tổng hợp kết quả EX1–EX6 thành báo cáo `.md`/HTML. | Kết luận quy trình chọn `d`, `(p, q)`, `(P, Q)` và so sánh ARIMA với SARIMA. | `[ ]` | `Chưa chốt` |

> Cột **Thành viên** và **Deadline** bỏ trống có chủ đích: tin nhóm nói chia task sau khi có plan; deadline chưa được nêu. Điền sau khi cả nhóm thống nhất.

### 3.1 Phân công: mỗi người một bài

Mỗi người nhận một bài của đề và tự viết các hàm, test, notebook và `REPORT.md` của bài đó. Phần hạ tầng dùng chung và báo cáo tổng hợp (không có trong đề) được gắn vào hai bài nhẹ nhất.

| Bài | Người phụ trách | Hàm / file sở hữu trong `src/` | Việc đi kèm |
|---|---|---|---|
| `LAB2-EX1` (Bài 1: EDA) | `Chưa phân` | `config_loader`, `data_loader`, `metrics`, `artifact_io`; `visualization`: `plot_series`; `config/config.yaml` | `LAB2-INF` (hạ tầng dùng chung) |
| `LAB2-EX2` (Bài 2: ADF chuỗi gốc) | `Chưa phân` | `stationarity`: `run_adf` | `LAB2-EX7` (báo cáo tổng hợp) |
| `LAB2-EX3` (Bài 3: sai phân) | `Chưa phân` | `stationarity`: `difference_series`, `select_differencing_order` | — |
| `LAB2-EX4` (Bài 4: ACF/PACF) | `Chưa phân` | `diagnostics`: `acf_pacf_table`, `find_cutoff_lag`; `visualization`: `plot_acf_pacf` | — |
| `LAB2-EX5` (Bài 5: ARIMA) | `Chưa phân` | `arima_model`; `diagnostics`: `residual_diagnostics`; `visualization`: `plot_residual_diagnostics`, `plot_forecast` | — |
| `LAB2-EX6` (Bài nâng cao: SARIMA) | `Chưa phân` | `sarima_model` (gồm `compare_models`); `diagnostics`: `seasonal_lag_summary`; `visualization`: `plot_model_comparison` | — |

> Mỗi module là một package và mỗi người chỉ thêm hoặc sửa file con của mình, để tránh xung đột khi merge. Hợp đồng vào/ra của từng hàm nằm ở [`plan_detail/lab2/`](../../plan_detail/lab2/). Việc dùng lại hay viết riêng phần ACF/PACF của Lab 1 nằm ở điểm chưa chốt số 3 (§6.1).

---

## 4. CẤU TRÚC THƯ MỤC KỲ VỌNG

```text
src/lab/lab_2/
├── README.md
├── requirements.txt
├── config/
│   └── config.yaml                # URL dataset 1, đường dẫn dataset 2, test_ratio=0.2 (Bài 5), mốc test 1960 (SARIMA), alpha=0.05, s=12, d/D gợi ý, số lag ACF/PACF, seed
├── data/                          # gitignored trừ .gitkeep
│   ├── raw/                       # a10.csv (dataset 2 đọc từ data/raw/ của Lab 1)
│   └── processed/
├── notebook/                      # NN_<purpose>.ipynb, mỗi bài một notebook mỏng
│   ├── 01_eda_dataset1.ipynb
│   ├── 02_adf_original_series.ipynb
│   ├── 03_differencing_adf.ipynb
│   ├── 04_acf_pacf_order.ipynb
│   ├── 05_arima_forecast_evaluation.ipynb
│   └── 06_sarima_advanced.ipynb
├── src/                           # module dùng chung, không có script kiểu 1 bài 1 file
│   ├── config/                    # loader.py (gộp paths & loader) + __init__.py
│   ├── data/                      # acquisition + cleaning (đổi từ data_loader/)
│   ├── stationarity/  diagnostics/  metrics/
│   ├── models/                    # gộp arima_model + sarima_model + split
│   ├── visualization/  artifact_io/
│   └── __tests__/                 # unit test tập trung cho src/
├── results/
│   └── exercise_1_eda/ ... exercise_6_sarima_advanced/  exercise_7_final_report/
└── __tests__/                     # test deliverable tích hợp & code style
```

> Kế hoạch refactor cấu trúc mới nằm tại §4.1 bên dưới.

### 4.1 Kế hoạch refactor source code Lab 2

| Hạng mục | Trước refactor | Sau refactor | Ghi chú thực thi |
|---|---|---|---|
| **Config** | `config/config.yaml` + `src/config_loader/{paths,loader}.py` | `config/config.yaml` + `src/config/{loader,__init__}.py` | Giữ `config/` ở ngoài; gộp `paths.py` + `loader.py` vào `src/config/` |
| **Data** | `src/data_loader/{acquisition,cleaning}.py` | `src/data/{acquisition,cleaning}.py` | Đổi tên `data_loader/` → `data/` |
| **Artifact IO** | `utils/artifact_io.py` | `src/artifact_io/__init__.py` | Dời vào `src/`, xóa `utils/` ngoài `src/` |
| **Models** | `src/arima_model/*` + `src/sarima_model/*` | `src/models/{common,split,arima,sarima}.py` | Bỏ `split_by_date`; dùng chung validation/fit/forecast/compare |
| **Stationarity** | `src/stationarity/*` + `diagnostics/differencing_checks.py` | `src/stationarity/{adf,differencing,assessment}.py` | Chuyển `differencing_checks` về `stationarity/`, gộp với `assessment` |
| **Diagnostics** | `src/diagnostics/` (5 files) | `src/diagnostics/{autocorrelation,residuals}.py` | Gom ACF/PACF + seasonal lag thành `autocorrelation.py` |
| **Visualization** | `src/visualization/` (7 files) | `src/visualization/{theme,tables,eda_plots,model_plots}.py` | Lazy import `Styler` trong `style_table` để không đòi `jinja2` khi vẽ |
| **Results & Tests** | `__init__.py` & `__tests__/` rải rác trong `results/`, `config/`, `src/<pkg>/__tests__/` | `src/__tests__/` (unit) + `__tests__/` (deliverables & style) + `notebook/__tests__/` (smoke) | Xóa `__init__.py` & `__tests__/` thừa trong `results/` |

**Thứ tự thực thi:**
1. Tạo `src/config/` (gộp `paths.py` + `loader.py`, giữ `config/config.yaml` ở ngoài) và `src/artifact_io/`; xóa `src/config_loader/` và `utils/`.
2. Đổi `data_loader/` → `data/`; chuyển `differencing_checks` về `stationarity/`; gom `diagnostics/` thành `autocorrelation.py` + `residuals.py`.
3. Gộp `arima_model/` + `sarima_model/` → `models/` (bỏ `split_by_date`, trích `common.py`); gom `visualization/` + lazy import `Styler`.
4. Cập nhật `import` trong `notebook/01`–`06`, gom unit test về `src/__tests__/`, xóa file thừa trong `results/`, điền `src/README.md`.
5. Chạy `.venv/bin/python -m pytest src/lab/lab_2 -q`, smoke test 6 notebook, và cập nhật `CODE_BASE_AUDIT.md`.

Ràng buộc kế thừa từ Lab 1: notebook chỉ đọc cấu hình, `import` module, chạy pipeline, hiển thị bảng/biểu đồ, xuất artifact sang `results/` và viết nhận xét; mỗi bài 1–6 xuất biểu đồ `.png`, bảng `.csv`, `summary.json` và `REPORT.md`; code không comment và không docstring ([`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md)).

---

## 5. ĐẦU RA CUỐI CÙNG CỦA LAB 2

- 6 notebook thực thi từ đầu đến cuối không lỗi (Bài 1–5 và bài nâng cao), mỗi notebook trả lời đủ các câu hỏi của đề bằng số liệu thật.
- Mỗi bài có thư mục kết quả riêng với biểu đồ, bảng số liệu, `summary.json` và `REPORT.md`, theo [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md) (mỗi số đo kèm bối cảnh 5W1H).
- Module trong `src/` có test; kiểm thử cấu hình, module, notebook smoke và đầu ra tích hợp.
- Báo cáo tổng hợp Lab 2 (`.md`/HTML) cho `LAB2-EX7`.
- Các plan detail ở [`plan_detail/lab2/`](../../plan_detail/lab2/) do Hưng viết, mỗi plan before process ở `plan_before_process/lab2/` map đúng với plan detail.

---

## 6. ĐIỂM CHƯA CHỐT VÀ LIÊN KẾT SANG PLAN DETAIL

### 6.1 Điểm chưa chốt (cần cả nhóm quyết)

1. **Thành viên và deadline** cho từng hạng mục (§3). Chưa có thông tin.
2. **"So sánh với ARIMA" ở bài nâng cao**: so với ARIMA fit trên dataset 2 (cùng dữ liệu, so sánh trực tiếp) hay với ARIMA của Bài 5 trên dataset 1 (khác dữ liệu, không so được số đo)? Đề không nói rõ; đề xuất cách thứ nhất, cần xác nhận.
3. **Dùng lại module của Lab 1** (`autocorrelation`, `artifact_io`, `config_loader`) hay viết riêng trong `src/lab/lab_2/src/`? Ảnh hưởng đến nguy cơ trùng code và xung đột khi merge.
4. **Thư viện** dùng cho ADF/ARIMA/SARIMA: đề không chỉ định; plan detail đề xuất `statsmodels` (`adfuller`, `ARIMA`, `SARIMAX`), cần xác nhận.
5. **Bài 4–5 chọn mô hình**: đề cho ví dụ `ARIMA(1,1,1)` và `ARIMA(2,1,1)`; plan detail đặt hai mô hình này làm ứng viên mặc định, thay nếu ACF/PACF thực tế gợi ý khác. Cần xác nhận.
6. **Báo cáo tổng hợp (`LAB2-EX7`)**: plan detail đề xuất `.md` bắt buộc, HTML là phần thêm; người phụ trách đề xuất là người nhận `LAB2-EX2` (§3.1). Cần xác nhận.

### 6.2 Liên kết sang plan detail

| Hạng mục overview | File plan detail (`plan_detail/lab2/`) | Trạng thái |
|---|---|---|
| `LAB2-INF` | [`PHASE_00_INFRASTRUCTURE.md`](../../plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md) | `[X]` Hoàn thành |
| `LAB2-EX1` – `LAB2-EX5` | [`PHASE_01_ARIMA_DATASET1.md`](../../plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md) | `[X]` Hoàn thành |
| `LAB2-EX6` | [`PHASE_02_SARIMA_ADVANCED.md`](../../plan_detail/lab2/PHASE_02_SARIMA_ADVANCED.md) | `[~]` Bản nháp |
| `LAB2-EX7` | [`PHASE_03_FINAL_REPORT.md`](../../plan_detail/lab2/PHASE_03_FINAL_REPORT.md) | `[~]` Bản nháp |
