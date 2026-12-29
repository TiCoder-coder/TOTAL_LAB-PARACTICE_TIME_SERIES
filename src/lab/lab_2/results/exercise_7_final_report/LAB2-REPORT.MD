# Báo cáo nội dung bài tập Lab 2

- **Motivation/Background**: Lab 2 tập trung vào quy trình nhận diện tính dừng, kiểm định Augmented Dickey–Fuller (ADF), xác định bậc sai phân `d`, kết hợp ACF/PACF để thiết lập mô hình ARIMA trên tập dữ liệu doanh số bán lẻ hàng tháng (`a10.csv`), đồng thời mở rộng sang mô hình SARIMA có tính mùa vụ trên tập `AirPassengers` tái sử dụng từ Lab 1.
- **Purpose**: Tổng hợp đầy đủ kết quả thực nghiệm của Bài 1–5 và Bài nâng cao (Bài 6) thành một báo cáo hoàn chỉnh, trả lời toàn bộ 20 câu hỏi của phần thực hành và đánh giá định lượng hiệu năng giữa SARIMA và ARIMA dựa trên số liệu đã kiểm chứng.
- **Overview Pipeline**: Đọc artifact `REPORT.md`, `summary.json`, bảng `.csv` và biểu đồ `.png` của `exercise_1_eda` đến `exercise_6_sarima_advanced` → đối chiếu chéo số liệu → biên soạn báo cáo tổng hợp → kiểm tra tính toàn vẹn của mục lục và liên kết tương đối.
- **Detailed Plan**: §1 Mục tiêu & mô tả hai tập dữ liệu · §2 Bài 1: Khám phá dữ liệu (EDA) · §3 Bài 2: Kiểm định ADF trên chuỗi gốc · §4 Bài 3: Sai phân & kiểm định lại · §5 Bài 4: Phân tích ACF & PACF · §6 Bài 5: Thiết lập ARIMA – Dự đoán – Đánh giá · §7 Bài 6 (Nâng cao): Mô hình SARIMA & so sánh với ARIMA · §8 Kết luận tổng hợp.
- **References**: [MD_CONVENTION.md](../../../../../.agents/rules/MD_CONVENTION.md), [exercise_1_eda REPORT](../exercise_1_eda/REPORT.md), [exercise_2_adf_original REPORT](../exercise_2_adf_original/REPORT.md), [exercise_3_differencing REPORT](../exercise_3_differencing/REPORT.md), [exercise_4_acf_pacf REPORT](../exercise_4_acf_pacf/REPORT.md), [exercise_5_arima REPORT](../exercise_5_arima/REPORT.md), [exercise_6_sarima_advanced REPORT](../exercise_6_sarima_advanced/REPORT.md).
- **Created**: 2026-12-29T14:04:00+07:00
- **Last Updated**: 2026-12-29T14:04:00+07:00

---

Trong phân tích và dự báo chuỗi thời gian, phần lớn dữ liệu kinh doanh thực tế đều không dừng do chịu chi phối đồng thời của xu hướng dài hạn và biến động mùa vụ lặp lại theo chu kỳ. Để xây dựng các mô hình thống kê cổ điển như **ARIMA** hay **SARIMA**, việc kiểm định tính dừng, xác định bậc sai phân phù hợp, đọc đúng cấu trúc tự tương quan và đánh giá ngoài mẫu không rò rỉ dữ liệu là những bước nền tảng bắt buộc.

Báo cáo này tổng hợp kết quả thực hành Lab 2 trên hai tập dữ liệu thực tế theo tháng: **Monthly Retail Sales (`a10.csv`)** cho quy trình xây dựng và đánh giá ARIMA (Bài 1–5) và **AirPassengers (`AirPassengers.csv`)** tái sử dụng từ Lab 1 cho bài toán nâng cao so sánh trực tiếp giữa **SARIMA** và **ARIMA** (Bài 6).

## Nội dung trình bày

