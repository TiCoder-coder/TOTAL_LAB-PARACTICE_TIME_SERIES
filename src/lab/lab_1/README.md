# Lab 1 — Khám phá đặc tính dữ liệu chuỗi thời gian

- **Motivation/Background**: Lab 1 thuộc Chương 2, gồm 6 bài tập về ACF/PACF, white noise, phân rã chuỗi, chất lượng dữ liệu, trực quan hóa và báo cáo tổng hợp trên Air Passengers.
- **Purpose**: Là trang mục lục của Lab 1 — chỉ rõ bài nào đã hoàn thành, file nào nộp, và cách chạy lại.
- **Overview Pipeline**: Mỗi bài tập gồm script trong [`src/`](src/), notebook đã thực thi trong [`notebook/`](notebook/), kết quả trong [`results/`](results/) và kiểm chứng trong [`__tests__/`](__tests__/).
- **Detailed Plan**: Bài 1 — ACF/PACF 40 lags (hoàn thành, xem dưới); Bài 2–6 — chưa làm trong phạm vi nhiệm vụ này.
- **References**: [statsmodels](https://www.statsmodels.org/), [Kaggle — Air Passengers](https://www.kaggle.com/datasets/chirag19/air-passengers).
- **Created**: 2026-12-10T21:50:00+07:00
- **Last Updated**: 2026-12-10T22:31:00+07:00

[STATUS: ACTIVE]

---

## Bài tập 1: Tính và phân tích ACF/PACF — Tuấn (deadline 21h, 11/12/2026)

- Script tải dữ liệu bằng Kaggle API: [`src/exercise_1_acf_pacf.py`](src/exercise_1_acf_pacf.py)
- Hướng dẫn cấp `.env` (Kaggle): [`docs/huong_dan_cap_env.md`](docs/huong_dan_cap_env.md)
- Notebook đã thực thi: [`notebook/lab1_exercise1_acf_pacf.ipynb`](notebook/lab1_exercise1_acf_pacf.ipynb)
- Kết luận + số liệu: [`results/exercise_1_acf_pacf/REPORT.md`](results/exercise_1_acf_pacf/REPORT.md)
- Bảng ACF/PACF 40 lags: [`results/exercise_1_acf_pacf/acf_pacf_40lags.csv`](results/exercise_1_acf_pacf/acf_pacf_40lags.csv)

Docs Lab 1 (`docs/`):

- Mô tả dữ liệu: [`docs/data.md`](docs/data.md)
- Audit code: [`docs/audit_code.md`](docs/audit_code.md)
- Hướng dẫn cấp `.env`: [`docs/huong_dan_cap_env.md`](docs/huong_dan_cap_env.md)

Chạy lại:

```powershell
pip install -r src/lab/lab_1/requirements.txt
python src/lab/lab_1/src/exercise_1_acf_pacf.py
python -m pytest src/lab/lab_1/__tests__/test_exercise_1_acf_pacf.py -q
```
