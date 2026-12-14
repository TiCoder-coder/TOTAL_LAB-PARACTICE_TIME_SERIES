# LAB1-EX3: Kết quả Phân rã chuỗi thời gian (Decomposition)

- **Motivation/Background**: Bài tập 3 của Lab 1 yêu cầu tách chuỗi thời gian theo tháng `AirPassengers` thành 4 thành phần (`Observed`, `Trend`, `Seasonal`, `Residual`) bằng STL và Classical Decomposition để đánh giá xu hướng, độ mạnh mùa vụ và kiểm chứng phần dư phục vụ tổng hợp ở Bài 6.
- **Purpose**: Báo cáo các chỉ số định lượng, biểu đồ 4 thành phần, chẩn đoán phần dư và kết luận cho 3 câu hỏi nghiên cứu của Bài tập 3.
- **Overview Pipeline**: Notebook [03_decomposition.ipynb](../../notebook/03_decomposition.ipynb) nạp dữ liệu qua [data_loader.py](../../src/data_loader.py), phân rã qua [decomposition.py](../../src/decomposition.py), tái sử dụng kiểm định ACF/Ljung-Box từ [autocorrelation.py](../../src/autocorrelation.py) và [white_noise.py](../../src/white_noise.py), vẽ hình qua [visualization.py](../../src/visualization.py) và xuất các artifact chuẩn hóa vào thư mục này.
- **Detailed Plan**: §1 Bảng số liệu đối chiếu (5W1H); §2 Biểu đồ phân rã & chẩn đoán phần dư; §3 Trả lời 3 câu hỏi kết luận; §4 Hướng dẫn chạy lại.
- **References**: `statsmodels`, `pandas`, `numpy`, `matplotlib`, [config.yaml](../../config/config.yaml), [RESULTS_REPORTING.md](../../../../../.agents/rules/RESULTS_REPORTING.md), [MD_CONVENTION.md](../../../../../.agents/rules/MD_CONVENTION.md).
- **Created**: 2026-12-11T18:08:00+07:00
- **Last Updated**: 2026-12-11T18:08:00+07:00

`[STATUS: COMPLETED]`

---

## 1. Số liệu đối chiếu giữa các phương pháp

> **5W1H — Phân rã chuỗi thời gian AirPassengers (LAB1-EX3)**
> - **What**: Phân rã chuỗi theo tháng `AirPassengers` (`1949-01` → `1960-12`, `144` quan sát) bằng STL (`stl_raw`, `stl_log`, `period=12`, `robust=True`) và Classical Decomposition (`multiplicative`, `period=12`, còn `132` điểm hợp lệ sau khi bỏ `12` `NaN` biên).
> - **Why**: Tách riêng xu hướng, chu kỳ mùa vụ và phần dư để đánh giá động lực cấu trúc của chuỗi và mức độ tiệm cận white noise của phần dư.
> - **When**: Đo ngày `2026-12-11` với tham số cố định trong [config.yaml](../../config/config.yaml).
> - **Where**: [summary.json](summary.json), [decomposition_components.csv](decomposition_components.csv), 3 biểu đồ PNG cùng thư mục; chạy trên CPU qua `.venv` Python 3.12.
> - **Who**: Hưng — cho nhóm thực hành Lab 1 và giảng viên hướng dẫn.
> - **How**: `statsmodels.tsa.seasonal.STL` và `seasonal_decompose`; chỉ số sức mạnh FPP3 ($F_T, F_S$); ACF 40 lags (ngưỡng 95% $\pm 1.96/\sqrt{n}$) và kiểm định Ljung-Box tại lags `[10, 20, 40]`.

| Phương pháp | Mô hình | $n$ hợp lệ | Trend Strength ($F_T$) | Seasonal Strength ($F_S$) | Lag ACF dư vượt 95% CI | Max $\|ACF\|$ phần dư | Ljung-Box $p$ (lag 10 / 20 / 40) |
|---|---|---:|---:|---:|---:|---:|---|
| **STL (chuỗi gốc)** | Additive | 144 | 0.9962 | 0.9753 | 4/40 (`1, 2, 10, 11`) | 0.2483 | 0.0030 / 0.0015 / 0.0339 |
| **STL (`log`)** | Additive (log-scale) | 144 | 0.9961 | 0.9593 | 4/40 (`1, 2, 11, 35`) | 0.3747 | 0.0003 / 0.0005 / 0.0017 |
| **Classical (`multiplicative`)** | Multiplicative | 132 | 0.9927 | 0.9337 | 15/40 (`1, 3–8, 11–13, 18–19, 23–25`) | 0.4034 | 8.63e-12 / 2.01e-18 / 3.67e-19 |

Ghi chú kỹ thuật về Classical (`multiplicative`): khi kiểm định trên $\log(\text{residual})$ thay cho `residual` gốc, kết quả gần như không đổi (`15/40` lags vượt ngưỡng, `max |ACF| = 0.3995`, `ACF(12) = 0.2872`, Ljung-Box $p < 10^{-10}$).

---

