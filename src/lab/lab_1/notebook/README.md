# Lab 1 — Lớp trình bày bài tập (`notebook/`)

- **Motivation/Background**: Thư mục `notebook/` là lớp trình bày bài tập (*homework presentation layer*), nơi kết hợp lời gọi hàm từ tầng hạ tầng [`../src/`](../src/README.md) với bảng biểu trực quan và lập luận phân tích cho từng bài tập.
- **Purpose**: Quản lý các notebook bài tập đã thực thi của Lab 1 theo quy ước đặt tên `NN_<short_purpose>.ipynb`.
- **Overview Pipeline**: [`01_acf_pacf.ipynb`](01_acf_pacf.ipynb) đọc [`../config/config.yaml`](../config/config.yaml), gọi các module trong [`../src/`](../src/README.md) để xem trước dữ liệu (`head`, `info`, `describe`, `plot`), tính ACF/PACF 40 lags và xuất kết quả chuẩn hóa vào `../results/exercise_1_acf_pacf/`. [`02_white_noise.ipynb`](02_white_noise.ipynb) kiểm tra white noise, so sánh ACF với Air Passengers và xuất kết quả vào [`../results/exercise_2_white_noise/`](../results/exercise_2_white_noise/REPORT.md). [`03_decomposition.ipynb`](03_decomposition.ipynb) phân rã STL và Classical Decomposition trên Air Passengers và xuất kết quả vào [`../results/exercise_3_decomposition/`](../results/exercise_3_decomposition/REPORT.md).
- **Detailed Plan**: Bài tập 1 tại [`01_acf_pacf.ipynb`](01_acf_pacf.ipynb); kiểm thử smoke notebook tại [`__tests__/test_notebooks_smoke.py`](__tests__/test_notebooks_smoke.py). Bài tập 2 tại [`02_white_noise.ipynb`](02_white_noise.ipynb); smoke test tại [`__tests__/test_02_white_noise_smoke.py`](__tests__/test_02_white_noise_smoke.py). Bài tập 3 tại [`03_decomposition.ipynb`](03_decomposition.ipynb); smoke test tại [`__tests__/test_03_decomposition_smoke.py`](__tests__/test_03_decomposition_smoke.py).
- **References**: [`01_acf_pacf.ipynb`](01_acf_pacf.ipynb), [`02_white_noise.ipynb`](02_white_noise.ipynb), [`03_decomposition.ipynb`](03_decomposition.ipynb), [`../src/README.md`](../src/README.md), [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md), [`../results/exercise_3_decomposition/REPORT.md`](../results/exercise_3_decomposition/REPORT.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T18:15:00+07:00

`[STATUS: ACTIVE]`

---
