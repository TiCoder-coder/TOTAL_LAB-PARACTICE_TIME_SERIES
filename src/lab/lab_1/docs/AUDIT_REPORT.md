# AUDIT_REPORT — BÁO CÁO KIỂM ĐỊNH KIẾN TRÚC & SỐ LIỆU BÀI TẬP 1 (LAB 1)

- **Motivation/Background**: Sau khi refactor Bài tập 1 từ script đơn khối sang kiến trúc phân tầng (`config/` + `src/` hạ tầng tái sử dụng + `notebook/01_acf_pacf.ipynb` trình bày bài tập + kiểm thử 4 tầng), cần kiểm định toàn bộ yêu cầu đề bài, tính chính xác số liệu và tính toàn vẹn của artifact.
- **Purpose**: Lưu vết bằng chứng đối chiếu yêu cầu đề bài, danh mục artifact sau refactor, kết quả tái tính toán độc lập và kết quả chạy bộ kiểm thử tự động 4 tầng.
- **Overview Pipeline**: Kiểm tra cấu hình [`../config/config.yaml`](../config/config.yaml) → kiểm chứng 5 module trong [`../src/`](../src/README.md) → thực thi [`../notebook/01_acf_pacf.ipynb`](../notebook/01_acf_pacf.ipynb) → chạy `pytest` trên cả 4 tầng `__tests__/` → đối chiếu khớp tuyệt đối với [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md).
- **Detailed Plan**: §1 Đối chiếu yêu cầu đề bài & kế hoạch refactor; §2 Danh mục artifact chuẩn hóa; §3 Kiểm chứng số liệu định lượng; §4 Kiểm chứng bộ test 4 tầng; §5 Ghi chú kỹ thuật.
- **References**: [`../config/config.yaml`](../config/config.yaml), [`../src/autocorrelation.py`](../src/autocorrelation.py), [`../notebook/01_acf_pacf.ipynb`](../notebook/01_acf_pacf.ipynb), [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-11T01:52:19+07:00

`[STATUS: COMPLETED]`

---

## 1. ĐỐI CHIẾU YÊU CẦU ĐỀ BÀI & TIÊU CHÍ REFACTOR

| # | Hạng mục kiểm tra | Trạng thái | Bằng chứng xác thực |
|---:|---|---|---|
| 1 | Tải dữ liệu bằng Kaggle API (cơ chế cache-first) + hướng dẫn `.env` | `[PASS]` | [`../src/data_loader.py`](../src/data_loader.py), [`ENV_SETUP_GUIDE.md`](ENV_SETUP_GUIDE.md) |
| 2 | Cấu hình tham số tập trung, không hardcode trong code/notebook | `[PASS]` | [`../config/config.yaml`](../config/config.yaml), [`../src/config_loader.py`](../src/config_loader.py) |
| 3 | Tách `src/` thành thư viện hạ tầng tái sử dụng (không để script bài tập đơn khối) | `[PASS]` | 5 module đơn nhiệm trong [`../src/`](../src/README.md) |
| 4 | Notebook mỏng trình bày bài tập (`head`, `info`, `describe`, `plot`, ACF/PACF 40 lags, kết luận) | `[PASS]` | [`../notebook/01_acf_pacf.ipynb`](../notebook/01_acf_pacf.ipynb) |
| 5 | Tính ACF và PACF đến đúng 40 lags (`method="ldb"`) | `[PASS]` | [`../results/exercise_1_acf_pacf/acf_pacf_40lags.csv`](../results/exercise_1_acf_pacf/acf_pacf_40lags.csv) (41 dòng, lag 0–40) |
| 6 | Trả lời đủ 3 câu hỏi kết luận định lượng | `[PASS]` | Mục 3 trong [`../notebook/01_acf_pacf.ipynb`](../notebook/01_acf_pacf.ipynb) và [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md) |
| 7 | Không nhân bản CSV dữ liệu trong `results/`; giữ nguyên `REPORT.md` | `[PASS]` | Dữ liệu chỉ lưu tại `data/raw/` và `data/processed/`; `REPORT.md` giữ nguyên SHA-256 gốc |

## 2. DANH MỤC ARTIFACT SAU REFACTOR

| Thành phần | Đường dẫn |
|---|---|
| Cấu hình trung tâm | [`../config/config.yaml`](../config/config.yaml) |
| Hạ tầng cấu hình & dữ liệu | [`../src/config_loader.py`](../src/config_loader.py), [`../src/data_loader.py`](../src/data_loader.py) |
| Hạ tầng tính toán & trực quan hóa | [`../src/autocorrelation.py`](../src/autocorrelation.py), [`../src/visualization.py`](../src/visualization.py), [`../src/artifact_io.py`](../src/artifact_io.py) |
| Notebook trình bày Bài tập 1 | [`../notebook/01_acf_pacf.ipynb`](../notebook/01_acf_pacf.ipynb) |
| Biểu đồ xuất chuẩn hóa | [`../results/exercise_1_acf_pacf/01_airpassengers_timeseries.png`](../results/exercise_1_acf_pacf/01_airpassengers_timeseries.png), [`../results/exercise_1_acf_pacf/02_acf_pacf_40lags.png`](../results/exercise_1_acf_pacf/02_acf_pacf_40lags.png) |
| Bảng số liệu & JSON tổng hợp | [`../results/exercise_1_acf_pacf/acf_pacf_40lags.csv`](../results/exercise_1_acf_pacf/acf_pacf_40lags.csv), [`../results/exercise_1_acf_pacf/summary.json`](../results/exercise_1_acf_pacf/summary.json) |
| Báo cáo kết luận gốc (giữ nguyên) | [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md) |

## 3. SỐ LIỆU ĐỊNH LƯỢNG ĐÃ KIỂM CHỨNG

Tái tính toán từ chuỗi sạch `AirPassengers_clean.csv` (`n = 144`, ngưỡng tin cậy 95% `±1.96 / sqrt(144) = ±0.1633`):

| Chỉ số | Giá trị kiểm chứng | Khớp `summary.json` & `REPORT.md` |
|---|---:|---|
| `ACF(1)` | `0.9480` | `[PASS]` |
| `PACF(1)` | `0.9480` | `[PASS]` |
| `ACF(12)` | `0.7604` | `[PASS]` |
| `PACF(12)` | `-0.1354` | `[PASS]` |
| `PACF(13)` | `-0.5397` | `[PASS]` |
| `ACF(24)` | `0.5322` | `[PASS]` |
| `ACF(36)` | `0.3370` | `[PASS]` |
| `ACF(40)` | `0.1722` | `[PASS]` |
| Số lag ACF vượt ngưỡng 95% | `40 / 40` | `[PASS]` |
| Số lag PACF vượt ngưỡng 95% | `6 / 40` (`1, 2, 9, 10, 11, 13`) | `[PASS]` |
| Đỉnh cục bộ mùa vụ trên ACF | `Lag 12, 24, 36` đều lớn hơn hai lag lân cận | `[PASS]` |

## 4. HỆ THỐNG KIỂM THỬ TỰ ĐỘNG 4 TẦNG

- Tầng cấu hình: [`../config/__tests__/test_config.py`](../config/__tests__/test_config.py)
- Tầng module hạ tầng `src/`: [`../src/__tests__/`](../src/__tests__/README.md)
- Tầng thực thi notebook: [`../notebook/__tests__/test_notebooks_smoke.py`](../notebook/__tests__/test_notebooks_smoke.py)
- Tầng bàn giao tích hợp Lab 1: [`../__tests__/test_lab1_deliverables.py`](../__tests__/test_lab1_deliverables.py)

Chạy toàn bộ kiểm thử của Lab 1 từ thư mục gốc repository:

```bash
pytest src/lab/lab_1 -q
```

## 5. GHI CHÚ KỸ THUẬT

- **Lý do dùng `method="ldb"` cho PACF**: Phương pháp Yule–Walker mặc định của `statsmodels` bị suy biến số học ở độ trễ lớn trên chuỗi ngắn có xu hướng mạnh (`PACF(39) = 37.1`, vi phạm miền giá trị `[-1, 1]`). Phương pháp Levinson–Durbin (`ldb`) giữ toàn bộ hệ số ổn định trong `[-1, 1]` và được bảo vệ bằng điều kiện kiểm tra trong [`../src/autocorrelation.py`](../src/autocorrelation.py).
- **Bảo mật thông tin xác thực**: `src/lab/lab_1/.env` bị `.gitignore` chặn; repository chỉ lưu mẫu [`../.env.example`](../.env.example).