1. [Mục tiêu và mô tả hai tập dữ liệu](#1-mục-tiêu-và-mô-tả-hai-tập-dữ-liệu)

2. [Bài 1: Khám phá dữ liệu (EDA)](#2-bài-1-khám-phá-dữ-liệu-eda)

    2.1. [Nạp dữ liệu, chuẩn hóa trục thời gian và thống kê mô tả](#21-nạp-dữ-liệu-chuẩn-hóa-trục-thời-gian-và-thống-kê-mô-tả)

    2.2. [Trực quan hóa chuỗi thời gian, thống kê trượt và profile mùa vụ](#22-trực-quan-hóa-chuỗi-thời-gian-thống-kê-trượt-và-profile-mùa-vụ)

    2.3. [Trả lời các câu hỏi Bài 1](#23-trả-lời-các-câu-hỏi-bài-1)

3. [Bài 2: Kiểm định ADF trên chuỗi gốc](#3-bài-2-kiểm-định-adf-trên-chuỗi-gốc)

    3.1. [Kết quả kiểm định ADF chuỗi gốc Dataset 1](#31-kết-quả-kiểm-định-adf-chuỗi-gốc-dataset-1)

    3.2. [Trả lời các câu hỏi Bài 2](#32-trả-lời-các-câu-hỏi-bài-2)

4. [Bài 3: Sai phân và kiểm định lại](#4-bài-3-sai-phân-và-kiểm-định-lại)

    4.1. [Sai phân bậc 1, đồ thị chuỗi sau sai phân và kiểm định ADF/KPSS](#41-sai-phân-bậc-1-đồ-thị-chuỗi-sau-sai-phân-và-kiểm-định-adfkpss)

    4.2. [Độ nhạy kiểm định và dấu hiệu sai phân thừa](#42-độ-nhạy-kiểm-định-và-dấu-hiệu-sai-phân-thừa)

    4.3. [Trả lời các câu hỏi Bài 3](#43-trả-lời-các-câu-hỏi-bài-3)

5. [Bài 4: Phân tích ACF và PACF](#5-bài-4-phân-tích-acf-và-pacf)

    5.1. [Chốt bậc sai phân và biểu đồ ACF – PACF](#51-chốt-bậc-sai-phân-và-biểu-đồ-acf--pacf)

    5.2. [Trả lời các câu hỏi Bài 4](#52-trả-lời-các-câu-hỏi-bài-4)

6. [Bài 5: Thiết lập ARIMA – Dự đoán – Đánh giá](#6-bài-5-thiết-lập-arima--dự-đoán--đánh-giá)

    6.1. [Chia tập Train/Test (80/20) và kiểm chứng ứng viên trên tập Train](#61-chia-tập-traintest-8020-và-kiểm-chứng-ứng-viên-trên-tập-train)

    6.2. [Thiết lập, khớp mô hình ARIMA và so sánh AIC/BIC](#62-thiết-lập-khớp-mô-hình-arima-và-so-sánh-aicbic)

    6.3. [Chẩn đoán phần dư (Residual Diagnostics)](#63-chẩn-đoán-phần-dư-residual-diagnostics)

    6.4. [Dự đoán trên tập Test và đánh giá MAE, RMSE, MAPE](#64-dự-đoán-trên-tập-test-và-đánh-giá-mae-rmse-mape)

    6.5. [Trả lời 9 câu hỏi Bài 5](#65-trả-lời-9-câu-hỏi-bài-5)

7. [Bài 6 (Nâng cao): Mô hình SARIMA và so sánh với ARIMA](#7-bài-6-nâng-cao-mô-hình-sarima-và-so-sánh-với-arima)

    7.1. [Chia tập Train/Test (80/20) và nhận diện mùa vụ trên tập Train](#71-chia-tập-traintest-8020-và-nhận-diện-mùa-vụ-trên-tập-train)

    7.2. [Kiểm định ADF và sai phân thường kết hợp sai phân mùa vụ](#72-kiểm-định-adf-và-sai-phân-thường-kết-hợp-sai-phân-mùa-vụ)

    7.3. [Phân tích ACF/PACF và thiết lập tham số SARIMA](#73-phân-tích-acfpacf-và-thiết-lập-tham-số-sarima)

    7.4. [Khớp mô hình SARIMA và chẩn đoán phần dư](#74-khớp-mô-hình-sarima-và-chẩn-đoán-phần-dư)

    7.5. [Dự báo 29 tháng và so sánh hiệu năng SARIMA với ARIMA](#75-dự-báo-29-tháng-và-so-sánh-hiệu-năng-sarima-với-arima)

8. [Kết luận tổng hợp](#8-kết-luận-tổng-hợp)

    8.1. [Tổng kết quy trình chọn tham số và so sánh ARIMA – SARIMA](#81-tổng-kết-quy-trình-chọn-tham-số-và-so-sánh-arima--sarima)

    8.2. [Lưu ý kỹ thuật khi triển khai thực tế](#82-lưu-ý-kỹ-thuật-khi-triển-khai-thực-tế)

## 1. Mục tiêu và mô tả hai tập dữ liệu

Lab 2 sử dụng hai tập dữ liệu chuỗi thời gian đơn biến theo tháng, đều mang đặc trưng rõ rệt về xu hướng tăng dài hạn và chu kỳ mùa vụ 12 tháng:

| Tiêu chí | Dataset 1 — Monthly Retail Sales (`a10.csv`) | Dataset 2 — AirPassengers (`AirPassengers.csv`) |
|---|---|---|
| **Phạm vi sử dụng** | Bài 1 – Bài 5 (EDA, ADF, sai phân, ACF/PACF, ARIMA) | Bài 6 nâng cao (SARIMA và so sánh với baseline ARIMA) |
| **Nguồn dữ liệu** | [a10.csv (selva86/datasets)](https://raw.githubusercontent.com/selva86/datasets/master/a10.csv) | Bản gốc Lab 1 (`src/lab/lab_1/data/raw/AirPassengers.csv`, nguồn chuẩn [airline-passengers.csv](https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv)) |
| **Số quan sát** | `204` tháng liên tục (17 năm) | `144` tháng liên tục (12 năm) |
| **Khoảng thời gian** | `1991-07-01` → `2008-06-01` | `1949-01-01` → `1960-12-01` |
| **Tần suất & chu kỳ mùa vụ** | Hàng tháng (`MS`), `s = 12` | Hàng tháng (`MS`), `s = 12` |
| **Chất lượng dữ liệu** | `0` giá trị khuyết (`NaN`), `0` mốc trùng lặp | `0` giá trị khuyết (`NaN`), `0` mốc trùng lặp |
| **Chia Train / Test (80/20)** | Bài 5: `163` train (`1991-07` → `2005-01`) / `41` test (`2005-02` → `2008-06`) | Bài 6: chia ngay từ đầu — `115` train (`1949-01` → `1958-07`) / `29` test (`1958-08` → `1960-12`) |

Toàn bộ cấu hình tham số dùng chung (`alpha = 0.05`, `test_ratio = 0.2`, `s = 12`, `nlags = 40`, `random_seed = 42`) được quản lý tập trung tại [config.yaml](../../config/config.yaml) và thực thi qua 6 notebook từ [01_eda_dataset1.ipynb](../../notebook/01_eda_dataset1.ipynb) đến [06_sarima_advanced.ipynb](../../notebook/06_sarima_advanced.ipynb).

## 2. Bài 1: Khám phá dữ liệu (EDA)

Phân tích khám phá trên toàn bộ `204` quan sát của Dataset 1 (`a10.csv`), kết quả chi tiết lưu tại [exercise_1_eda/REPORT.md](../exercise_1_eda/REPORT.md) và [exercise_1_eda/summary.json](../exercise_1_eda/summary.json).

### 2.1. Nạp dữ liệu, chuẩn hóa trục thời gian và thống kê mô tả

Dữ liệu được nạp theo cơ chế ưu tiên bản lưu cục bộ, chuyển cột `date` thành `DatetimeIndex` với tần suất cố định đầu mỗi tháng (`MS`), kiểm tra tính tăng dần và không trùng mốc thời gian. Toàn bộ 204 quan sát hợp lệ (`float64`, cột `value`, không có `NaN`):

| Chỉ tiêu | Số quan sát | Trung bình | Độ lệch chuẩn | Nhỏ nhất | Tứ phân vị 25% | Trung vị (50%) | Tứ phân vị 75% | Lớn nhất |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`value` (Dataset 1)** | 204 | 10.6944 | 5.9570 | 2.8145 | 5.8441 | 9.3193 | 14.2900 | 29.6654 |

### 2.2. Trực quan hóa chuỗi thời gian, thống kê trượt và profile mùa vụ

![Đồ thị chuỗi thời gian gốc Dataset 1](../exercise_1_eda/01_original_series.png)

![Trung bình trượt và độ lệch chuẩn trượt cửa sổ 12 tháng](../exercise_1_eda/02_rolling_statistics.png)

![Profile trung bình theo tháng của Dataset 1](../exercise_1_eda/03_monthly_profile.png)

Bảng tổng hợp các đặc trưng định lượng rút ra từ EDA trên toàn chuỗi 204 tháng:

| Chỉ số EDA | Giá trị thực đo | Nhận định |
|---|---:|---|
| Trung bình 12 tháng đầu (`1991-07` → `1992-06`) | `3.4945` | Mức nền khởi đầu thấp |
| Trung bình 12 tháng cuối (`2007-07` → `2008-06`) | `23.1710` | Tăng gấp `~6.63` lần so với năm đầu → xu hướng tăng rất mạnh |
| Rolling std `w = 12` (đầu hợp lệ → cuối chuỗi) | `0.6300` → `2.9587` | Độ phân tán tăng `~4.70` lần → phương sai không hằng định |
| Tự tương quan `ACF(1)` / `ACF(12)` | `0.9289` / `0.9829` | Phụ thuộc tháng liền kề và cùng kỳ năm trước cực mạnh |
| Đỉnh trung bình theo tháng (Tháng 1 / Tháng 12) | `14.1715` / `12.7316` | Nhu cầu tăng vọt vào giai đoạn chuyển giao cuối năm – đầu năm |
| Đáy trung bình theo tháng (Tháng 2) | `8.6128` | Giảm mạnh ngay sau đỉnh Tháng 1; tỷ lệ đỉnh/đáy đạt `1.6454` |

### 2.3. Trả lời các câu hỏi Bài 1

1. **Chuỗi có xu hướng không?** **Có, xu hướng tăng rất rõ rệt.** Trung bình 12 tháng đầu chỉ đạt `3.4945` nhưng tăng lên `23.1710` ở 12 tháng cuối (gấp `~6.63` lần), được xác nhận trực quan qua đường rolling mean cửa sổ 12 tháng đi lên liên tục.
2. **Có dấu hiệu mùa vụ không?** **Có, mùa vụ chu kỳ 12 tháng rõ nét.** Doanh số đạt đỉnh đều đặn vào **Tháng 1** (`14.1715`) và **Tháng 12** (`12.7316`), rồi chạm đáy vào **Tháng 2** (`8.6128`, tỷ lệ đỉnh/đáy `1.6454`), đồng thời hệ số tự tương quan tại độ trễ 12 đạt `ACF(12) = 0.9829`.
3. **Chuỗi có khả năng dừng không?** **Không (đánh giá sơ bộ từ EDA).** Cả trung bình trượt lẫn độ lệch chuẩn trượt (`0.6300` → `2.9587`) đều tăng mạnh theo thời gian và `ACF(1) = 0.9289`, vi phạm điều kiện trung bình và phương sai không đổi của chuỗi dừng. Kết luận thống kê chính thức được kiểm chứng bằng kiểm định ADF ở Bài 2.

## 3. Bài 2: Kiểm định ADF trên chuỗi gốc

Kiểm định Augmented Dickey–Fuller (ADF) được chạy trên toàn bộ `204` quan sát gốc của Dataset 1 với tham số chuẩn từ cấu hình (`alpha = 0.05`, `regression = "c"`, `autolag = "AIC"`). Chi tiết lưu tại [exercise_2_adf_original/REPORT.md](../exercise_2_adf_original/REPORT.md) và [exercise_2_adf_original/summary.json](../exercise_2_adf_original/summary.json).

### 3.1. Kết quả kiểm định ADF chuỗi gốc Dataset 1

| Chỉ số kiểm định ADF (`d = 0`) | Giá trị thực đo | Diễn giải |
|---|---:|---|
| **ADF Statistic** | **`3.145186`** | Dương và lớn hơn mọi ngưỡng tới hạn → ủng hộ giả thuyết có nghiệm đơn vị |
| **p-value** | **`1.000000`** | Lớn hơn rất nhiều so với mức ý nghĩa `α = 0.05` → không bác bỏ $H_0$ |
| `used_lag` / `n_obs_adf` | `15` / `188` | Độ trễ tối ưu theo AIC là 15; số quan sát hiệu lực là $204 - 15 - 1 = 188$ |
| Ngưỡng tới hạn **1% / 5% / 10%** | `-3.4656` / `-2.8770` / `-2.5750` | `3.1452` lớn hơn cả ba ngưỡng tới hạn |
| **Kết luận** | **Không dừng** | `is_stationary = False` |

### 3.2. Trả lời các câu hỏi Bài 2

1. **$H_0$ của ADF là gì?** Giả thuyết gốc $H_0$ phát biểu rằng **chuỗi có nghiệm đơn vị (unit root), tức là chuỗi không dừng**; giả thuyết đối $H_1$ là chuỗi dừng. Ta chỉ bác bỏ $H_0$ khi `p-value <= 0.05` (hoặc `ADF statistic` nhỏ hơn giá trị tới hạn mức 5%).
2. **p-value cho biết điều gì?** `p-value` là xác suất thu được giá trị thống kê kiểm định cực đoan ít nhất bằng giá trị quan sát **trong điều kiện giả thuyết $H_0$ đúng** — nó đo mức độ bằng chứng chống lại $H_0$ (không phải xác suất $H_0$ đúng). Với `p-value = 1.000000 > 0.05`, không có bất kỳ bằng chứng thống kê nào để bác bỏ giả thuyết chuỗi có nghiệm đơn vị.
3. **Chuỗi có dừng không?** **Không dừng.** `ADF statistic = 3.145186` lớn hơn cả ba ngưỡng tới hạn 1%/5%/10% và `p-value = 1.000000`, khớp hoàn toàn với nhận định trực quan ở Bài 1. Chuỗi cần được lấy sai phân ở Bài 3 trước khi xác định bậc ARIMA.

## 4. Bài 3: Sai phân và kiểm định lại

Áp dụng sai phân bậc 1 trên toàn bộ `204` quan sát Dataset 1 (còn `203` quan sát), kết hợp đối chiếu với bậc 2, kiểm định bổ trợ KPSS và chẩn đoán phần dư hồi quy ADF. Chi tiết lưu tại [exercise_3_differencing/REPORT.md](../exercise_3_differencing/REPORT.md) và [exercise_3_differencing/summary.json](../exercise_3_differencing/summary.json).

### 4.1. Sai phân bậc 1, đồ thị chuỗi sau sai phân và kiểm định ADF/KPSS

![Chuỗi Dataset 1 sau sai phân bậc 1](../exercise_3_differencing/01_first_difference.png)

![So sánh chuỗi gốc, sai phân bậc 1 và sai phân bậc 2 trên cùng thang đo](../exercise_3_differencing/03_differenced_comparison.png)

Sau sai phân bậc 1 ($\Delta Y_t = Y_t - Y_{t-1}$), xu hướng tăng dài hạn đã bị loại bỏ và chuỗi dao động quanh mức 0, tuy nhiên biên độ dao động vẫn lớn dần về cuối chuỗi do cấu trúc mùa vụ 12 tháng chưa bị khử. Bảng tổng hợp kết quả kiểm định ADF (mốc `regression = "c"`, `autolag = "AIC"`) và KPSS (`regression = "c"`, `nlags = "auto"`, ngưỡng 5% là `0.463`):

| Bậc sai phân `d` | Số quan sát | Độ lệch chuẩn (`std`) | `ACF(1)` | `ACF(12)` | ADF Statistic | ADF p-value | KPSS Statistic (ngưỡng 5%: `0.463`) | Dấu hiệu sai phân thừa |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `0` (gốc) | 204 | `5.9570` | `+0.9206` | `+0.7803` | `+3.1452` | `1.0000` | `2.0131` (bác bỏ dừng) | Không |
| **`1`** | 203 | **`2.2421`** | **`-0.3651`** | `+0.7569` | **`-2.4952`** | **`0.1167`** | **`0.1341`** (`p > 0.10`, không bác bỏ dừng) | **Không** |
| `2` | 202 | `3.7053` | `-0.6346` | `+0.7459` | `-10.2923` | `3.54 × 10⁻¹⁸` | `0.1627` (`p > 0.10`, không bác bỏ dừng) | **Có** |

### 4.2. Độ nhạy kiểm định và dấu hiệu sai phân thừa

![ACF phần dư của hồi quy ADF ở các bậc sai phân](../exercise_3_differencing/02_adf_residual_acf.png)

Kết quả kiểm định sâu hơn ở Bài 3 cho thấy ba điểm đáng lưu ý:
- **Độ nhạy của ADF ở `d = 1`**: Với `autolag = "AIC"` hoặc `"BIC"`, `p-value = 0.1167 > 0.05` (chưa bác bỏ $H_0$); tuy nhiên tại lag cố định `12` thì `p-value = 0.000108 < 0.05` (bác bỏ $H_0$), còn tại lag cố định `24` là `0.3252`. Trong khi đó, kiểm định bổ trợ **KPSS ở `d = 1` đạt `0.1341 < 0.463` (`p > 0.10`)**, ủng hộ trạng thái dừng quanh mức trung bình.
- **Phần dư hồi quy ADF còn tự tương quan mùa vụ**: Do chuỗi gốc có mùa vụ 12 tháng rất mạnh (`ACF(12) ≈ +0.75` ở cả `d = 1` và `d = 2`), phần dư hồi quy ADF ở cả hai bậc đều còn tự tương quan tại lag 12 (`-0.207` ở `d = 1`, `-0.235` ở `d = 2`), làm giảm độ tin cậy nếu chỉ nhìn đơn lẻ vào một giá trị p-value ADF.
- **Dấu hiệu sai phân thừa rõ rệt ở `d = 2`**: Trên cùng 202 quan sát chung, khi nâng từ `d = 1` lên `d = 2`, độ lệch chuẩn nhảy vọt từ `2.2474` lên `3.7053` và `ACF(1)` tụt sâu xuống `-0.6346 < -0.5` — hai chỉ báo kinh điển của hiện tượng **overdifferencing** (sai phân thừa), trong khi tự tương quan mùa vụ tại lag 12 hầu như không đổi (`+0.7459`).

### 4.3. Trả lời các câu hỏi Bài 3

1. **Sau sai phân, chuỗi đã dừng chưa?**
   - **Nếu xét đơn lẻ ADF mốc (`autolag = "AIC"`) ở `d = 1`**: chưa bác bỏ được $H_0$ (`ADF = -2.4952`, `p-value = 0.1167 > 0.05`), phải đến `d = 2` mới cho `p-value = 3.54 × 10⁻¹⁸`.
   - **Tuy nhiên, khi đánh giá tổng hợp cùng KPSS và kiểm tra sai phân thừa**: KPSS tại `d = 1` không bác bỏ tính dừng (`0.1341 < 0.463`), còn `d = 2` xuất hiện dấu hiệu sai phân thừa rất rõ (`ACF(1) = -0.6346 < -0.5`, `std` tăng từ `2.247` lên `3.705`). Nguyên nhân khiến ADF ở `d = 1` nhạy với cách chọn lag là do thành phần mùa vụ 12 tháng chưa bị loại bỏ bởi sai phân thường.
2. **Giá trị `d` trong ARIMA là bao nhiêu?**
   - Bài 3 bàn giao trạng thái `inconclusive` với hai ứng viên `d ∈ {1, 2}` và **ưu tiên kiểm tra `d = 1` trước** để tránh sai phân thừa. Sang Bài 4 và Bài 5, khi đối chiếu trực tiếp `d = 1` với `d = 2` qua KPSS, độ lệch chuẩn và ACF/PACF (cả trên toàn chuỗi lẫn riêng tập train), bậc sai phân được chốt là **`d = 1`**.

## 5. Bài 4: Phân tích ACF và PACF

Bài 4 đối chiếu hai ứng viên `d ∈ {1, 2}` nhận từ Bài 3, chốt `d = 1` và đọc cấu trúc tự tương quan trên `203` quan sát sau sai phân bậc 1 (`nlags = 40`, ngưỡng tin cậy 95% là $\pm \frac{1.96}{\sqrt{203}} = \pm 0.1376$). Chi tiết lưu tại [exercise_4_acf_pacf/REPORT.md](../exercise_4_acf_pacf/REPORT.md) và [exercise_4_acf_pacf/summary.json](../exercise_4_acf_pacf/summary.json).

### 5.1. Chốt bậc sai phân và biểu đồ ACF – PACF

![Biểu đồ ACF và PACF của chuỗi Dataset 1 sau sai phân bậc 1](../exercise_4_acf_pacf/01_acf_pacf.png)

Bảng tổng hợp các độ trễ nổi bật trên chuỗi sai phân bậc 1 (`d = 1`, ngưỡng 95%: `±0.1376`):

| Độ trễ (Lag) | ACF | PACF | Vượt ngưỡng 95% (`±0.1376`) | Nhận diện |
|---:|---:|---:|---|---|
| **1** | `-0.3651` | `-0.3651` | ACF, PACF | Đỉnh âm rõ nhất ở cả hai đồ thị |
| **2** | `+0.0060` | `-0.1470` | PACF | ACF cắt cụt về gần 0 ngay sau lag 1 |
| **3** | `-0.1033` | `-0.1822` | PACF | PACF dao động âm nhẹ quanh ngưỡng |
| **4** | `-0.0170` | `-0.1564` | PACF | PACF vượt nhẹ ngưỡng rồi tắt từ lag 5 |
| **5** | `+0.0311` | `-0.0740` | Không | Cả hai nằm gọn trong vùng tin cậy |
| **12** | `+0.7569` | `+0.4332` | ACF, PACF | Đỉnh mùa vụ chu kỳ 1 năm còn nguyên vẹn |
| **24** | `+0.6152` | `+0.0453` | ACF | Đỉnh mùa vụ chu kỳ 2 năm |
| **36** | `+0.5395` | `+0.0729` | ACF | Đỉnh mùa vụ chu kỳ 3 năm |

Để kiểm chứng bàn giao từ Bài 3, ACF/PACF của bậc `d = 2` cũng được tính song song ([02_acf_pacf_d2.png](../exercise_4_acf_pacf/02_acf_pacf_d2.png)): ở `d = 2`, lag cắt cụt phình lên (`ACF = 2`, `PACF = 7`) cùng `ACF(1) = -0.6346` (sai phân thừa) trong khi đỉnh mùa vụ `ACF(12) = +0.7459` không hề giảm. Điều này củng cố quyết định giữ **`d = 1`**.

![Đối chiếu ACF và PACF của chuỗi sau sai phân bậc 2](../exercise_4_acf_pacf/02_acf_pacf_d2.png)

### 5.2. Trả lời các câu hỏi Bài 4

1. **ACF cắt cụt ở lag nào?** **Lag 1.** `ACF(1) = -0.3651` vượt rõ ngưỡng `±0.1376`, trong khi `ACF(2) = +0.0060` lập tức rơi vào trong khoảng tin cậy → gợi ý `q = 1`.
2. **PACF cắt cụt ở lag nào?** **Lag 4 theo quy tắc đếm liên tiếp** (các lag 1–4 đều vượt ngưỡng `±0.1376`, lag 5 rơi vào trong ngưỡng). Tuy nhiên, biên độ ở lag 2–4 (`-0.1470`, `-0.1822`, `-0.1564`) chỉ vượt nhẹ ngưỡng và mang dáng suy giảm dần (tail off) hơn là cắt cụt đột ngột của một quá trình AR thuần túy.
3. **Gợi ý mô hình `ARIMA(p, d, q)`?** Mô hình đọc trực tiếp từ mẫu hình ACF cắt tại lag 1 và PACF giảm dần là **`ARIMA(0, 1, 1)`**; tập ứng viên đề xuất bàn giao sang Bài 5 để đối chiếu AIC/BIC gồm **`ARIMA(0, 1, 1)`**, **`ARIMA(1, 1, 1)`**, **`ARIMA(2, 1, 1)`** và **`ARIMA(4, 1, 1)`**. Lưu ý rằng các đỉnh rất lớn tại lag 12, 24, 36 báo trước mô hình ARIMA không mùa vụ sẽ khó xử lý hết cấu trúc chu kỳ năm.

## 6. Bài 5: Thiết lập ARIMA – Dự đoán – Đánh giá

Bài 5 thực thi quy trình huấn luyện, chẩn đoán và đánh giá ngoài mẫu đúng nguyên tắc chuỗi thời gian (không shuffle, kiểm chứng lại bậc mô hình chỉ trên tập train để tránh data leakage). Chi tiết lưu tại [exercise_5_arima/REPORT.md](../exercise_5_arima/REPORT.md) và [exercise_5_arima/summary.json](../exercise_5_arima/summary.json).

### 6.1. Chia tập Train/Test (80/20) và kiểm chứng ứng viên trên tập Train

Toàn bộ `204` quan sát được chia tuần tự theo thời gian thành `163` tháng train (`79.90%`, `1991-07-01` → `2005-01-01`) và `41` tháng test (`20.10%`, `2005-02-01` → `2008-06-01`). Kiểm định sai phân và ACF/PACF được chạy lại **chỉ trên tập train**:

- Kiểm định `d = 1` trên train: `KPSS = 0.2847 < 0.463`, `ACF(1) = -0.3191`, `std = 1.5951` (không sai phân thừa); trong khi `d = 2` cho `ACF(1) = -0.5915 < -0.5` và `std = 2.5948` → khẳng định **`d = 1`** trên tập train.
- Trên chuỗi train sai phân bậc 1 (`n = 162`, ngưỡng 95% là `±0.1540`), **ACF cắt cụt ở lag 1** (`-0.3191`, lag 2 là `-0.0792`) và **PACF cắt cụt ở lag 2** (`-0.3191`, `-0.2015`, lag 3 là `-0.1261`), khớp trực tiếp với hai mô hình ứng viên **`ARIMA(1, 1, 1)`** và **`ARIMA(2, 1, 1)`**.

![ACF và PACF của riêng tập train sau sai phân bậc 1](../exercise_5_arima/00_train_acf_pacf.png)

### 6.2. Thiết lập, khớp mô hình ARIMA và so sánh AIC/BIC

Hai mô hình được khớp bằng `statsmodels.tsa.arima.model.ARIMA` trực tiếp trên chuỗi gốc `train` (cùng `d = 1`, nên so sánh trực tiếp được AIC/BIC):

| Mô hình | `(p, d, q)` | AIC | BIC | Hội tụ (`converged`) | `trend` | Cảnh báo |
|---|---|---:|---:|---|---|---:|
| **`ARIMA(1,1,1)`** | `(1, 1, 1)` | **`582.4674`** | **`591.7301`** | `True` | `n` | `0` |
| `ARIMA(2,1,1)` | `(2, 1, 1)` | `584.4601` | `596.8105` | `True` | `n` | `0` |

**Mô hình được chọn trên tập train:** **`ARIMA(1, 1, 1)`** có cả AIC (`582.4674`) lẫn BIC (`591.7301`) thấp hơn và gọn hơn (trong `ARIMA(2,1,1)`, hệ số `ar.L2 = 0.0075` gần như bằng 0 nên thêm bậc AR không cải thiện độ phù hợp). Các tham số ước lượng của `ARIMA(1, 1, 1)` là `ar.L1 = 0.3322`, `ma.L1 = -0.8059`, `sigma2 = 2.0487`.

### 6.3. Chẩn đoán phần dư (Residual Diagnostics)

Phần dư trên tập train được chẩn đoán sau khi loại bỏ quan sát khởi tạo đầu tiên (`skip_first = d = 1`, vì `resid[0] = 3.5266 == train[0]`, còn `n = 162` phần dư hiệu lực):

![Chẩn đoán phần dư của mô hình ARIMA(1,1,1)](../exercise_5_arima/01_residual_diagnostics.png)

| Mô hình | `n_obs` | Mean (`p_value` mean=0) | Std | Ljung–Box lag 10 (`Q` / `p`) | Ljung–Box lag 20 (`Q` / `p`) | Resid `ACF(12)` / `ACF(24)` | White Noise |
|---|---:|---|---:|---|---|---|---|
| **`ARIMA(1,1,1)`** | 162 | `0.2983` (`0.0076`) | `1.4045` | `9.9423` / `0.2691` | `144.1567` / `1.01 × 10⁻²¹` | `0.8400` / `0.6925` | **Không** |
| `ARIMA(2,1,1)` | 162 | `0.2980` (`0.0077`) | `1.4045` | `9.9676` / `0.1904` | `144.0927` / `3.49 × 10⁻²²` | `0.8402` / `0.6928` | **Không** |

Mặc dù tự tương quan ngắn hạn trong 10 lag đầu đã được xử lý (`ACF(1) = -0.0478`, Ljung–Box lag 10 cho `p = 0.2691 ≥ 0.05`), phần dư vẫn còn tự tương quan mùa vụ rất mạnh tại lag 12 (`0.8400`) và lag 24 (`0.6925`), khiến Ljung–Box lag 20 bác bỏ mạnh giả thuyết nhiễu trắng (`p = 1.01 × 10⁻²¹`). Ngoài ra, trung bình phần dư hơi lệch dương (`0.2983`, `p = 0.0076`) do mặc định `trend = "n"` không có drift khi `d = 1`.

### 6.4. Dự đoán trên tập Test và đánh giá MAE, RMSE, MAPE

Dự báo một lần 41 bước cho toàn bộ giai đoạn test (`2005-02-01` → `2008-06-01`) từ mô hình `ARIMA(1, 1, 1)`:

![So sánh Train, Test thực tế và Forecast của ARIMA(1,1,1)](../exercise_5_arima/02_train_test_forecast.png)

| Chỉ số đánh giá (`ARIMA(1,1,1)` trên 41 tháng test) | Giá trị thực đo | Ý nghĩa |
|---|---:|---|
| **MAE** | **`3.6667`** | Sai số tuyệt đối trung bình (cùng đơn vị chuỗi gốc) |
| **RMSE** | **`4.6243`** | Căn trung bình bình phương sai số; lớn hơn MAE rõ rệt (`RMSE / MAE = 1.2611`) |
| **MAPE** | **`18.0387%`** | Sai số phần trăm tuyệt đối trung bình |

Top 5 thời điểm có sai lệch tuyệt đối lớn nhất ([forecast_vs_actual.csv](../exercise_5_arima/forecast_vs_actual.csv)):

| Thời điểm | Thực tế (`actual`) | Dự báo (`forecast`) | Sai số (`actual - forecast`) | `|error|` | Sai số phần trăm (`%`) |
|---|---:|---:|---:|---:|---:|
| `2008-01-01` | `29.6654` | `17.5387` | `+12.1266` | `12.1266` | `40.88%` |
| `2007-01-01` | `28.0384` | `17.5387` | `+10.4996` | `10.4996` | `37.45%` |
| `2007-12-01` | `25.8061` | `17.5387` | `+8.2673` | `8.2673` | `32.04%` |
| `2007-11-01` | `25.2500` | `17.5387` | `+7.7113` | `7.7113` | `30.54%` |
| `2005-02-01` | `12.1546` | `18.6152` | `-6.4607` | `6.4607` | `53.15%` |

### 6.5. Trả lời 9 câu hỏi Bài 5

1. **Vì sao không được shuffle dữ liệu chuỗi thời gian? Test set dùng để làm gì?**
   - Chuỗi thời gian có quan hệ phụ thuộc tuần tự ($Y_t$ phụ thuộc quá khứ và chu kỳ mùa vụ 12 tháng); shuffle sẽ phá hủy hoàn toàn cấu trúc tự tương quan và gây **data leakage** (dùng tương lai để dự báo quá khứ).
   - **Test set** (`41` tháng cuối: `2005-02` → `2008-06`) được cách ly hoàn toàn khỏi bước chọn bậc và ước lượng tham số, dùng để đo lường khách quan sai số dự báo ngoài mẫu.
2. **Ý nghĩa của `p, d, q` đã chọn?**
   - Với **`ARIMA(1, 1, 1)`**: `p = 1` (tự hồi quy bậc 1, `ar.L1 = 0.3322`) nắm bắt ảnh hưởng từ biến động của tháng liền trước; `d = 1` (sai phân bậc 1) loại bỏ xu hướng tăng để đưa tập train về trạng thái dừng; `q = 1` (trung bình trượt bậc 1, `ma.L1 = -0.8059`) hiệu chỉnh dự báo theo sai số của bước ngay trước đó.
3. **Mô hình có hội tụ không?**
   - **Có.** Cả `ARIMA(1, 1, 1)` lẫn `ARIMA(2, 1, 1)` đều hội tụ sạch (`converged = True`, `0` cảnh báo).
4. **Residuals có phải white noise không?**
   - **Không.** Phần dư của `ARIMA(1, 1, 1)` có trung bình lệch dương (`0.2983`, `p = 0.0076`) và đặc biệt còn tự tương quan mùa vụ cực mạnh tại lag 12 (`0.8400`) và lag 24 (`0.6925`), khiến kiểm định Ljung–Box ở lag 20 bác bỏ hoàn toàn giả thuyết white noise (`Q = 144.1567`, `p = 1.01 × 10⁻²¹ << 0.05`).
5. **Nếu residuals còn tự tương quan → điều chỉnh gì?**
   - Vì tự tương quan tập trung ở các bội số của chu kỳ 12 tháng, cần chuyển sang mô hình **SARIMA$(p,d,q)(P,D,Q)_{12}$** (bổ sung sai phân mùa vụ $D = 1, s = 12$ và các tham số mùa vụ $P, Q$), đồng thời cân nhắc biến đổi `log` để ổn định phương sai đang phình to theo thời gian và xem xét thành phần drift.
6. **Dự đoán có bám sát xu hướng không?**
   - **Không.** Do `d = 1` với `trend = "n"` (không drift) và thiếu thành phần mùa vụ, đường dự báo giảm nhẹ từ `18.6152` (2005-02) rồi phẳng ngang tại **`17.5387`** suốt giai đoạn test, không bám theo đà tăng tiếp tục (trung bình test `19.5119`, đỉnh `29.6654`) cũng như nhịp lên–xuống hằng năm.
7. **Sai lệch lớn nhất xảy ra ở đâu?**
   - **Theo giá trị tuyệt đối**: tại **`2008-01-01`** (đỉnh mùa vụ Tháng 1 cuối chuỗi), thực tế `29.6654` so với dự báo `17.5387`, sai lệch **`+12.1266`** (`40.88%`), tiếp theo là `2007-01-01` (`+10.4996`) và `2007-12-01` (`+8.2673`).
   - **Theo phần trăm**: tại **`2005-02-01`** (đáy mùa vụ Tháng 2 đầu tập test), thực tế `12.1546` so với dự báo `18.6152`, sai lệch `-6.4607` (**`53.15%`**).
8. **Chỉ số nào nhạy với outlier nhất?**
   - **RMSE** nhạy với outlier và sai lệch lớn nhất vì bình phương từng sai số $(y_t - \hat{y}_t)^2$ trước khi lấy trung bình rồi khai căn. Những đỉnh sai lệch lớn ở Tháng 1/2008 và Tháng 1/2007 đẩy `RMSE = 4.6243` cao hơn hẳn `MAE = 3.6667` (`RMSE / MAE = 1.2611`).
9. **RMSE lớn hay nhỏ nói lên điều gì?**
   - RMSE đo độ lớn trung bình có trọng số bậc hai của sai số theo đúng đơn vị chuỗi gốc. **RMSE nhỏ** cho thấy dự báo sát thực tế và ít có sai lệch đột biến; **RMSE lớn** (và chênh rõ so với MAE) báo hiệu mô hình bỏ sót cấu trúc quan trọng hoặc lệch mạnh tại các điểm cực trị. Mức `RMSE = 4.6243` (tương đương `~23.7%` trung bình tập test) cho thấy ARIMA không mùa vụ chưa phù hợp cho chuỗi có mùa vụ mạnh như Dataset 1.

## 7. Bài 6 (Nâng cao): Mô hình SARIMA và so sánh với ARIMA

Bài nâng cao tái sử dụng tập dữ liệu **AirPassengers (`144` quan sát, `1949-01` → `1960-12`, `s = 12`)** từ Lab 1. Khác với trình tự khám phá toàn chuỗi ở Bài 1–4, ở Bài 6 dữ liệu được **chia Train/Test (80/20) ngay từ đầu** và toàn bộ quá trình phân tích mùa vụ, kiểm định ADF, sai phân và ACF/PACF chỉ thực hiện trên tập `train` để đảm bảo đánh giá ngoài mẫu công bằng. Chi tiết lưu tại [exercise_6_sarima_advanced/REPORT.md](../exercise_6_sarima_advanced/REPORT.md) và [exercise_6_sarima_advanced/summary.json](../exercise_6_sarima_advanced/summary.json).

### 7.1. Chia tập Train/Test (80/20) và nhận diện mùa vụ trên tập Train

Chuỗi `144` tháng được chia tuần tự không shuffle thành **`115` tháng train (`1949-01-01` → `1958-07-01`)** và **`29` tháng test (`1958-08-01` → `1960-12-01`)**:

![Phân chia Train (115 tháng) và Test (29 tháng) trên chuỗi AirPassengers](../exercise_6_sarima_advanced/01_train_test_series.png)

![Phân rã STL trên riêng tập Train với chu kỳ 12 tháng](../exercise_6_sarima_advanced/02_stl_decomposition_train.png)

Quan sát biểu đồ chuỗi train và phân rã STL (`period = 12`) chỉ trên 115 tháng train cho thấy: chuỗi có xu hướng tăng liên tục theo thời gian kèm nhịp mùa vụ chu kỳ 12 tháng cực kỳ rõ nét (đỉnh mùa hè Tháng 7–8, đáy Tháng 11 và Tháng 2) với biên độ dao động mở rộng dần qua các năm.

### 7.2. Kiểm định ADF và sai phân thường kết hợp sai phân mùa vụ

Kiểm định ADF (`alpha = 0.05`, `regression = "c"`, `autolag = "AIC"`) được thực hiện qua 3 trạng thái trên tập `train`: chuỗi gốc, sau sai phân thường (`d = 1`), và sau sai phân thường kết hợp sai phân mùa vụ (`d = 1, D = 1, s = 12`):

| Trạng thái chuỗi (`train`) | Số điểm | ADF Statistic | p-value | `used_lag` | Ngưỡng 1% / 5% / 10% | Kết luận |
|---|---:|---:|---:|---:|---|---|
| Chuỗi gốc (`original_train`) | 115 | `-0.3569` | `0.9171` | 13 | `-3.4968` / `-2.8906` / `-2.5823` | **Không dừng** |
| Sai phân thường (`d = 1`) | 114 | `-2.5396` | `0.1061` | 13 | `-3.4975` / `-2.8909` / `-2.5824` | **Không dừng** |
| **Sai phân thường + mùa vụ (`d = 1, D = 1, s = 12`)** | 102 | **`-12.1763`** | **`1.38 × 10⁻²²`** | 0 | `-3.4968` / `-2.8906` / `-2.5823` | **Dừng** |

![Chuỗi Train sau sai phân thường (d=1) và sai phân kết hợp mùa vụ (d=1, D=1, s=12)](../exercise_6_sarima_advanced/03_differenced_series_train.png)

Kết quả khẳng định: chuỗi gốc không dừng (`p = 0.9171`), chỉ dùng sai phân thường `d = 1` vẫn chưa đủ để dừng (`p = 0.1061 > 0.05`), nhưng khi kết hợp thêm sai phân mùa vụ `D = 1, s = 12`, chuỗi đạt tính dừng rất mạnh (`ADF = -12.1763`, `p = 1.38 × 10⁻²²`). Từ đó xác lập bộ bậc sai phân **`d = 1, D = 1, s = 12`**.

### 7.3. Phân tích ACF/PACF và thiết lập tham số SARIMA

Biểu đồ ACF và PACF được vẽ trên chuỗi `train` đã sai phân (`d = 1, D = 1, s = 12`, `n = 102`, `nlags = 40`, ngưỡng tin cậy 95% là `±0.1941`):

![Biểu đồ ACF và PACF của tập Train sau sai phân d=1, D=1, s=12](../exercise_6_sarima_advanced/04_acf_pacf_train_diff.png)

Từ đồ thị ACF và PACF sau sai phân:
- **Chọn bậc không mùa vụ `(p, d, q) = (1, 1, 1)`**: Ngay sau đỉnh (spike) có ý nghĩa tại **lag 1** (`ACF(1) = -0.2030`, `PACF(1) = -0.2030`, đều vượt ngưỡng `±0.1941`), các đỉnh ở những độ trễ tiếp theo bị triệt tiêu rõ rệt về trong dải tin cậy. Một vài độ trễ đơn lẻ ở vùng xa vượt nhẹ ngưỡng 95% (như lag 20, 23) chỉ mang tính dao động ngẫu nhiên do lấy mẫu (ở mức $\alpha = 5\%$, trên 40 lag kỳ vọng tự nhiên vẫn có khoảng 2 lag chạm ngưỡng). Do đó chọn gọn **`p = 1, q = 1`** kết hợp **`d = 1`**.
- **Chọn bậc mùa vụ `(P, D, Q, s) = (1, 1, 1, 12)`**: Với chu kỳ `s = 12` và bậc sai phân mùa vụ `D = 1` đã xác nhận bởi ADF, tại lag 12 cả ACF (`-0.1650`) và PACF (`-0.1337`) đều mang dấu âm nhẹ rồi triệt tiêu ở các bội số xa hơn (`lag 24`, `lag 36` gần bằng 0). Thiết lập thành phần mùa vụ bậc 1 đối xứng `(P = 1, D = 1, Q = 1, s = 12)` đưa tới mô hình hoàn chỉnh **`SARIMA(1, 1, 1)(1, 1, 1)[12]`**.

### 7.4. Khớp mô hình SARIMA và chẩn đoán phần dư

Mô hình `SARIMA(1, 1, 1)(1, 1, 1)[12]` được khớp trên `115` tháng train, cho kết quả hội tụ sạch (`converged = True`, `0` cảnh báo, `AIC = 758.2602`, `BIC = 771.3851`). Chẩn đoán phần dư được thực hiện sau khi bỏ 13 quan sát khởi tạo đầu tiên (`skip_first = d + s × D = 13`, còn `n = 102` phần dư hiệu lực):

![Chẩn đoán phần dư của mô hình SARIMA(1,1,1)(1,1,1)[12]](../exercise_6_sarima_advanced/05_sarima_residual_diagnostics.png)

| Tiêu chí chẩn đoán phần dư (`SARIMA(1,1,1)(1,1,1)[12]`) | Giá trị thực đo | Nhận định |
|---|---:|---|
| Số quan sát phần dư hiệu lực (`skip_first = 13`) | `102` | Đã loại bỏ giai đoạn khởi tạo sai phân |
| Trung bình (`mean`) / Độ lệch chuẩn (`std`) | `0.2955` / `9.5132` | Dao động ổn định quanh 0 |
| Ljung–Box lag 10 (`model_df = 4`) | `Q = 8.3054`, **`p = 0.2166`** | `p ≥ 0.05` → không còn tự tương quan ngắn hạn |
| Ljung–Box lag 20 (`model_df = 4`) | `Q = 19.0703`, **`p = 0.2650`** | `p ≥ 0.05` → không còn tự tương quan mùa vụ |
| **Kết luận White Noise** | **`True`** | **Phần dư đạt chuẩn nhiễu trắng** |

### 7.5. Dự báo 29 tháng và so sánh hiệu năng SARIMA với ARIMA

Để đánh giá định lượng vai trò của thành phần mùa vụ, mô hình `SARIMA(1, 1, 1)(1, 1, 1)[12]` được so sánh trực tiếp với baseline **`ARIMA(1, 1, 1)`** trên cùng `115` tháng train và cùng `29` tháng test (`1958-08` → `1960-12`):

![So sánh đường dự báo 29 tháng giữa SARIMA(1,1,1)(1,1,1)[12] và ARIMA(1,1,1)](../exercise_6_sarima_advanced/06_model_comparison_forecast.png)

| Mô hình | MAE | RMSE | MAPE (%) | AIC (train) | BIC (train) | Hội tụ |
|---|---:|---:|---:|---:|---:|---|
| **`SARIMA(1,1,1)(1,1,1)[12]`** | **`23.5525`** | **`30.1389`** | **`5.0520%`** | `758.2602` | `771.3851` | `True` |
| `ARIMA(1,1,1)` (baseline) | `85.2542` | `97.4996` | `21.2913%` | `1058.2456` | `1066.4542` | `True` |
| **Mức cải thiện của SARIMA** | **Giảm 72.37%** | **Giảm 69.09%** | **Giảm 16.24 điểm %** | *(không so trực tiếp)* | *(không so trực tiếp)* | — |

> Lưu ý phương pháp luận: Không so sánh trực tiếp AIC/BIC giữa `SARIMA(1,1,1)(1,1,1)[12]` và `ARIMA(1,1,1)` vì hai mô hình khác bậc sai phân mùa vụ (`D = 1` so với `D = 0`, dẫn đến hàm hợp lý tính trên hai chuỗi biến đổi khác nhau). Việc so sánh chất lượng dự báo được quyết định dựa trên sai số ngoài mẫu trên tập test (`MAE`, `RMSE`, `MAPE`).

**Nhận xét so sánh hiệu năng:**
- **`ARIMA(1, 1, 1)` (baseline)** chỉ tạo ra đường dự báo gần như đi ngang sau vài bước đầu và bỏ lỡ hoàn toàn nhịp tăng – giảm theo mùa hàng năm, dẫn tới sai số rất lớn (`MAE = 85.25`, `RMSE = 97.50`, `MAPE = 21.29%`).
- **`SARIMA(1, 1, 1)(1, 1, 1)[12]`** bám rất sát cả xu hướng tăng dài hạn lẫn các đỉnh mùa hè và đáy mùa đông xuyên suốt 29 tháng test, giảm **`MAE` xuống 72.4%**, **`RMSE` xuống 69.1%**, đưa **`MAPE` xuống chỉ còn `5.05%`**, đồng thời thỏa mãn kiểm định phần dư white noise.

## 8. Kết luận tổng hợp

### 8.1. Tổng kết quy trình chọn tham số và so sánh ARIMA – SARIMA

Qua toàn bộ 6 bài thực hành trên hai tập dữ liệu tháng có xu hướng và mùa vụ mạnh, quy trình chuẩn để xây dựng mô hình dự báo chuỗi thời gian được đúc kết như sau:

| Bước trong quy trình | Nguyên tắc thực hiện | Kết quả kiểm chứng trong Lab 2 |
|---|---|---|
| **1. Chọn bậc sai phân `d` và `D`** | Kết hợp trực quan EDA, kiểm định ADF, đối chiếu KPSS và kiểm tra dấu hiệu sai phân thừa (`std` tăng, `ACF(1) < -0.5`). | Dataset 1: chọn `d = 1` (tránh sai phân thừa ở `d = 2`). Dataset 2: kết hợp `d = 1` và `D = 1, s = 12` đưa `p-value` ADF từ `0.9171` xuống `1.38 × 10⁻²²`. |
| **2. Chọn `(p, q)` và `(P, Q)`** | Đọc ACF (gợi ý `q, Q`) và PACF (gợi ý `p, P`) trên chuỗi **đã dừng**, ưu tiên mô hình gọn và kiểm chứng bằng AIC/BIC (khi cùng bậc sai phân). | Dataset 1 (train): chốt `ARIMA(1,1,1)` thay vì `ARIMA(2,1,1)`. Dataset 2 (train): spike cắt rõ sau lag 1 → chốt `SARIMA(1,1,1)(1,1,1)[12]`. |
| **3. Chẩn đoán phần dư** | Kiểm tra mean ≈ 0 và Ljung–Box ở cả lag ngắn hạn (`10`) lẫn lag dài hơn (`20`, bao phủ chu kỳ `12`). | `ARIMA(1,1,1)` trên Dataset 1 thất bại (`ACF(12) = 0.84`, `p = 1.01 × 10⁻²¹`), trong khi `SARIMA(1,1,1)(1,1,1)[12]` trên Dataset 2 đạt **white noise** (`p = 0.2166` và `0.2650`). |
| **4. Đánh giá ngoài mẫu** | Chia Train/Test theo thứ tự thời gian (không shuffle) và đối chiếu đồng bộ `MAE`, `RMSE`, `MAPE`. | Trên `AirPassengers`, **SARIMA vượt trội hoàn toàn ARIMA** (`RMSE`: `30.14` vs `97.50`; `MAE`: `23.55` vs `85.25`; `MAPE`: `5.05%` vs `21.29%`). |

### 8.2. Lưu ý kỹ thuật khi triển khai thực tế

- **Ngăn ngừa rò rỉ dữ liệu (Data Leakage)**: Luôn chia Train/Test theo trục thời gian ngay từ đầu (như cách làm ở Bài 5 và Bài 6) và chỉ thực hiện kiểm định ADF, sai phân, ACF/PACF cũng như lựa chọn siêu tham số trên tập `train`.
- **Không dùng ARIMA thuần cho dữ liệu có mùa vụ rõ**: Cả Bài 5 (Dataset 1) lẫn baseline Bài 6 (Dataset 2) đều chứng minh ARIMA không mùa vụ hội tụ về đường phẳng khi dự báo nhiều bước và để sót tự tương quan rất lớn tại bội số của chu kỳ `s = 12`. Cần sử dụng **SARIMA** khi dữ liệu có tính mùa vụ.
- **Ổn định phương sai khi mở rộng mô hình**: Cả `a10.csv` và `AirPassengers` đều có biên độ dao động mùa vụ phình to dần theo xu hướng (cấu trúc nhân tính); trong các cải tiến tiếp theo, có thể kết hợp biến đổi `log(y)` trước khi khớp SARIMA để làm đồng nhất phương sai phần dư hơn nữa.
- **Nguyên tắc so sánh AIC/BIC**: Chỉ dùng AIC/BIC để xếp hạng các mô hình có **cùng bậc sai phân `(d, D)`**; khi so sánh các mô hình khác bậc sai phân (như ARIMA vs SARIMA), cần dựa trên sai số dự báo ngoài mẫu (`MAE`, `RMSE`, `MAPE`) trên cùng tập kiểm tra.
