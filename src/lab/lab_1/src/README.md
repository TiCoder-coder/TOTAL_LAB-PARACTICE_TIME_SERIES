# Lab 1 — Thư viện hạ tầng tái sử dụng (`src/`)

- **Motivation/Background**: `src/` là tầng hạ tầng/thư viện nghiệp vụ dùng chung (*infrastructure-as-code / domain library*) cho các bài tập của Lab 1, thay vì viết script đơn khối cho từng bài.
- **Purpose**: Cung cấp các module đơn nhiệm phục vụ nạp cấu hình, tải/làm sạch dữ liệu cache-first, phân tích tự tương quan, nhiễu trắng, phân rã, trực quan hóa và lưu trữ artifact.
- **Overview Pipeline**: Notebook trong [`../notebook/`](../notebook/README.md) import hàm từ các module dưới đây, lấy tham số từ [`../config/config.yaml`](../config/config.yaml) và xuất kết quả sang `../results/`.
- **Detailed Plan**: Xem bảng module; unit test đặt tại [`__tests__/`](__tests__/README.md).
- **References**: [`../README.md`](../README.md), [`../config/README.md`](../config/README.md), [`../notebook/README.md`](../notebook/README.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-12T23:35:00+07:00

---

## 1. TRÁCH NHIỆM

Chỉ chứa module chức năng độc lập dùng chung cho nhiều bài tập. Không viết script bài tập đơn khối trong `src/`; mỗi hàm nhận tham số tường minh và trả về dữ liệu/đối tượng thay vì in ra màn hình.

## 2. DANH MỤC MODULE

| Module | Chức năng chính | Hàm công khai tiêu biểu |
|---|---|---|
| [`config_loader.py`](config_loader.py) | Nạp `config.yaml`, `.env`, giải quyết đường dẫn | `get_lab_dir`, `load_env`, `load_config`, `resolve_lab_paths` |
| [`data_loader.py`](data_loader.py) | Kaggle cache-first + làm sạch về tần suất `MS` | `ensure_raw_dataset`, `clean_air_passengers`, `load_or_prepare_dataset` |
| [`autocorrelation.py`](autocorrelation.py) | ACF/PACF 40 lags, ngưỡng 95% CI, đỉnh mùa vụ | `compute_acf_pacf_table`, `extract_highlight_lags`, `verify_seasonal_local_peaks`, `summarize_acf_pacf` |
| [`white_noise.py`](white_noise.py) | Sinh white noise, Ljung-Box, đối chiếu ACF | `generate_white_noise`, `compute_series_acf`, `summarize_white_noise_check`, `build_acf_comparison` |
| [`decomposition.py`](decomposition.py) | STL/Classical, sức mạnh thành phần, chẩn đoán phần dư | `decompose_stl`, `decompose_classical`, `compute_component_strengths`, `evaluate_residual_white_noise`, `build_components_dataframe`, `summarize_decomposition` |
| [`data_quality.py`](data_quality.py) | Mô phỏng khuyết, imputation, rolling statistics, phát hiện dị biệt, treatment | `simulate_missing_values`, `summarize_missing_values`, `impute_forward_fill`, `impute_interpolation`, `evaluate_imputation`, `compute_rolling_statistics`, `detect_rolling_outliers`, `detect_zscore_outliers`, `detect_iqr_outliers`, `simulate_outliers`, `compare_outlier_detections`, `treat_outliers` |
| [`visualization.py`](visualization.py) | 18 hàm vẽ công khai (bao gồm 4 hàm Bài 5) + 1 hàm phụ nội bộ `_draw_acf_with_bound` | `plot_timeseries`, `plot_acf_pacf_panel`, `plot_white_noise_series`, `plot_acf_with_bound`, `plot_acf_comparison`, `plot_decomposition_components`, `plot_residual_diagnostics`, `plot_original_and_missing`, `plot_imputation_comparison`, `plot_imputation_errors`, `plot_rolling_statistics`, `plot_outlier_detection`, `plot_before_after_treatment`, `plot_full_timeseries_line`, `plot_rolling_mean_std`, `plot_seasonal_by_month`, `plot_seasonality_heatmap` |
| [`artifact_io.py`](artifact_io.py) | Xuất artifact đồng nhất | `ensure_exercise_output_dir`, `save_figure`, `save_dataframe_csv`, `save_summary_json` |

## 3. QUY ƯỚC THIẾT KẾ

- Không hardcode đường dẫn, ngưỡng hay seed; mọi tham số đến từ config.
- Không chứa code trình bày (markdown, print trang trí) — phần đó thuộc notebook.
- Mỗi module có unit test tương ứng trong [`__tests__/`](__tests__/README.md).
- Không thêm comment/docstring/icon vào code theo Rule 034–036.
