# LAB1-PLAN — KẾ HOẠCH THỰC HIỆN LAB 1 (TIME SERIES)

- **Motivation/Background**: Phân công rõ ràng 6 bài tập thực hành Lab 1 trên cùng một tập dữ liệu `AirPassengers` để các thành viên thực hiện song song, độc lập và tích hợp nhất quán vào báo cáo tổng hợp cuối cùng.
- **Purpose**: Chuẩn hóa kế hoạch phân công, yêu cầu kỹ thuật, phụ thuộc giữa các bài tập, deadline và đầu ra kỳ vọng của Lab 1.
- **Overview Pipeline**: Chuyển đổi bản phân công raw thành roadmap chuẩn Markdown với 7-field header, trạng thái thực tế của [`src/lab/lab_1/`](../../../../src/lab/lab_1/README.md) và các lựa chọn kỹ thuật đã xác nhận.
- **Detailed Plan**: §1 At a Glance & Tiến độ; §2 Tổng quan & Nguyên tắc chung; §3 Phân công chi tiết (Bài 1–6); §4 Phụ thuộc & Luồng thực hiện; §5 Cấu trúc thư mục kỳ vọng & Kiến trúc triển khai; §6 Đầu ra cuối cùng của Lab 1.
- **References**: [`.agents/rules/MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`.agents/rules/NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`.agents/templates/PROJECT_ROADMAP_TEMPLATE.md`](../../../../.agents/templates/PROJECT_ROADMAP_TEMPLATE.md), [`.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md`](../../../../.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md), [`src/lab/lab_1/README.md`](../../../../src/lab/lab_1/README.md).
- **Created**: 2026-12-11T00:15:20+07:00
- **Last Updated**: 2026-12-12T20:00:31+07:00

`[STATUS: COMPLETED]`

---

## 1. AT A GLANCE & TIẾN ĐỘ

**Progress: `6 / 6` bài tập hoàn thành hoàn chỉnh** — Toàn bộ Bài 1–5 đã có notebook thực thi, artifact, kiểm thử 4 tầng và đã tổng hợp hoàn chỉnh vào Bài 6 ([`LAB1-REPORT.MD`](../../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD)).

```text
███████████████   6/6 (100%)   █ = done, ░ = remaining
```

1. **Bài tập 1 — Tính và phân tích ACF/PACF** (`Tuấn`) — `[X]` Đã hoàn thành & refactor ([`01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb))
2. **Bài tập 2 — Kiểm tra White Noise** (`Huy`) — `[X]` Đã hoàn thành ([`02_white_noise.ipynb`](../../../../src/lab/lab_1/notebook/02_white_noise.ipynb), [`white_noise.py`](../../../../src/lab/lab_1/src/white_noise/__init__.py), [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_2_white_noise/REPORT.md))
3. **Bài tập 3 — Phân rã chuỗi thời gian (Decomposition)** (`Hưng`) — `[X]` Đã hoàn thành ([`03_decomposition.ipynb`](../../../../src/lab/lab_1/notebook/03_decomposition.ipynb), [`decomposition.py`](../../../../src/lab/lab_1/src/decomposition/__init__.py), [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_3_decomposition/REPORT.md))
4. **Bài tập 4 — Kiểm tra và xử lý chất lượng dữ liệu** (`Nhật`) — `[X]` Đã hoàn thành ([`04_data_quality.ipynb`](../../../../src/lab/lab_1/notebook/04_data_quality.ipynb), [`data_quality.py`](../../../../src/lab/lab_1/src/data_quality/__init__.py), [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md))
5. **Bài tập 5 — Trực quan hóa dữ liệu chuỗi thời gian** (`Tú`) — `[X]` Đã hoàn thành ([`05_time_series_data_visualization.ipynb`](../../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb), [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_5_visualization/REPORT.md))
6. **Bài tập 6 — Viết báo cáo tổng hợp** (`Khôi`) — `[X]` Đã hoàn thành ([`LAB1-REPORT.MD`](../../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD))

> Status legend: `[X]` done · `[~]` in progress / needs refactor · `[ ]` not started · `[!]` blocked.

**Next:** Lab 1 hoàn thành `6 / 6` bài tập; sẵn sàng chuyển sang Lab 2.

---

## 2. TỔNG QUAN & NGUYÊN TẮC CHUNG

| Hạng mục | Quy ước đã thống nhất |
|---|---|
| **Dataset dùng chung** | Toàn bộ Lab 1 (Bài 1–6) sử dụng chung một tập dữ liệu theo tháng **`AirPassengers`** (tải cache-first qua Kaggle API trong [`data_loader.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py); đặc tả tại [`DATA_DESCRIPTION.md`](../../../../docs/description&report/labs/lab1/DATA_DESCRIPTION.md)). |
| **Tính độc lập khi làm việc** | Các bài tập 1–5 không phụ thuộc kết quả phân tích lẫn nhau nên được thực hiện **độc lập, song song** (cùng dùng chung nguồn dữ liệu `AirPassengers`). |
| **Hướng dẫn cấu hình `.env`** | Tham khảo [`ENV_SETUP_GUIDE.md`](../../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md) khi tải dữ liệu qua Kaggle API. |
| **Deadline nhóm thực hành (Bài 1–5)** | **21:00 — 11/12/2026** |
| **Deadline báo cáo tổng hợp (Bài 6)** | **21:00 — 12/12/2026** |

