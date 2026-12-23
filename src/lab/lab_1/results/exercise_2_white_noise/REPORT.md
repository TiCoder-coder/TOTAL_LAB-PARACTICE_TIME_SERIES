# LAB1-EX2: Kết quả kiểm tra White Noise

- **Motivation/Background**: Bài 2 của Lab 1 cần số liệu và nhận xét để Bài 6 tổng hợp.
- **Purpose**: Báo cáo ACF của 1000 điểm white noise và so sánh với chuỗi AirPassengers.
- **Overview Pipeline**: Notebook [02_white_noise.ipynb](../../notebook/02_white_noise.ipynb) gọi các module trong [src/](../../src/README.md) (ACF dùng chung với Bài 1 qua [autocorrelation.py](../../src/autocorrelation/__init__.py)) và xuất hình, bảng, `summary.json` vào thư mục này.
- **Detailed Plan**: §1 Số liệu; §2 Hình; §3 Năm dòng mô tả sự khác nhau; §4 Cách chạy lại.
- **References**: NumPy, statsmodels, matplotlib, [config.yaml](../../config/config.yaml), [RESULTS_REPORTING.md](../../../../../.agents/rules/RESULTS_REPORTING.md).
- **Created**: 2026-12-11T10:23:37+07:00
- **Last Updated**: 2026-12-11T10:23:37+07:00

[STATUS: COMPLETED]

---

## 1. Số liệu

> **5W1H: ACF của white noise và AirPassengers**
> - **What**: ACF từ lag 1 đến 40 của white noise Gaussian N(0, 1) (1000 điểm) và AirPassengers (144 tháng, 1949-01 đến 1960-12, chuỗi gốc).
> - **Why**: kiểm tra chuỗi nào còn cấu trúc tự tương quan để dự báo.
> - **When**: đo ngày 2026-12-11, seed 42; không có model hay checkpoint.
> - **Where**: [summary.json](summary.json), [white_noise_acf.csv](white_noise_acf.csv); chạy trên CPU của máy Mac.
> - **Who**: Huy Diep, cho nhóm lab và giảng viên.
> - **How**: `compute_acf_pacf_table` (statsmodels, làm tròn 4 chữ số); ngưỡng 95% là ±1.96/√n theo độ dài từng chuỗi; Ljung-Box đến lag 10, 20, 40.

| Chỉ số | White noise | AirPassengers | Ý nghĩa |
|---|---:|---:|---|
| Số điểm | 1000 | 144 | Độ dài chuỗi |
| Ngưỡng 95% (±) | 0.062 | 0.163 | ACF vượt ngưỡng được coi là khác 0 |
| Số lag vượt ngưỡng (trên 40) | 1 | 40 | White noise kỳ vọng khoảng 2 lag vượt do ngẫu nhiên |
| ACF lag 1 | 0.087 | 0.948 | Tương quan với giá trị liền trước |
| ACF lag 12 | -0.007 | 0.760 | Tương quan với cùng tháng năm trước |
| Ljung-Box p (lag 40) | 0.560 | < 0.001 | p dưới 0.05: bác bỏ giả thuyết không có tự tương quan |

Trung bình của chuỗi white noise là -0.029 và độ lệch chuẩn 0.989, gần với 0 và 1. Kết quả phù hợp với white noise: 39/40 lag nằm trong ngưỡng, Ljung-Box p = 0.33, 0.14, 0.56. Lag 1 (+0.087) vượt ngưỡng, mức này nằm trong số lag vượt ngẫu nhiên được kỳ vọng.

---

## 2. Hình

![Chuỗi white noise và phân bố giá trị](01_white_noise_series.png)

![ACF của white noise với ngưỡng 95%](02_white_noise_acf_95ci.png)

![So sánh ACF của white noise và AirPassengers](03_acf_comparison_wn_vs_airpassengers.png)

---

## 3. Năm dòng mô tả sự khác nhau

1. ACF của white noise nằm sát 0 (trị tuyệt đối lớn nhất 0.087), còn ACF của AirPassengers rất cao: 0.948 ở lag 1 và 0.760 ở lag 12.
2. White noise chỉ có 1/40 lag vượt ngưỡng ±0.062; AirPassengers có 40/40 lag vượt ngưỡng ±0.163 (ngưỡng rộng hơn vì chuỗi chỉ có 144 điểm).
3. ACF của AirPassengers giảm chậm, đến lag 40 vẫn còn 0.172, dấu hiệu của chuỗi có xu hướng và không dừng; ACF của white noise gần 0 ngay từ những lag đầu.
4. ACF của AirPassengers tạo đỉnh ở lag 12, 24, 36, ứng với mùa vụ 12 tháng; ACF của white noise dao động ngẫu nhiên quanh 0, không thấy chu kỳ.
5. Với white noise, giá trị quá khứ không giúp dự báo tương lai; AirPassengers có xu hướng và mùa vụ mà mô hình dự báo như SARIMA có thể khai thác.

---

## 4. Cách chạy lại

Chạy từ thư mục gốc repo:

```bash
pip install -r src/lab/lab_1/requirements.txt pytest nbconvert ipykernel
python -m pytest src/lab/lab_1 -q
python -m nbconvert --to notebook --execute --inplace src/lab/lab_1/notebook/02_white_noise.ipynb
```

AirPassengers được đọc qua [data_loader.py](../../src/data_loader/__init__.py): dùng file `data/raw/AirPassengers.csv` nếu đã có, nếu chưa thì tải từ Kaggle. Máy chưa có file này cần cấu hình token theo [ENV_SETUP_GUIDE.md](../../../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md).
