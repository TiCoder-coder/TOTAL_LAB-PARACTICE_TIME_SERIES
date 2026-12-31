# LAB1-EX2 — Kế hoạch làm lại Bài 2 trên bản refactor

- **Motivation/Background**: Commit `58107a8` trên `lab1.v1` đã đưa vào các module dùng chung, nên bản Bài 2 viết trước đó (commit `084266c`, chỉ ở máy) không còn dùng được.
- **Purpose**: Chốt phần dùng lại, phần viết mới và phần sửa file chung trước khi code.
- **Overview Pipeline**: Đọc commit refactor, chạy test của nó làm mốc (15 test qua), chạy thử hàm ACF mới, rồi lập kế hoạch này.
- **Detailed Plan**: §1 Dùng lại; §2 Viết mới; §3 Sửa file chung; §4 Kiểm chứng; §5 Giả định và rủi ro; §6 Duyệt và nhật ký.
- **References**: [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD), [config.yaml](../../../../src/lab/lab_1/config/config.yaml), [rule_code.md](<../../../rule_for_human&AI/rule_code/rule_code.md>), NumPy, statsmodels.
- **Created**: 2026-12-11T10:18:38+07:00
- **Last Updated**: 2026-12-11T10:23:37+07:00

[STATUS: COMPLETED]

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

---

## 1. Dùng lại, không sửa

| Cần gì | Dùng |
|---|---|
| Đọc cấu hình | [config_loader.py](../../../../src/lab/lab_1/src/config_loader/__init__.py) |
| Dữ liệu AirPassengers | `load_or_prepare_dataset` trong [data_loader.py](../../../../src/lab/lab_1/src/data_loader/__init__.py) |
| ACF và ngưỡng 95% cho cả hai chuỗi | `compute_acf_pacf_table` trong [autocorrelation.py](../../../../src/lab/lab_1/src/autocorrelation/__init__.py) |
| Lưu hình, bảng, JSON | [artifact_io.py](../../../../src/lab/lab_1/src/artifact_io/__init__.py) |
| Cách import | Thêm `src/lab/lab_1/src` vào `sys.path`, như [01_acf_pacf.ipynb](../../../../src/lab/lab_1/notebook/01_acf_pacf.ipynb) |

---

## 2. Viết mới

Trong [src/lab/lab_1/](../../../../src/lab/lab_1/README.md):

- `src/white_noise/__init__.py`: sinh white noise, tóm tắt ACF và Ljung-Box, bảng so sánh hai chuỗi.
- `notebook/02_white_noise.ipynb`: 4 yêu cầu của đề, phần lý thuyết và 5 dòng nhận xét.
- `results/exercise_2_white_noise/`: 3 PNG, `white_noise_acf.csv`, `summary.json`, `REPORT.md`.
- Test: `src/__tests__/test_white_noise.py`, `notebook/__tests__/test_02_white_noise_smoke.py`, `__tests__/test_exercise_2_deliverables.py`.

---

## 3. Sửa file chung (cần Huy đồng ý)

| File | Sửa gì | Vì sao |
|---|---|---|
| [config.yaml](../../../../src/lab/lab_1/config/config.yaml) | Thêm `ljung_box_lags: [10, 20, 40]` vào mục `white_noise` | Tham số không được viết cứng trong code |
| [visualization.py](../../../../src/lab/lab_1/src/visualization/__init__.py) | Thêm hàm vẽ chuỗi white noise, ACF với ngưỡng ±1.96/√n và hình so sánh; không đổi hàm cũ | Hàm ACF hiện có vẽ dải tin cậy mặc định của statsmodels, khác ngưỡng đề cần |
| [src/README.md](../../../../src/lab/lab_1/src/README.md), [notebook/README.md](../../../../src/lab/lab_1/notebook/README.md) | Thêm dòng cho Bài 2 | Hai file này liệt kê module và notebook |

Không sửa: `LAB1-PLAN.MD` (để Khôi cập nhật), phần của Bài 1, `.agents/`, `main`.

---

## 4. Kiểm chứng

1. Toàn bộ test của `src/lab/lab_1` qua, gồm 15 test có sẵn.
2. Notebook chạy từ đầu bằng nbconvert, không lỗi.
3. Số mới phải khớp lần trước: white noise 1/40 lag vượt ngưỡng, ACF lag 1 = 0.0871, Ljung-Box p = 0.33, 0.14, 0.56; AirPassengers 40/40, ACF lag 1 = 0.948, lag 12 = 0.7604. Lệch thì dừng và hỏi.
4. Fetch lại trước khi commit. Commit ở máy, không push.

---

## 5. Giả định và rủi ro

| # | Nội dung |
|---:|---|
| 1 | Giữ như bản đã duyệt: N(0, 1), 1000 điểm, seed 42, 40 lag, có Ljung-Box. |
| 2 | Code mới không có comment hay docstring (Rule 034–036), dù code refactor có docstring. Không sửa code của người khác. |
| 3 | Bản refactor đã xóa CSV trong `results/`. Máy này chạy được nhờ file cache `data/raw/AirPassengers.csv` (giống hệt CSV cũ). Máy clone mới cần token Kaggle. |
| 4 | Hưng, Nhật, Tú có thể cũng thêm vào `config.yaml`, `visualization.py` và README, dễ xung đột khi merge. |

---

## 6. Duyệt và nhật ký

Huy duyệt ngày 2026-12-11, gồm các sửa đổi ở §3, và yêu cầu push `lab1.v2` sau khi làm xong.

| Mục | Nội dung |
|---|---|
| Thay đổi so với kế hoạch | Không có file ngoài §2 và §3. |
| Bằng chứng | Toàn bộ test của [lab_1](../../../../src/lab/lab_1/README.md) qua; notebook chạy từ đầu không lỗi; số liệu khớp mốc ở §4. |
| Kết quả | [REPORT.md](../../../../src/lab/lab_1/results/exercise_2_white_noise/REPORT.md) |
| Chưa kiểm tra | Chạy notebook trong VS Code; tải dữ liệu qua Kaggle trên máy chưa có file cache. |
| Quyết định | Chờ Huy review. |