---

## 3. PHÂN CÔNG CHI TIẾT (BÀI 1–6)

| ID | Thành viên | Bài tập | Nhiệm vụ chi tiết | Trạng thái | Deadline |
|---:|---|---|---|---|---|
| `LAB1-EX1` | **Tuấn** | **Bài tập 1: Tính và phân tích ACF/PACF** | 1. Tải và xem trước dữ liệu (`head`, `info`, `describe`, `plot`). Viết module tải dữ liệu dùng Kaggle API (cache-first), kèm hướng dẫn cung cấp `.env`.<br/>2. Tính ACF, PACF đến **40 lags**.<br/>3. Kết luận:<br/>• Chuỗi có tự tương quan mạnh không?<br/>• Có xu hướng/mùa vụ thể hiện qua ACF/PACF không?<br/>• Lag nào quan trọng nhất? | `[X]` Đã hoàn thành refactor ([notebook](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb), [src](../../../../src/lab/lab_1/src/README.md), [tests](../../../../src/lab/lab_1/__tests__/test_lab1_deliverables.py), [report](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md)) | `21h - 11/12/2026` |
| `LAB1-EX2` | **Huy** | **Bài tập 2: Kiểm tra White Noise** | 1. Sinh dữ liệu white noise bằng NumPy (**1000 điểm**).<br/>2. Vẽ ACF → kiểm tra xem các lag có nằm trong ngưỡng tin cậy **95%** không.<br/>3. So sánh ACF của white noise với ACF của chuỗi `AirPassengers`.<br/>4. Viết **5 dòng** mô tả sự khác nhau. | `[X]` Đã hoàn thành ([notebook](../../../../src/lab/lab_1/notebook/02_white_noise.ipynb), [src](../../../../src/lab/lab_1/src/white_noise/__init__.py), [tests](../../../../src/lab/lab_1/__tests__/test_exercise_2_deliverables.py), [report](../../../../src/lab/lab_1/results/exercise_2_white_noise/REPORT.md)) | `21h - 11/12/2026` |
| `LAB1-EX3` | **Hưng** | **Bài tập 3: Phân rã chuỗi thời gian (Decomposition)** | 1. Sử dụng chuỗi dữ liệu theo tháng **`AirPassengers`**.<br/>2. Áp dụng **cả hai** phương pháp: **STL** và **Classical Decomposition** để đối chiếu.<br/>3. Vẽ 4 thành phần: `Observed`, `Trend`, `Seasonal`, `Residual`.<br/>4. Mô tả:<br/>• Xu hướng tăng/giảm?<br/>• Mùa vụ mạnh hay yếu?<br/>• Residual có giống white noise không? | `[X]` Đã hoàn thành ([notebook](../../../../src/lab/lab_1/notebook/03_decomposition.ipynb), [src](../../../../src/lab/lab_1/src/decomposition/__init__.py), [tests](../../../../src/lab/lab_1/__tests__/test_exercise_3_deliverables.py), [report](../../../../src/lab/lab_1/results/exercise_3_decomposition/REPORT.md)) | `21h - 11/12/2026` |
| `LAB1-EX4` | **Nhật** | **Bài tập 4: Kiểm tra và xử lý chất lượng dữ liệu** | 1. Tạo dữ liệu thiếu (`NaN`) **giả lập** trên chuỗi `AirPassengers`.<br/>2. Kiểm tra missing: `isna().sum()`.<br/>3. Xử lý missing bằng **2 cách**: `Forward-fill` và `Interpolation`.<br/>4. Phát hiện outliers bằng: **Rolling mean/variance** và **Z-score**.<br/>5. Vẽ biểu đồ trước và sau khi xử lý. | `[X]` Đã hoàn thành ([notebook](../../../../src/lab/lab_1/notebook/04_data_quality.ipynb), [src](../../../../src/lab/lab_1/src/data_quality/__init__.py), [tests](../../../../src/lab/lab_1/__tests__/test_exercise_4_deliverables.py), [report](../../../../src/lab/lab_1/results/exercise_4_data_quality/REPORT.md)) | `21h - 11/12/2026` |
| `LAB1-EX5` | **Tú** | **Bài tập 5: Trực quan hóa dữ liệu chuỗi thời gian** | 1. Vẽ line chart toàn bộ chuỗi `AirPassengers`.<br/>2. Vẽ rolling mean (`window=12`) và rolling std.<br/>3. Vẽ seasonal plot theo tháng.<br/>4. Vẽ heatmap seasonality (`month × year`).<br/>5. Kết luận: Xu hướng chung, các mùa vụ nổi bật, bất thường (nếu có). | `[X]` Đã hoàn thành ([notebook](../../../../src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb), [tests](../../../../src/lab/lab_1/__tests__/test_exercise_5_deliverables.py), [report](../../../../src/lab/lab_1/results/exercise_5_visualization/REPORT.md)) | `21h - 11/12/2026` |
| `LAB1-EX6` | **Khôi** | **Bài tập 6: Viết báo cáo tổng hợp** | Tổng hợp kết quả từ Bài 1–5 thành báo cáo hoàn chỉnh gồm:<br/>1. Mô tả dataset<br/>2. Kiểm tra ACF/PACF<br/>3. Kiểm tra white noise<br/>4. Phân rã chuỗi<br/>5. Vấn đề chất lượng dữ liệu<br/>6. Ý nghĩa trực quan hóa<br/>7. Kết luận: dữ liệu có phù hợp để dự báo không? | `[X]` Đã hoàn thành ([`LAB1-REPORT.MD`](../../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD)) | `21h - 12/12/2026` |

