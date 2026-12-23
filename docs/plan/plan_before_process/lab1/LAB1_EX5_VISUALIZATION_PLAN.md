# LAB1-EX5 — PRE-PROCESS PLAN: TRỰC QUAN HÓA DỮ LIỆU CHUỖI THỜI GIAN

`[STATUS: COMPLETED]`

## 1. PHASE IDENTITY

- **Phase ID**: `LAB1-EX5`
- **Phase name**: Bài tập 5 — Trực quan hóa dữ liệu chuỗi thời gian
- **Owner theo plan**: Tú
- **Objective**: Vẽ line chart toàn chuỗi, rolling mean/std (`window=12`), seasonal plot theo tháng, heatmap `month × year`; kết luận xu hướng chung, mùa vụ nổi bật, bất thường.
- **Upstream dependencies**: Bài 1–4 đã hoàn thành trên `lab1.v4` (config_loader, data_loader, visualization, artifact_io ổn định).
- **Downstream dependencies**: Bài 6 (báo cáo tổng hợp) đọc `results/exercise_5_visualization/`.

## 2. INPUT / OUTPUT / SCOPE

| Thành phần | Nội dung |
|---|---|
| Input | `AirPassengers.csv` (144 quan sát tháng, 1949-01 → 1960-12) |
| Output (thực tế) | `results/exercise_5_visualization/`: `01_full_timeseries_line.png`, `02_rolling_mean_std_w12.png`, `03_monthly_seasonal_plot.png`, `04_seasonality_heatmap_month_year.png`, `rolling_statistics_w12.csv`, `seasonality_pivot_month_year.csv`, `summary.json`, `REPORT.md` |
| Presentation | `notebook/05_time_series_data_visualization.ipynb` (mỏng, orchestrate + kết luận) |
| Format | Python 3.11, matplotlib, pandas; markdown report tiếng Việt |

## 3. FILES

### 3.1 Files đã đọc

- `docs/rule_for_human&AI/**` (working_rule, rule_code, architecture_rule, MD_CONVENTION, NOTEBOOK_HEADER_CONVENTION)
- `src/lab/lab_1/config/config.yaml`, `src/lab/lab_1/src/visualization/__init__.py`, `artifact_io.py`, `config_loader.py`, `data_loader.py`
- `src/lab/lab_1/notebook/04_data_quality.ipynb` (pattern notebook), `results/exercise_4_data_quality/REPORT.md`
- `docs/plan/plan_overview/lab1/LAB1-PLAN.MD`

### 3.2 Files đã thay đổi

| File | Thay đổi |
|---|---|
| `src/lab/lab_1/config/config.yaml` | Thêm `visualization.anomaly_zscore_threshold: 2.5` (không hardcode ngưỡng trong notebook) |
| `src/lab/lab_1/src/visualization/__init__.py` | Xóa 4 hàm vẽ Bài 5 bị định nghĩa trùng lặp lần hai (`plot_full_timeseries_line`, `plot_rolling_mean_std`, `plot_seasonal_by_month`, `plot_seasonality_heatmap`); giữ một bản duy nhất, không đổi chữ ký |
| `src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb` | Notebook mới: header convention → load config/data → 4 hình → CSV phụ → summary → REPORT → kết luận |
| `src/lab/lab_1/results/exercise_5_visualization/` | 4 PNG + 2 CSV + `summary.json` + `REPORT.md` |
| `src/lab/lab_1/src/__tests__/test_visualization.py` | Thêm `test_exercise_5_visualization_builders` cho 4 hàm vẽ Bài 5 |
| `src/lab/lab_1/notebook/__tests__/test_05_visualization_smoke.py` | Smoke test notebook 05 (header, headings, executed, no comment, exports) |
| `src/lab/lab_1/__tests__/test_exercise_5_deliverables.py` | 11 integration test cho artifact Bài 5 |
| `src/lab/lab_1/notebook/README.md`, `src/lab/lab_1/src/README.md`, `src/lab/lab_1/__tests__/README.md`, `src/lab/lab_1/README.md` | Cập nhật danh mục/trạng thái Bài 5 |
| `docs/plan/plan_overview/lab1/LAB1-PLAN.MD`, file này | Cập nhật trạng thái Bài 5 |
| `docs/description&report/labs/lab1/CODE_BASE_AUDIT.md` | Thêm mục kiểm định Bài 5 |

### 3.3 Files tuyệt đối không thay đổi

- Bài 1–4: notebook 01–04, module analysis riêng, `results/exercise_1..4_*`, test hiện có của chúng.
- `docs/rule_for_human&AI/**` (governance).
- `data/raw/` (read-only).

