# Lab 1 — Bài tập 1: Tính và phân tích ACF/PACF

- **Motivation/Background**: Bài 1 Chương 2 yêu cầu tải Air Passengers, xem trước dữ liệu, tính ACF/PACF đến 40 lags và kết luận về tự tương quan, xu hướng/mùa vụ, lag quan trọng nhất.
- **Purpose**: Cung cấp script tải dữ liệu bằng Kaggle API kèm hướng dẫn `.env`, notebook đã thực thi và báo cáo kết luận có số liệu kiểm chứng.
- **Overview Pipeline**: Kaggle API (`kagglehub`) tải `AirPassengers.csv` (lưu `data/raw/`) → pandas làm sạch theo tháng (lưu `data/processed/`) → vẽ chuỗi → `statsmodels` tính ACF/PACF 40 lags → lưu bảng/hình/`summary.json`, kèm bản sao nộp bài trong `results/` → notebook thực thi lại toàn bộ.
- **Detailed Plan**: §0 Cách chạy · §1 Xem trước dữ liệu · §2 ACF/PACF 40 lags · §3 Kết luận · §4 Lưu ý phương pháp.
- **References**: [Kaggle dataset](https://www.kaggle.com/datasets/chirag19/air-passengers), [statsmodels](https://www.statsmodels.org/), [`../../src/README.md`](../../src/README.md), [`../../src/autocorrelation/__init__.py`](../../src/autocorrelation/__init__.py), [`../../notebook/01_acf_pacf.ipynb`](../../notebook/01_acf_pacf.ipynb), [`ENV_SETUP_GUIDE.md`](../../../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md).
- **Created**: 2026-12-10T21:45:00+07:00
- **Last Updated**: 2026-12-23T21:14:00+07:00

[STATUS: COMPLETED]

---

## 0. Cách chạy

```powershell
pip install -r src/lab/lab_1/requirements.txt
# Tạo .env theo hướng dẫn trong docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md (KAGGLE_API_TOKEN)
# rồi đặt tại src/lab/lab_1/.env (dùng riêng cho Lab 1)
python -m nbconvert --to notebook --execute --inplace src/lab/lab_1/notebook/01_acf_pacf.ipynb
```

Notebook nộp bài: [`../../notebook/01_acf_pacf.ipynb`](../../notebook/01_acf_pacf.ipynb) (đã thực thi, có output + hình inline).

## 1. Xem trước dữ liệu

- Dataset: tổng số hành khách mỗi tháng của một hãng bay Hoa Kỳ, 1949-01 → 1960-12, `n = 144`, không thiếu giá trị.
- `head()`: 112, 118, 132, 129, 121 (1949-01 → 1949-05).
- `describe()`: mean 280.30, std 119.97, min 104, median 265.5, max 622.
- Hình chuỗi thời gian: [`01_airpassengers_timeseries.png`](01_airpassengers_timeseries.png) — chuỗi tăng đều và có chu kỳ năm lặp lại.

## 2. ACF/PACF đến 40 lags

Bảng đầy đủ: [`acf_pacf_40lags.csv`](acf_pacf_40lags.csv). Hình: [`02_acf_pacf_40lags.png`](02_acf_pacf_40lags.png). Số liệu tóm tắt: [`summary.json`](summary.json).

Ngưỡng tin cậy 95% xấp xỉ cho white noise: ±1.96/√144 = **±0.163**.

| Lag | ACF | PACF (`ldb`) |
|---:|---:|---:|
| 1 | 0.9480 | 0.9480 |
| 2 | 0.8756 | −0.2294 |
| 3 | 0.8067 | 0.0381 |
| 9 | 0.6709 | 0.2325 |
| 12 | 0.7604 | −0.1354 |
| 13 | 0.7127 | −0.5397 |
| 24 | 0.5322 | 0.0480 |
| 36 | 0.3370 | 0.0462 |
| 40 | 0.1722 | −0.0883 |

- ACF có ý nghĩa ở ngưỡng 95%: **40/40 lags**.
- PACF có ý nghĩa ở ngưỡng 95%: **6/40 lags** (lag 1, 2, 9, 10, 11, 13).

## 3. Kết luận

### Chuỗi có tự tương quan mạnh không? — Có, rất mạnh

ACF(1) = PACF(1) = 0.948, vượt xa ngưỡng ±0.163. Toàn bộ 40 lags của ACF đều nằm ngoài khoảng tin cậy → chuỗi **không phải white noise**, giá trị hiện tại phụ thuộc mạnh vào quá khứ.

### Có xu hướng / mùa vụ qua ACF/PACF không? — Có cả hai

- **Xu hướng tăng**: ACF giảm rất chậm (ACF(12)=0.760, ACF(24)=0.532, ACF(36)=0.337, ACF(40)=0.172 vẫn chưa về 0). Đây là dấu hiệu kinh điển của chuỗi không dừng có trend; biểu đồ chuỗi cũng tăng từ ~112 lên 622 trong 1949–1960.
- **Mùa vụ chu kỳ 12 tháng**: ACF giảm tới đáy quanh lag 8 (0.656) rồi bật lên đỉnh cục bộ tại lag 12 (0.760), và lặp lại đỉnh tại lag 24 (0.532), lag 36 (0.337) — đúng các bội của 12, khớp dữ liệu theo tháng.

### Lag nào quan trọng nhất? — Lag 1 và Lag 13

- **Lag 1** là độ trễ quan trọng nhất (`ACF(1) = 0.9480`, `PACF(1) = 0.9480`), thể hiện quán tính trực tiếp mạnh nhất từ tháng liền trước lên tháng hiện tại.
- **Lag 13** là độ trễ quan trọng nổi bật kế tiếp: trên PACF, sau khi loại bỏ ảnh hưởng bắc cầu của các tháng trung gian, `PACF(13) = -0.5397` đạt biên độ tuyệt đối lớn thứ hai toàn chuỗi (`|-0.5397| > 0.1633`), phản ánh tác động điều chỉnh trực tiếp mạnh ngay sau mốc chu kỳ 1 năm (`Lag 12`), đồng thời `ACF(13) = 0.7127` vẫn duy trì mức tương quan tổng hợp cao.

## 4. Lưu ý phương pháp

PACF mặc định Yule-Walker của statsmodels nổ tung với chuỗi này (PACF(39) = 37.1, vô nghĩa vì PACF phải nằm trong [−1, 1]). Module [`autocorrelation.py`](../../src/autocorrelation/__init__.py) và notebook dùng `method="ldb"` (Levinson–Durbin) cho kết quả ổn định, có assert kiểm tra `|PACF| ≤ 1`. Script cũng assert không có NaN/inf trước khi kết luận.
