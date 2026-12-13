# Kế hoạch Lab 1 — Bài tập 1: ACF & PACF Analysis (Air Passengers)

- **Motivation/Background**: Bài tập 1 Chương 2 yêu cầu tải Air Passengers, xem trước dữ liệu, tính ACF/PACF đến 40 lags và kết luận về tự tương quan, xu hướng/mùa vụ và lag quan trọng nhất.
- **Purpose**: Kế hoạch thực hiện Bài tập 1 của Lab 1, ghi lại mục tiêu, các bước, sản phẩm bàn giao và tiêu chí nghiệm thu trước khi bắt tay làm.
- **Overview Pipeline**: Kaggle API tải dữ liệu → làm sạch bằng pandas → xem trước (head/info/plot) → statsmodels tính ACF/PACF 40 lags → kết luận có số liệu → đóng gói script, notebook đã chạy, test và báo cáo.
- **Detailed Plan**: §1 Mục tiêu · §2 Phạm vi & dữ liệu · §3 Các bước thực hiện · §4 Sản phẩm bàn giao · §5 Tiêu chí nghiệm thu · §6 Rủi ro & cách xử lý · §7 Trạng thái.
- **References**: [Kaggle dataset](https://www.kaggle.com/datasets/chirag19/air-passengers), [statsmodels ACF/PACF](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.acf.html), [`../../src/lab/lab_1`](../../../../src/lab/lab_1), [`CHƯƠNG 2`](../../../../src/lab/lab_1/README.md).
- **Created**: 2026-12-11T18:08:00+07:00
- **Last Updated**: 2026-12-11T18:08:00+07:00

[STATUS: COMPLETED]

> Ghi chú: plan này được ghi lại sau khi bài tập đã thực hiện xong (deadline 21h ngày 11/12/2026) để lưu vết kế hoạch trước xử lý.

---

## 1. Mục tiêu

1. **Tải và xem trước dữ liệu**: `head()`, `info()`, vẽ chuỗi thời gian. Tải bằng Kaggle API kèm hướng dẫn cung cấp `.env`.
2. **Tính ACF, PACF đến 40 lags** bằng `statsmodels`.
3. **Kết luận**:
   - Chuỗi có tự tương quan mạnh không?
   - Có xu hướng/mùa vụ thể hiện qua ACF/PACF không?
   - Lag nào quan trọng nhất?

## 2. Phạm vi & dữ liệu

| Mục | Giá trị |
|---|---|
| Dataset | `chirag19/air-passengers` — [Kaggle](https://www.kaggle.com/datasets/chirag19/air-passengers) |
| Nội dung | Tổng số hành khách mỗi tháng của một hãng bay Hoa Kỳ |
| Khoảng thời gian | 1949-01 → 1960-12 (144 quan sát theo tháng) |
| Cột gốc | `Month` (`YYYY-MM`), `#Passengers` (int) |
| Thư viện | `pandas`, `numpy`, `matplotlib`, `statsmodels`, `kagglehub`, `python-dotenv` |

Không nằm trong phạm vi: các Bài tập 2–6 của Lab 1 (white noise, decomposition, chất lượng dữ liệu, trực quan hóa, báo cáo tổng hợp).

## 3. Các bước thực hiện

| # | Bước | Chi tiết | Kết quả |
|---:|---|---|---|
| 1 | Cấu hình `.env` | Tạo `src/lab/lab_1/.env` chứa `KAGGLE_API_TOKEN`; hướng dẫn ghi tại [`ENV_SETUP_GUIDE.md`](../../../../docs/description&report/lab1/ENV_SETUP_GUIDE.md) | Script đọc được credential, `.env` bị `.gitignore` |
| 2 | Tải dữ liệu | `kagglehub.dataset_download("chirag19/air-passengers")` | `AirPassengers.csv` trong cache Kaggle |
| 3 | Làm sạch | Chuẩn hóa `Month` về đầu tháng (`MS`), ép kiểu số, bỏ trùng, `asfreq("MS")` | DataFrame 144 dòng, 0 missing |
| 4 | Lưu trữ | Gốc → `data/raw/`, sạch → `data/processed/`; bản sao nộp bài trong `results/` (vì `data/` bị gitignore) | Các file CSV tương ứng |
| 5 | Xem trước | In `head(5)`, `info()`, `describe()`; vẽ chuỗi theo thời gian | `01_airpassengers_timeseries.png` |
| 6 | Tính ACF/PACF | `acf(..., nlags=40)`, `pacf(..., nlags=40, method="ldb")`; ngưỡng 95% ±1.96/√n | `acf_pacf_40lags.csv`, `02_acf_pacf_40lags.png` |
| 7 | Kết luận | Định lượng: lag 1 lớn nhất, ACF giảm chậm, đỉnh tại lag 12/24/36 | `summary.json` + mục kết luận trong `REPORT.md` |
| 8 | Notebook | Thực thi lại toàn bộ quy trình trong notebook, có output + hình inline | `lab1_exercise1_acf_pacf.ipynb` |
| 9 | Kiểm chứng | Viết test đối chiếu số liệu, dữ liệu, CSV và trạng thái notebook | `test_lab1_deliverables.py` — 5 tests |

## 4. Sản phẩm bàn giao

Tất cả nằm trong [`../../../src/lab/lab_1`](../../../../src/lab/lab_1):

- Script: [`src/README.md`](../../../../src/lab/lab_1/src/README.md) (`autocorrelation.py`, `visualization.py`, `artifact_io.py`, ...)
- Notebook đã thực thi: [`01_acf_pacf.ipynb`](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb)
- Báo cáo kết quả: [`REPORT.md`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md)
- Bảng ACF/PACF: [`acf_pacf_40lags.csv`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv)
- Tóm tắt số liệu: [`summary.json`](../../../../src/lab/lab_1/results/exercise_1_acf_pacf/summary.json)
- Hình: `01_airpassengers_timeseries.png`, `02_acf_pacf_40lags.png`
- Tài liệu: [`DATA_DESCRIPTION.md`](../../../../docs/description&report/lab1/DATA_DESCRIPTION.md), [`AUDIT_REPORT.md`](../../../../docs/description&report/lab1/AUDIT_REPORT.md), [`ENV_SETUP_GUIDE.md`](../../../../docs/description&report/lab1/ENV_SETUP_GUIDE.md)
- Test: [`test_lab1_deliverables.py`](../../../../src/lab/lab_1/__tests__/test_lab1_deliverables.py)

## 5. Tiêu chí nghiệm thu

- [x] Script tải dữ liệu bằng Kaggle API, có hướng dẫn `.env`.
- [x] Có `head()`, `info()` và biểu đồ chuỗi.
- [x] ACF và PACF đủ 40 lags, không NaN/inf, PACF nằm trong \([-1, 1]\).
- [x] Kết luận trả lời đủ 3 câu hỏi, có số liệu kèm theo.
- [x] Notebook chạy không lỗi, có hình inline.
- [x] Test tự động pass toàn bộ.

Kết quả chốt (đã kiểm chứng lại): ACF(1) = PACF(1) = 0.948, ngưỡng 95% ±0.163; ACF significant 40/40 lags, PACF 6/40 lags; ACF(12) = 0.760, ACF(24) = 0.532, ACF(36) = 0.337.

## 6. Rủi ro & cách xử lý

| Rủi ro | Ảnh hưởng | Cách xử lý đã áp dụng |
|---|---|---|
| Thiếu credential Kaggle | Không tải được dữ liệu | Hướng dẫn `.env` rõ ràng; thông báo lỗi gợi ý kiểm tra token |
| Chuẩn hóa timestamp sai (dùng `ME` cho dữ liệu đầu tháng) | Toàn bộ dữ liệu thành NaN | Chuẩn hóa về `MS` và assert không NaN/inf |
| PACF mặc định (Yule–Walker) nổ số ở lag lớn | PACF(39) = 37.1, vô nghĩa | Dùng `method="ldb"` (Levinson–Durbin), assert \(|\mathrm{PACF}| \le 1\) |
| `data/` bị `.gitignore` | Mất dữ liệu khi nộp | Giữ bản sao trong `results/` |
| Token bị commit nhầm | Lộ bí mật | `.env` đặt trong Lab 1, đã bị `.gitignore`; kiểm tra không rò token |

## 7. Trạng thái

- [x] Kế hoạch được ghi nhận.
- [x] Các bước 1–9 hoàn thành.
- [x] Nghiệm thu đạt (xem [`AUDIT_REPORT.md`](../../../../docs/description&report/lab1/AUDIT_REPORT.md)).
- [ ] Commit và nộp trước deadline 21h ngày 11/12/2026.