## 4. ARCHITECTURE CONSTRAINTS

- Tham số (window, figsize, dpi, ngưỡng z-score) đến từ `config.yaml`, không hardcode (I-02, I-03).
- `notebook/` không chứa logic vẽ tái sử dụng; mọi hàm vẽ nằm trong `src/visualization/__init__.py` (I-04).
- Không comment/docstring giải thích/icon trong code cell notebook (Rule 034–036, 112).
- Artifact theo contract PNG + CSV + `summary.json` + `REPORT.md` (I-07).
- Không commit/push git (I-10).

## 5. REQUIREMENTS MAPPING

| Requirement (đề bài / LAB1-PLAN) | Implementation | Evidence |
|---|---|---|
| 1. Line chart toàn chuỗi | `plot_full_timeseries_line` | `01_full_timeseries_line.png` |
| 2. Rolling mean + std (`window=12`) | `plot_rolling_mean_std` | `02_rolling_mean_std_w12.png`, `rolling_statistics_w12.csv` |
| 3. Seasonal plot theo tháng | `plot_seasonal_by_month` | `03_monthly_seasonal_plot.png` |
| 4. Heatmap `month × year` | `plot_seasonality_heatmap` | `04_seasonality_heatmap_month_year.png`, `seasonality_pivot_month_year.csv` |
| 5. Kết luận xu hướng/mùa vụ/bất thường | notebook markdown + `REPORT.md` + `summary.json` | `summary.json`, `REPORT.md` |

## 6. PRECONDITIONS (RESOLVED)

1. **Dependencies**: môi trường có `pandas 2.3.3`, `numpy 2.3.5`, `matplotlib 3.11.2`, `statsmodels 0.15.0`, `pyyaml`, cùng `nbclient`/`ipykernel` để execute notebook.
2. **Dữ liệu**: `src/lab/lab_1/data/raw/AirPassengers.csv` đã có sẵn (cache-first, không gọi mạng).
3. **Tests**: theo architecture invariant I-09, user đã cho phép chạy giới hạn ở test của Bài 5 (và test cấu hình sau khi sửa `config.yaml`).

## 7. IMPLEMENTATION STEPS (đã thực thi tuần tự)

1. Xóa 4 hàm vẽ bị trùng trong `visualization.py`, verify AST không còn duplicate.
2. Thêm `anomaly_zscore_threshold` vào config.
3. Viết notebook `05_time_series_data_visualization.ipynb` và execute bằng `nbclient`.
4. Sinh 4 PNG + 2 CSV + `summary.json` + `REPORT.md` từ chính số liệu tính trong notebook.
5. Đối chiếu kết luận markdown với `summary.json`, sửa hai chỗ lệch (biên độ mùa vụ, tháng đáy), execute lại.
6. Viết unit/smoke/integration test; chạy `pytest` giới hạn cho Bài 5 → 18 passed; chạy test cấu hình → 3 passed.

## 8. VALIDATION & REGRESSION

- 4 hàm vẽ chạy độc lập, PNG tồn tại đúng tên (test integration xác nhận).
- Notebook executed sạch: 8 code cell, 0 lỗi, 4 ảnh `image/png` inline.
- Regression: chữ ký các hàm vẽ Bài 1–4 không đổi; test cấu hình pass sau khi thêm khóa mới.
- Architecture audit: đối chiếu mục 4.

## 9. RISKS & ROLLBACK

- Risk: heatmap `month × year` với 144 điểm có thể trùng giá trị theo tháng/năm → dùng pivot `year × month` với trung bình mỗi ô (mỗi cặp chỉ có 1 quan sát).
- Risk: rolling std 11 tháng đầu là `NaN` → dùng `min_periods=window`, test xác nhận đúng 11 `NaN`.
- Stop condition: config thiếu section bắt buộc, dependency chưa cài, artifact không sinh được.
- Rollback: chỉ thêm file mới/thêm hàm mới; xóa notebook/results mới và khôi phục config là đủ quay về trạng thái cũ.

## 10. ACCEPTANCE CRITERIA

- [x] 4 PNG + 2 CSV + `summary.json` + `REPORT.md` trong `results/exercise_5_visualization/`
- [x] `window=12` lấy từ config
- [x] Notebook chạy sạch, kết luận trả lời đủ 3 câu hỏi của đề
- [x] Không comment/icon mới, không đổi behavior Bài 1–4
- [x] Không commit/push

## 11. USER APPROVAL GATE

Đã được user xác nhận ba điểm trước khi triển khai: (1) xóa hàm trùng, (2) xuất thêm CSV pivot và rolling stats, (3) chỉ chạy test giới hạn của Bài 5.