---

## 4. PHỤ THUỘC & LUỒNG THỰC HIỆN

```text
[AirPassengers Dataset (Kaggle API / Bài 1)]
        │
        ├──► LAB1-EX1 (Tuấn — Refactor)   ──┐
        ├──► LAB1-EX2 (Huy)               ──┤
        ├──► LAB1-EX3 (Hưng)              ──┼──► LAB1-EX6 (Khôi — Báo cáo tổng hợp)
        ├──► LAB1-EX4 (Nhật)              ──┤      Deadline: 21h - 12/12/2026
        └──► LAB1-EX5 (Tú)                ──┘
             Deadline: 21h - 11/12/2026
```

- **Critical Path**: Hoàn thiện/refactor Bài 1 và hoàn thành Bài 2–5 đúng `21h - 11/12/2026` để Khôi có đủ bằng chứng thực nghiệm tổng hợp cho Bài 6 trước `21h - 12/12/2026`.

---

## 5. CẤU TRÚC THƯ MỤC KỲ VỌNG & KIẾN TRÚC TRIỂN KHAI (6 BÀI TẬP)

### 5.1 Nguyên tắc phân tầng kiến trúc

Cấu trúc của [`src/lab/lab_1/`](../../../../src/lab/lab_1/README.md) được thiết kế theo mô hình tách biệt rõ ràng giữa **hạ tầng xử lý tái sử dụng (infrastructure-as-code / domain library)** và **lớp trình bày bài tập (homework presentation layer)**, tuân thủ [`CREATE_FOLDER_STRUCTURE_TEMPLATE.md`](../../../../.agents/templates/CREATE_FOLDER_STRUCTURE_TEMPLATE.md) và [`NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md):

| Tầng / Thư mục | Vai trò chính | Quy tắc ràng buộc |
|---|---|---|
| `src/` | **Domain Library** — chứa các module Python đơn nhiệm, tách theo năng lực nghiệp vụ để dùng chung cho nhiều bài tập. | **Không** viết các file runner kiểu 1-1 (`exercise_1.py`, `exercise_2.py`, ...). Mọi logic tính toán, tải dữ liệu, xử lý và vẽ biểu đồ phải đóng gói thành hàm/lớp tái sử dụng được và kiểm thử độc lập. |
| `notebook/` | **Homework Presentation Layer** — mỗi bài tập thực hành (`Bài 1`–`Bài 5`) tương ứng đúng một notebook mỏng (`01_*.ipynb`–`05_*.ipynb`). | Notebook chỉ làm nhiệm vụ: đọc cấu hình từ `config/config.yaml`, `import` các module từ `src/`, thực thi pipeline theo từng bước đề bài, hiển thị bảng/biểu đồ trực quan, xuất artifact sang `results/` và trình bày nhận xét/kết luận. |
| `config/` | **Cấu hình tập trung** (`config/config.yaml`) — khai báo toàn bộ tham số dùng chung và tham số từng bài. | Không hardcode các hằng số như `dataset_slug`, `random_seed`, `max_lags=40`, `white_noise_n=1000`, `alpha=0.05`, `seasonal_period=12`, `rolling_window=12`, tỷ lệ giả lập `NaN` hay ngưỡng `Z-score` trong code hoặc notebook. |
| `data/` | **Kho dữ liệu cục bộ** tách làm hai vùng `data/raw/` và `data/processed/`. | `data/raw/` là read-only (lưu bản tải nguyên vẹn từ Kaggle API); `data/processed/*` là chuỗi chuẩn hóa/dùng cho quá trình mô phỏng NaN values theo mục đích của lab 1. Thư mục `data/` bị `.gitignore` bỏ qua (chỉ giữ `.gitkeep`). |
| `results/` | **Đầu ra thực nghiệm chuẩn hóa** theo từng bài tập (`exercise_1_acf_pacf/` đến `exercise_6_final_report/`). | Mỗi bài 1–5 xuất đồng bộ biểu đồ `.png`, bảng số liệu `.csv`, metadata `summary.json` và báo cáo con `REPORT.md` để Bài 6 (`LAB1_FINAL_REPORT.md`) tích hợp nhất quán. |
| `__tests__/` | **Kiểm thử 4 tầng** khớp sẵn với khung thư mục hiện có của Lab 1. | Tách biệt kiểm thử cấu hình (`config/__tests__/`), unit test module hạ tầng (`src/__tests__/`), smoke test thực thi notebook (`notebook/__tests__/`), và kiểm thử đầy đủ đầu ra tích hợp cho Bài 6 (`__tests__/` ở gốc Lab 1). |

### 5.2 Cây thư mục kỳ vọng (`src/lab/lab_1/`)

```text
src/lab/lab_1/
├── README.md                                      # Mục lục Lab 1, hướng dẫn cài đặt & chạy kiểm thử
├── requirements.txt                               # Thư viện Python cho Lab 1
├── .env.example                                   # Mẫu biến môi trường Kaggle API (.env được gitignore)
│
├── config/
│   ├── README.md
│   ├── config.yaml                                # Tham số dùng chung (dataset, seed, lags=40, wn_n=1000, alpha=0.05, period=12, window=12, nan_ratio, z_thresh)
│   └── __tests__/
│       ├── .gitkeep
│       ├── README.md
│       └── test_config.py                         # Kiểm tra schema & giá trị bắt buộc trong config.yaml
│
├── data/                                          # Dữ liệu runtime cục bộ (gitignored trừ .gitkeep)
│   ├── raw/
│   │   ├── .gitkeep
│   │   └── AirPassengers.csv                      # Dữ liệu gốc tải từ Kaggle API (read-only)
│   └── processed/
│       ├── .gitkeep
│       └── AirPassengers_clean.csv                # Chuỗi theo tháng đã chuẩn hóa, dùng chung cho Bài 1–5
│
├── docs/
│   ├── DATA_DESCRIPTION.md                        # Mô tả nguồn, schema, thống kê & quy trình làm sạch (refactor từ data.md)
│   ├── ENV_SETUP_GUIDE.md                         # Hướng dẫn cấu hình Kaggle API & .env (refactor từ huong_dan_cap_env.md)
│   └── CODE_BASE_AUDIT.md                            # Nhật ký audit & đối chiếu tiêu chí Lab 1 (refactor từ audit_code.md)
│
├── src/                                           # Tầng hạ tầng tái sử dụng (KHÔNG chứa script chạy riêng từng bài)
│   ├── README.md
│   ├── __init__.py
│   ├── config_loader.py                           # Đọc config/config.yaml, nạp .env & chuẩn hóa đường dẫn
│   ├── data_loader.py                             # Tải dữ liệu qua Kaggle API & nạp/chuẩn hóa AirPassengers
│   ├── autocorrelation.py                         # Tính ACF/PACF (40 lags, Levinson-Durbin), ngưỡng 95% CI, lọc lag có ý nghĩa
│   ├── white_noise.py                             # Sinh white noise bằng NumPy, kiểm tra 95% CI & so sánh ACF với chuỗi thực
│   ├── decomposition.py                           # Phân rã STL và Classical Decomposition (4 thành phần) + kiểm tra residual
│   ├── data_quality.py                            # Giả lập NaN, thống kê missing, xử lý ffill/interpolation, rolling mean/var & Z-score outliers
│   ├── visualization.py                           # Các hàm vẽ tái sử dụng (line, ACF/PACF, decomposition, before/after, rolling, seasonal, heatmap)
│   ├── artifact_io.py                             # Chuẩn hóa lưu PNG, CSV, summary.json cho Bài 1–5 để Bài 6 kiểm tra/đọc lại
│   └── __tests__/                                 # Unit test cho từng module hạ tầng trong src/
│       ├── .gitkeep
│       ├── README.md
│       ├── test_config_loader.py
│       ├── test_data_loader.py
│       ├── test_autocorrelation.py
│       ├── test_white_noise.py
│       ├── test_decomposition.py
│       ├── test_data_quality.py
│       └── test_visualization.py
│
├── notebook/                                      # Lớp trình bày bài tập (mỗi bài 1 notebook import từ src/)
│   ├── README.md
│   ├── 01_acf_pacf.ipynb                          # Bài 1 (Tuấn): Khám phá dữ liệu & phân tích ACF/PACF 40 lags
│   ├── 02_white_noise.ipynb                       # Bài 2 (Huy): Sinh white noise 1000 điểm & đối chiếu ACF với AirPassengers
│   ├── 03_decomposition.ipynb                     # Bài 3 (Hưng): Phân rã STL & Classical Decomposition (4 thành phần)
│   ├── 04_data_quality.ipynb                      # Bài 4 (Nhật): Giả lập NaN, ffill vs interpolation, rolling & Z-score outliers
│   ├── 05_visualization.ipynb                     # Bài 5 (Tú): Line chart, rolling mean/std (w=12), seasonal plot & heatmap
│   └── __tests__/
│       ├── .gitkeep
│       ├── README.md
│       └── test_notebooks_smoke.py                # Smoke test chạy notebook sạch lỗi & sinh đủ artifact
│
├── results/                                       # Artifact đầu ra từ các notebook & báo cáo tổng hợp Bài 6
│   ├── exercise_1_acf_pacf/
│   │   ├── 01_airpassengers_timeseries.png
│   │   ├── 02_acf_pacf_40lags.png
│   │   ├── acf_pacf_40lags.csv
│   │   ├── summary.json
│   │   └── REPORT.md
│   ├── exercise_2_white_noise/
│   │   ├── 01_white_noise_series.png
│   │   ├── 02_white_noise_acf_95ci.png
│   │   ├── 03_acf_comparison_wn_vs_airpassengers.png
│   │   ├── white_noise_acf.csv
│   │   ├── summary.json
│   │   └── REPORT.md                              # Bao gồm đoạn 5 dòng mô tả sự khác nhau
│   ├── exercise_3_decomposition/
│   │   ├── 01_stl_decomposition.png
│   │   ├── 02_classical_decomposition.png
│   │   ├── 03_residual_diagnostics.png
│   │   ├── decomposition_components.csv
│   │   ├── summary.json
│   │   └── REPORT.md
│   ├── exercise_4_data_quality/
│   │   ├── 00_baseline_timeseries.png
│   │   ├── 01_original_and_missing_series.png
│   │   ├── 02_imputation_comparison.png
│   │   ├── 03_imputation_error_comparison.png
│   │   ├── 04_rolling_statistics.png
│   │   ├── 05_outlier_detection.png
│   │   ├── 06_before_after_treatment.png
│   │   ├── missing_value_comparison.csv
│   │   ├── imputation_metrics.csv
│   │   ├── rolling_statistics.csv
│   │   ├── outlier_diagnostics.csv
│   │   ├── treatment_comparison.csv
│   │   ├── summary.json
│   │   └── REPORT.md
│   ├── exercise_5_visualization/
│   │   ├── 01_full_timeseries_line.png
│   │   ├── 02_rolling_mean_std_w12.png
│   │   ├── 03_monthly_seasonal_plot.png
│   │   ├── 04_seasonality_heatmap_month_year.png
│   │   ├── summary.json
│   │   └── REPORT.md
│   └── exercise_6_final_report/                   # Đầu ra cuối cùng do Khôi tổng hợp
│       └── LAB1_FINAL_REPORT.md                   # Tích hợp kết quả Bài 1–5 theo đúng 7 mục của Bài 6
│
└── __tests__/                                     # Kiểm thử tích hợp toàn Lab 1
    ├── .gitkeep
    ├── README.md
    └── test_lab1_deliverables.py                  # Kiểm tra toàn bộ artifact Bài 1–5 & liên kết trong LAB1_FINAL_REPORT.md
```

### 5.3 Trách nhiệm từng module trong `src/`

| Module | Trách nhiệm đơn nhiệm (Single Responsibility) | Bài tập sử dụng lại |
|---|---|---|
| `src/config_loader/__init__.py` | Đọc `config/config.yaml`, nạp biến môi trường từ `.env` (khi có) và trả về đường dẫn chuẩn hóa cho `data/`, `results/`. | Bài 1, 2, 3, 4, 5 |
| `src/data_loader/__init__.py` | Tải `AirPassengers.csv` qua Kaggle API vào `data/raw/` (nếu chưa có), làm sạch `DatetimeIndex` tần suất tháng (`MS`) và cung cấp chuỗi sạch từ `data/processed/AirPassengers_clean.csv`. | Bài 1, 2, 3, 4, 5 |
| `src/autocorrelation/__init__.py` | Tính ACF và PACF đến `nlags=40` (dùng `method="ldb"` để đảm bảo `|PACF| <= 1`), tính ngưỡng tin cậy 95% (`±1.96/sqrt(N)`), xác định các lag có ý nghĩa và đỉnh mùa vụ. | Bài 1, 2, 3 (kiểm tra residual) |
| `src/white_noise/__init__.py` | Sinh chuỗi white noise Gaussian bằng NumPy (`n=1000`, cố định seed), kiểm tra tỷ lệ lag nằm trong khoảng tin cậy 95% và tạo bảng đối chiếu ACF với `AirPassengers`. | Bài 2, 3 (đối chiếu residual) |
| `src/decomposition/__init__.py` | Thực hiện cả hai phương pháp **STL** và **Classical Decomposition** (`period=12`), trích xuất 4 thành phần (`Observed`, `Trend`, `Seasonal`, `Residual`) và tính chỉ số đánh giá cường độ trend/mùa vụ/nhiễu dư. | Bài 3 |
| `src/data_quality/__init__.py` | Tạo `NaN` giả lập có kiểm soát trên `AirPassengers`, thống kê `isna().sum()`, điền khuyết bằng `Forward-fill` và `Interpolation`, tính sai số khôi phục (MAE/RMSE) và phát hiện ngoại lệ bằng **Rolling mean/variance** kết hợp **Z-score** và **IQR**, kèm mô phỏng anomaly có kiểm soát và treatment. | Bài 4 |
| `src/visualization/__init__.py` | Cung cấp các hàm vẽ matplotlib/seaborn chuẩn hóa (line chart, ACF/PACF, đối chiếu ACF, 4 thành phần phân rã, trước/sau xử lý missing & outliers, rolling mean/std `window=12`, seasonal plot theo tháng, heatmap `month × year`). | Bài 1, 2, 3, 4, 5 |
| `src/artifact_io/__init__.py` | Lưu biểu đồ `.png` độ phân giải cố định, bảng `.csv` và `summary.json` theo cấu trúc thống nhất vào `results/exercise_*/`, giúp Bài 6 đọc và đối chiếu số liệu tự động. | Bài 1, 2, 3, 4, 5 (và Bài 6 đọc lại) |

### 5.4 Ma trận tái sử dụng giữa `notebook/` & `results/` với `src/`

| Bài tập | Thành viên | Sản phẩm chính (`notebook/` hoặc `results/`) | Module `src/` được import | Đầu ra bắt buộc trong `results/` |
|---|---|---|---|---|
| `LAB1-EX1` | **Tuấn** | `notebook/01_acf_pacf.ipynb` | `config_loader`, `data_loader`, `autocorrelation`, `visualization`, `artifact_io` | `results/exercise_1_acf_pacf/` (`2 PNG`, `acf_pacf_40lags.csv`, `summary.json`, `REPORT.md`) |
| `LAB1-EX2` | **Huy** | `notebook/02_white_noise.ipynb` | `config_loader`, `data_loader`, `white_noise`, `autocorrelation`, `visualization`, `artifact_io` | `results/exercise_2_white_noise/` (`3 PNG`, `white_noise_acf.csv`, `summary.json`, `REPORT.md`) |
| `LAB1-EX3` | **Hưng** | `notebook/03_decomposition.ipynb` | `config_loader`, `data_loader`, `decomposition`, `autocorrelation`, `white_noise`, `visualization`, `artifact_io` | `results/exercise_3_decomposition/` (`3 PNG`, `decomposition_components.csv`, `summary.json`, `REPORT.md`) |
| `LAB1-EX4` | **Nhật** | `notebook/04_data_quality.ipynb` | `config_loader`, `data_loader`, `data_quality`, `visualization`, `artifact_io` | `results/exercise_4_data_quality/` (`7 PNG`, `5 CSV`, `summary.json`, `REPORT.md`) |
| `LAB1-EX5` | **Tú** | `notebook/05_visualization.ipynb` | `config_loader`, `data_loader`, `visualization`, `artifact_io` | `results/exercise_5_visualization/` (`4 PNG`, `summary.json`, `REPORT.md`) |
| `LAB1-EX6` | **Khôi** | `results/exercise_6_final_report/LAB1-REPORT.MD` | Không viết code xử lý mới; đọc & tổng hợp từ `results/exercise_1..5/` | `results/exercise_6_final_report/LAB1-REPORT.MD` (đủ 7 mục báo cáo) |

### 5.5 Kết quả chuẩn hóa sau khi refactor Bài 1

Bản cài đặt Bài 1 trong [`src/lab/lab_1/`](../../../../src/lab/lab_1/README.md) đã hoàn tất chuẩn hóa theo 4 hạng mục:

1. **Tách script đơn khối sang thư viện hạ tầng `src/`**: Đã xóa `src/exercise_1_acf_pacf.py`, chuyển logic thành 5 module tái sử dụng ([`config_loader.py`](../../../../src/lab/lab_1/src/config_loader/__init__.py), [`data_loader.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py), [`autocorrelation.py`](../../../../src/lab/lab_1/src/autocorrelation/__init__.py), [`visualization.py`](../../../../src/lab/lab_1/src/visualization/__init__.py), [`artifact_io.py`](../../../../src/lab/lab_1/src/artifact_io/__init__.py)) kèm cấu hình trung tâm [`config/config.yaml`](../../../../src/lab/lab_1/config/config.yaml).
2. **Chuẩn hóa notebook theo `NN_<purpose>.ipynb`**: Đã chuyển sang [`notebook/01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) tuân thủ [`NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md) và [`NOTEBOOK_HEADER_CONVENTION.md`](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md).
3. **Chuẩn hóa tài liệu `docs/` theo `UPPER_SNAKE_CASE.md`**: Đã chuyển sang [`DATA_DESCRIPTION.md`](../../../../docs/description&report/labs/lab1/DATA_DESCRIPTION.md), [`ENV_SETUP_GUIDE.md`](../../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md) và [`CODE_BASE_AUDIT.md`](../../../../docs/description&report/labs/lab1/CODE_BASE_AUDIT.md).
4. **Không nhân bản dữ liệu thô trong `results/`**: Giữ `AirPassengers.csv` tại `data/raw/` và `AirPassengers_clean.csv` tại `data/processed/` làm nguồn dùng chung; giữ nguyên [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md).

---

## 6. OUTPUT CUỐI CÙNG CỦA LAB 1

Toàn bộ năm bài tập thực hành (`LAB1-EX1` → `LAB1-EX5`) được hoàn thành, kết quả được đối chiếu và tích hợp theo đúng thứ tự báo cáo của **Bài tập 6 (`LAB1-EX6`)**. Báo cáo cuối cùng có đầy đủ bằng chứng thực nghiệm (biểu đồ, chỉ số, nhận xét) và kết luận rõ ràng về đặc điểm chuỗi cũng như khả năng sử dụng tập dữ liệu `AirPassengers` cho bài toán dự đoán.
