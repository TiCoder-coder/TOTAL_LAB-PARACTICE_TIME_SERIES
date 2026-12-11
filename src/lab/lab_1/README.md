# LAB 1 — KHÁM PHÁ CẤU TRÚC & CHẨN ĐOÁN TIỀN MÔ HÌNH HÓA CHUỖI THỜI GIAN

- **Motivation/Background**: Trước khi huấn luyện bất kỳ mô hình dự báo chuỗi thời gian nào, người làm mô hình cần xác định rõ dữ liệu có mang cấu trúc tín hiệu dự báo được hay chỉ là nhiễu trắng ngẫu nhiên, đồng thời nhận diện chính xác tính dừng, xu hướng, chu kỳ mùa vụ, sự thay đổi phương sai và chất lượng dữ liệu.
- **Purpose**: Cung cấp tài liệu tổng quan kiến trúc, định nghĩa bài toán, đặc tả dataset `AirPassengers`, kết luận dự kiến về khả năng dự báo kèm chiến lược mô hình hóa, và hướng dẫn vận hành toàn bộ Lab 1.
- **Overview Pipeline**: Cấu hình tập trung tại [`config/config.yaml`](config/config.yaml) → hạ tầng xử lý tái sử dụng trong [`src/`](src/README.md) → hệ thống notebook trình bày từng bài tập trong [`notebook/`](notebook/README.md) → kết quả chuẩn hóa tại `results/` → kiểm thử tự động 4 tầng tại `__tests__/`.
- **Detailed Plan**: §1 Định nghĩa bài toán; §2 Dataset sử dụng (`AirPassengers`); §3 Tổng quan cấu trúc thư mục & kiến trúc Lab 1; §4 Kết luận dự kiến: Dataset có dự báo được không & Chiến lược dự báo; §5 Trạng thái các bài tập & Hướng dẫn chạy lại.
- **References**: [`../../../docs/plan/plan_overview/LAB1-PLAN.MD`](../../../docs/plan/plan_overview/LAB1-PLAN.MD), [`docs/DATA_DESCRIPTION.md`](docs/DATA_DESCRIPTION.md), [`docs/ENV_SETUP_GUIDE.md`](docs/ENV_SETUP_GUIDE.md), [`docs/AUDIT_REPORT.md`](docs/AUDIT_REPORT.md).
- **Created**: 2026-12-10T21:50:00+07:00
- **Last Updated**: 2026-12-11T18:15:00+07:00

`[STATUS: ACTIVE]`

---

## 1. ĐỊNH NGHĨA BÀI TOÁN (PROBLEM DEFINITION)

Lab 1 giải quyết bài toán **Khám phá đặc tính cấu trúc và Chẩn đoán tiền mô hình hóa chuỗi thời gian đơn biến (Univariate Time Series Exploratory & Pre-Modeling Diagnostics)** trên dữ liệu lưu lượng hành khách hàng không theo tháng.

Thay vì áp dụng mù quáng một thuật toán dự báo ngay lập tức, Lab 1 chia quá trình khảo sát thành **6 bài toán con liên kết chặt chẽ**:
1. **Phân tích tự tương quan (`Bài tập 1 — ACF/PACF`)**: Lượng hóa mức độ phụ thuộc tuyến tính giữa giá trị hiện tại $Y_t$ với quá khứ $Y_{t-k}$ (đến `40 lags`) để phát hiện quán tính ngắn hạn, chữ ký xu hướng và chu kỳ mùa vụ.
2. **Đối chứng nhiễu trắng (`Bài tập 2 — White Noise`)**: Kiểm chứng sự khác biệt bản chất giữa một quá trình ngẫu nhiên thuần túy không thể dự báo (*white noise*) với chuỗi thực nghiệm có cấu trúc.
3. **Phân rã thành phần (`Bài tập 3 — Decomposition`)**: Tách chuỗi quan sát thành `Trend`, `Seasonal` và `Residual` bằng cả **STL** lẫn **Classical Decomposition** để đánh giá cường độ từng thành phần và kiểm tra tính ngẫu nhiên của phần dư.
4. **Kiểm định chất lượng dữ liệu (`Bài tập 4 — Data Quality`)**: Đánh giá độ nhạy của chuỗi trước dữ liệu khuyết (`Forward-fill` so với `Interpolation`) và phát hiện điểm dị biệt bằng thống kê trượt (`Rolling mean/variance`) kết hợp `Z-score`.
5. **Trực quan hóa đa chiều (`Bài tập 5 — Visualization`)**: Quan sát toàn diện động lực học của chuỗi qua biểu đồ đường, thống kê trượt 12 tháng, biểu đồ mùa vụ theo tháng và bản đồ nhiệt (`month x year`).
6. **Tổng hợp bằng chứng & Quyết định mô hình hóa (`Bài tập 6 — Final Report`)**: Tích hợp toàn bộ bằng chứng thực nghiệm từ Bài 1–5 để đưa ra kết luận cuối cùng về tính khả dự báo và thiết kế pipeline tiền xử lý cho giai đoạn dự báo.

