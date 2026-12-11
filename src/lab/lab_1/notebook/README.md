# Lab 1 — Lớp trình bày bài tập (`notebook/`)

- **Motivation/Background**: `notebook/` là lớp trình bày bài tập (*homework presentation layer*), nơi kết hợp lời gọi hàm từ hạ tầng [`../src/`](../src/README.md) với bảng biểu trực quan và lập luận phân tích cho từng bài.
- **Purpose**: Quản lý các notebook bài tập đã thực thi theo quy ước `NN_<short_purpose>.ipynb`.
- **Overview Pipeline**: Mỗi notebook đọc [`../config/config.yaml`](../config/config.yaml), gọi module trong `../src/`, hiển thị kết quả và xuất artifact vào `../results/exercise_N_*/`.
- **Detailed Plan**: Xem bảng notebook; smoke test tại [`__tests__/`](__tests__/README.md).
- **References**: [`../src/README.md`](../src/README.md), [`../results/exercise_1_acf_pacf/REPORT.md`](../results/exercise_1_acf_pacf/REPORT.md), [`../results/exercise_2_white_noise/REPORT.md`](../results/exercise_2_white_noise/REPORT.md), [`../results/exercise_3_decomposition/REPORT.md`](../results/exercise_3_decomposition/REPORT.md), [`../results/exercise_4_data_quality/REPORT.md`](../results/exercise_4_data_quality/REPORT.md), [`../results/exercise_5_visualization/REPORT.md`](../results/exercise_5_visualization/REPORT.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T21:50:30+07:00

---

## 1. TRÁCH NHIỆM

- Trình bày từng bài tập: header quy ước, xem trước dữ liệu, gọi hàm hạ tầng, diễn giải kết quả.
- Không định nghĩa lại logic đã có trong `src/`.
- Mỗi notebook xuất đủ artifact (PNG + CSV + `summary.json`) và kết luận 5W1H.

## 2. DANH MỤC NOTEBOOK

| Notebook | Bài tập | Nội dung chính | Artifact |
|---|---|---|---|
| [`01_acf_pacf.ipynb`](01_acf_pacf.ipynb) | Bài 1 | Xem trước dữ liệu (`head`, `info`, `describe`, `plot`), ACF/PACF 40 lags, kết luận 3 câu hỏi | `../results/exercise_1_acf_pacf/` |
| [`02_white_noise.ipynb`](02_white_noise.ipynb) | Bài 2 | Sinh white noise, Ljung-Box, đối chiếu ACF với AirPassengers | `../results/exercise_2_white_noise/` |
| [`03_decomposition.ipynb`](03_decomposition.ipynb) | Bài 3 | STL (gốc/`log`) + Classical, sức mạnh thành phần, chẩn đoán phần dư | `../results/exercise_3_decomposition/` |
| [`04_data_quality.ipynb`](04_data_quality.ipynb) | Bài 4 | Mô phỏng khuyết có seed, `isna().sum()`, Forward-fill vs Interpolation (MAE/RMSE), Rolling mean/variance/std, Rolling/Z-score/IQR outliers, anomaly có kiểm soát, before/after | `../results/exercise_4_data_quality/` |
| [`05_time_series_data_visualization.ipynb`](05_time_series_data_visualization.ipynb) | Bài 5 | Line chart toàn chuỗi, rolling mean/std `window=12`, seasonal plot theo tháng, heatmap `month × year`, kết luận xu hướng/mùa vụ/bất thường | `../results/exercise_5_visualization/` |

## 3. QUY ƯỚC

- Header notebook theo `NOTEBOOK_HEADER_CONVENTION` (5 trường + `## References`).
- Notebook phải được thực thi đầy đủ (`execution_count` khác `null`, không có cell lỗi, có ảnh `image/png` inline).
- Đặt tên `NN_<short_purpose>.ipynb`, số `NN` tăng dần theo bài.