## 2. Biểu đồ phân rã 4 thành phần & Chẩn đoán Residual

![STL Decomposition trên AirPassengers](01_stl_decomposition.png)

![Classical Multiplicative Decomposition trên AirPassengers](02_classical_decomposition.png)

![Đối chiếu Residual và ACF phần dư giữa STL và Classical](03_residual_diagnostics.png)

---

## 3. Kết luận theo 3 câu hỏi đề bài

### 3.1 Xu hướng tăng hay giảm? — Tăng mạnh và bền vững

- Trên **STL (`chuỗi gốc`)**, `Trend` tăng đơn điệu ở toàn bộ **143/143 bước** (`100%`) từ `122.55` (`1949-01`) lên `500.71` (`1960-12`), tăng ròng `+378.16` (gấp `4.09x`), với **Trend Strength $F_T = 0.9962$** (`STL log`: $F_T = 0.9961$, `Trend` tăng từ `4.7985` lên `6.1925`).
- Trên **Classical (`multiplicative`)**, `Trend` tăng từ `126.79` (`1949-07`) lên `475.04` (`1960-06`, tăng `+348.25`, gấp `3.75x`, **127/131 bước** tăng), đạt **$F_T = 0.9927$**.

### 3.2 Mùa vụ mạnh hay yếu? — Rất mạnh và mang tính nhân

- **Seasonal Strength $F_S$** ở cả 3 phương pháp đều vượt `0.93` (**`0.9753` trên STL raw**, **`0.9593` trên STL log**, **`0.9337` trên Classical multiplicative**), cho thấy thành phần mùa vụ 12 tháng chi phối rất mạnh biến động nội năm.
- Đỉnh mùa vụ cố định vào **Tháng 7** (`+22.66%` so với xu hướng trên Classical, hệ số `1.2266`; Tháng 8 đứng thứ hai `+21.99%`) và đáy vào **Tháng 11** (`-19.88%`, hệ số `0.8012`; Tháng 2 thấp thứ hai `-11.64%`), tỷ số đỉnh/đáy `1.5309x`.
- Trên `STL raw`, biên độ dao động mùa vụ nội năm phình to **`5.17x`** từ `48.53` (`1949`) lên `250.86` (`1960`), khớp với độ phình `5.27x` của chuỗi gốc (`44.0` → `232.0`) và xác nhận mùa vụ mang cấu trúc **nhân (multiplicative)**.

### 3.3 Residual có giống white noise không? — Chưa hoàn toàn (STL sạch hơn Classical nhưng vẫn còn tự tương quan ngắn hạn)

- **Classical (`multiplicative`)**: Phần dư **khác xa white noise** — còn tới **15/40 lags** vượt ngưỡng 95% CI ($\pm 0.1706$), vẫn sót cấu trúc mùa vụ rõ rệt ở `ACF(12) = 0.2939`, `ACF(24) = 0.2201`, và Ljung-Box bác bỏ mạnh $H_0$ ($p < 10^{-11}$ ở cả lags 10, 20, 40) do hệ số mùa vụ cố định theo thời gian và bộ lọc MA12 đơn giản.
- **STL (`chuỗi gốc`)**: Triệt tiêu tốt thành phần mùa vụ ở phần dư (`ACF(12) = -0.0592`, `ACF(24) = 0.0812`), giảm còn **4/40 lags** vượt ngưỡng $\pm 0.1633$ (`lags 1, 2, 10, 11`), nhưng biên độ phần dư phình lớn ở cuối giai đoạn 1957–1960 (do áp mô hình cộng lên dữ liệu nhân) và Ljung-Box vẫn có $p = 0.0030, 0.0015, 0.0339 < 0.05$.
- **STL (`log`)**: Khắc phục hiệu quả phương sai phình theo thời gian (`std = 0.0265` ổn định quanh `0`) và giữ sạch mùa vụ (`ACF(12) = -0.1336`), còn **4/40 lags** vượt ngưỡng (`lags 1, 2, 11, 35`), nhưng vẫn còn **tự tương quan ngắn hạn** tại `ACF(1) = 0.3747` (Ljung-Box $p = 0.0003, 0.0005, 0.0017 < 0.05$).
- **Kết luận thực tiễn**: Phần dư của STL sạch hơn Classical rất rõ nhưng chưa đạt white noise thuần túy vì còn phụ thuộc tuyến tính ngắn hạn; khi xây dựng mô hình dự báo cho `AirPassengers` cần kết hợp biến đổi `log` (ổn định phương sai) cùng thành phần AR/MA (ví dụ SARIMA).

---

## 4. Cách chạy lại

Chạy từ thư mục gốc repository (sử dụng `.venv` cục bộ):

```powershell
.venv\Scripts\pytest.exe src/lab/lab_1 -q
.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace src/lab/lab_1/notebook/03_decomposition.ipynb
```

Dữ liệu được nạp cache-first qua [data_loader.py](../../src/data_loader.py); trên máy chưa có `data/raw/AirPassengers.csv`, xem hướng dẫn tạo `.env` tại [ENV_SETUP_GUIDE.md](../../../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md).