---

## 2. DATASET SỬ DỤNG (`AIRPASSENGERS`)

Toàn bộ 6 bài tập của Lab 1 thống nhất sử dụng tập dữ liệu kinh điển **`AirPassengers`** (xem chi tiết tại [`docs/DATA_DESCRIPTION.md`](docs/DATA_DESCRIPTION.md)):

| Thuộc tính | Chi tiết |
|---|---|
| **Nguồn tải chính thức** | Kaggle Dataset `chirag19/air-passengers` (nạp tự động theo cơ chế **cache-first** qua [`src/data_loader.py`](src/data_loader.py) và cấu hình `.env` theo [`docs/ENV_SETUP_GUIDE.md`](docs/ENV_SETUP_GUIDE.md)) |
| **Đối tượng đo lường** | Tổng số hành khách hàng không quốc tế theo tháng (đơn vị: nghìn lượt) |
| **Khung thời gian & Tần suất** | `1949-01` đến `1960-12` — **144 quan sát** liên tục, tần suất đầu tháng (`MS`), `0` giá trị khuyết |
| **Quy mô & Phân tán** | `Mean = 280.30`, `Std = 119.97` (`CV = 42.80%`), `Min = 104` (`1949-11`), `Median = 265.50`, `Max = 622` (`1960-07`) |
| **Đặc tính cấu trúc nổi bật** | Trung bình năm tăng `3.76x` (`126.67 -> 476.17`); biên độ dao động nội năm tăng `5.27x` (`44 -> 232`); đỉnh mùa vụ cố định vào Tháng 7–8 (`+25.3%` so với trung bình năm) và đáy vào Tháng 11 & Tháng 2 (`-16.9%` đến `-16.2%`) |

---

## 3. TỔNG QUAN CẤU TRÚC LAB 1 & KIẾN TRÚC PHÂN TẦNG

Lab 1 áp dụng nguyên tắc phân tách rạch ròi giữa **hạ tầng mã nguồn tái sử dụng (`src/`)** và **lớp trình bày bài tập (`notebook/`)**:
- **`src/` (Infrastructure-as-Code / Reusable Domain Library)**: Chỉ chứa các module chức năng độc lập dùng chung cho nhiều bài tập (đọc cấu hình, tải/làm sạch dữ liệu, tính tự tương quan, phân rã, xử lý chất lượng dữ liệu, vẽ biểu đồ, lưu trữ artifact). Không viết script bài tập đơn khối trong `src/`.
- **`notebook/` (Homework Presentation Layer)**: Mỗi bài tập 1–5 là một notebook mỏng gọi hàm từ `src/` và tham số từ [`config/config.yaml`](config/config.yaml), vừa hiển thị kết quả trực quan kèm phân tích, vừa xuất artifact chuẩn hóa vào `results/`.
- **`__tests__/` (4-Tier Verification)**: Kiểm thử phân bố ở 4 cấp (`config/__tests__/`, `src/__tests__/`, `notebook/__tests__/`, và `__tests__/` ở gốc Lab 1).

```text
src/lab/lab_1/
├── README.md                                  # Tổng quan bài toán, kiến trúc, kết luận dự báo & hướng dẫn chạy
├── requirements.txt                           # Danh mục thư viện phụ thuộc của Lab 1
├── .env.example                               # Mẫu cấu hình biến môi trường Kaggle API (.env được gitignore)
├── config/
│   ├── README.md
│   ├── config.yaml                            # Nguồn tham số tập trung duy nhất cho toàn bộ Lab 1
│   └── __tests__/test_config.py               # Kiểm thử schema & ràng buộc tham số cấu hình
├── data/                                      # Dữ liệu cục bộ (gitignored trừ .gitkeep)
│   ├── raw/AirPassengers.csv                  # Dữ liệu gốc tải từ Kaggle API (read-only)
│   └── processed/AirPassengers_clean.csv      # Chuỗi chuẩn hóa tần suất MS dùng chung cho Bài 1–5
├── docs/
│   ├── DATA_DESCRIPTION.md                    # Đặc tả dữ liệu & thống kê khám phá (EDA)
│   ├── ENV_SETUP_GUIDE.md                     # Hướng dẫn thiết lập Kaggle API & .env
│   └── AUDIT_REPORT.md                        # Báo cáo kiểm định kiến trúc & số liệu
├── src/                                       # Thư viện hạ tầng tái sử dụng
│   ├── config_loader.py                       # Nạp config.yaml, .env & giải quyết đường dẫn
│   ├── data_loader.py                         # Cache-first Kaggle loader & làm sạch chuỗi AirPassengers
│   ├── autocorrelation.py                     # Tính ACF/PACF, ngưỡng 95% CI & kiểm chứng đỉnh mùa vụ
│   ├── white_noise.py                         # Sinh white noise, kiểm định 95% CI & Ljung-Box
│   ├── decomposition.py                       # Phân rã STL / Classical & chẩn đoán residual
│   ├── visualization.py                       # Các hàm vẽ biểu đồ chuẩn hóa dùng chung
│   ├── artifact_io.py                         # Xuất PNG, CSV, summary.json đồng nhất
│   └── __tests__/                             # Unit test cho từng module trong src/
├── notebook/                                  # Lớp trình bày bài tập (Bài 1–3 đã hoàn thành; Bài 4–5 sẽ mở rộng)
│   ├── 01_acf_pacf.ipynb                      # Bài tập 1: Xem trước dữ liệu (head/info/describe/plot) & ACF/PACF 40 lags
│   ├── 02_white_noise.ipynb                   # Bài tập 2: Kiểm tra White Noise & đối chiếu AirPassengers
│   ├── 03_decomposition.ipynb                 # Bài tập 3: Phân rã STL & Classical Decomposition
│   └── __tests__/                             # Smoke tests thực thi notebook & hình ảnh inline
├── results/                                   # Kho lưu trữ kết quả chuẩn hóa của từng bài tập
│   ├── exercise_1_acf_pacf/                   # PNG, acf_pacf_40lags.csv, summary.json & REPORT.md
│   ├── exercise_2_white_noise/                # PNG, white_noise_acf.csv, summary.json & REPORT.md
│   └── exercise_3_decomposition/              # PNG, decomposition_components.csv, summary.json & REPORT.md
└── __tests__/
    ├── test_lab1_deliverables.py              # Kiểm thử artifact Bài 1
    ├── test_exercise_2_deliverables.py        # Kiểm thử artifact Bài 2
    └── test_exercise_3_deliverables.py        # Kiểm thử artifact Bài 3
```

