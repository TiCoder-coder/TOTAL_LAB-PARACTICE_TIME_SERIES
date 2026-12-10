# Lab 1 — Lớp trình bày bài tập (`notebook/`)

- **Motivation/Background**: Thư mục `notebook/` là lớp trình bày bài tập (*homework presentation layer*), nơi kết hợp lời gọi hàm từ tầng hạ tầng [`../src/`](../src/README.md) với bảng biểu trực quan và lập luận phân tích cho từng bài tập.
- **Purpose**: Quản lý các notebook bài tập đã thực thi của Lab 1 theo quy ước đặt tên `NN_<short_purpose>.ipynb`.
- **Overview Pipeline**: [`01_acf_pacf.ipynb`](01_acf_pacf.ipynb) đọc [`../config/config.yaml`](../config/config.yaml), gọi các module trong [`../src/`](../src/README.md) để xem trước dữ liệu (`head`, `info`, `describe`, `plot`), tính ACF/PACF 40 lags và xuất kết quả chuẩn hóa vào `../results/exercise_1_acf_pacf/`.
- **Detailed Plan**: Bài tập 1 tại [`01_acf_pacf.ipynb`](01_acf_pacf.ipynb); kiểm thử smoke notebook tại [`__tests__/test_notebooks_smoke.py`](__tests__/test_notebooks_smoke.py).
- **References**: [`01_acf_pacf.ipynb`](01_acf_pacf.ipynb), [`../src/README.md`](../src/README.md), [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T01:52:19+07:00

`[STATUS: ACTIVE]`

---