---

## 4. KẾT LUẬN DỰ KIẾN: DATASET CÓ DÙNG ĐỂ DỰ BÁO ĐƯỢC KHÔNG & DỰ BÁO NHƯ THẾ NÀO?

---

## 5. TRẠNG THÁI BÀI TẬP & HƯỚNG DẪN CHẠY LẠI

### 5.1 Tiến độ hiện tại trong [`src/lab/lab_1/`](README.md)

- **Bài tập 1 — Tính và phân tích ACF/PACF (Tuấn)**: **Đã hoàn thành**
  - Notebook trình bày (đã thực thi): [`notebook/01_acf_pacf.ipynb`](notebook/01_acf_pacf.ipynb)
  - Báo cáo kết luận & số liệu: [`results/exercise_1_acf_pacf/REPORT.md`](results/exercise_1_acf_pacf/REPORT.md), [`results/exercise_1_acf_pacf/summary.json`](results/exercise_1_acf_pacf/summary.json), [`results/exercise_1_acf_pacf/acf_pacf_40lags.csv`](results/exercise_1_acf_pacf/acf_pacf_40lags.csv)
  - Biểu đồ: [`results/exercise_1_acf_pacf/01_airpassengers_timeseries.png`](results/exercise_1_acf_pacf/01_airpassengers_timeseries.png), [`results/exercise_1_acf_pacf/02_acf_pacf_40lags.png`](results/exercise_1_acf_pacf/02_acf_pacf_40lags.png)
- **Bài tập 3 — Phân rã chuỗi thời gian (Decomposition) (Hưng)**: **Đã hoàn thành**
  - Notebook trình bày (đã thực thi): [`notebook/03_decomposition.ipynb`](notebook/03_decomposition.ipynb)
  - Báo cáo kết luận & số liệu: [`results/exercise_3_decomposition/REPORT.md`](results/exercise_3_decomposition/REPORT.md), [`results/exercise_3_decomposition/summary.json`](results/exercise_3_decomposition/summary.json), [`results/exercise_3_decomposition/decomposition_components.csv`](results/exercise_3_decomposition/decomposition_components.csv)
  - Biểu đồ: [`results/exercise_3_decomposition/01_stl_decomposition.png`](results/exercise_3_decomposition/01_stl_decomposition.png), [`results/exercise_3_decomposition/02_classical_decomposition.png`](results/exercise_3_decomposition/02_classical_decomposition.png), [`results/exercise_3_decomposition/03_residual_diagnostics.png`](results/exercise_3_decomposition/03_residual_diagnostics.png)
- **Các bài tập khác (Bài 2, 4–6)**: Xem trạng thái thực tế trong nhánh và lộ trình tại [`LAB1-PLAN.MD`](../../../docs/plan/plan_overview/LAB1-PLAN.MD).

### 5.2 Lệnh cài đặt & kiểm chứng (từ thư mục gốc repository)

```bash
# 1. Cài đặt thư viện phụ thuộc
pip install -r src/lab/lab_1/requirements.txt

# 2. (Tùy chọn khi máy chưa có data/raw/AirPassengers.csv) Tạo file .env theo docs/ENV_SETUP_GUIDE.md
cp src/lab/lab_1/.env.example src/lab/lab_1/.env

# 3. Chạy toàn bộ hệ thống kiểm thử tự động 4 tầng của Lab 1
pytest src/lab/lab_1 -q
```
