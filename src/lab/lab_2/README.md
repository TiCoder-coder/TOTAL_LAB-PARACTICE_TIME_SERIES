# LAB 2 — Hạ tầng dùng chung & Bài 1: Khám phá dữ liệu (EDA)

- **Motivation/Background**: Lab 2 gồm 5 bài ARIMA trên dataset 1, bài nâng cao SARIMA trên dataset 2 và báo cáo tổng hợp. Để các thành viên không trùng code và số đo có thể so sánh được, `LAB2-INF` xây dựng một lớp hạ tầng duy nhất (cấu hình, tải dữ liệu, chỉ số, vẽ/lưu kết quả) trước khi chia các bài tiếp theo.
- **Purpose**: Tài liệu hướng dẫn thiết lập, cấu trúc thư mục, hợp đồng API và cách chạy cho phần đã hoàn thành của Trương Hoài Tú: `LAB2-INF` + `LAB2-EX1`.
- **Overview Pipeline**: `config/config.yaml` + `.env` → `config_loader` → `data_loader` (cache-first, seed từ `data/Data.CSV`) → `visualization` → `utils` (lưu/tải PNG/CSV/JSON) → `notebook/01_eda_dataset1.ipynb` → `results/exercise_1_eda/`; `metrics` sẵn sàng cho EX5/EX6.
- **Detailed Plan**: §1 Cài đặt & chạy · §2 Cấu trúc thư mục · §3 Hợp đồng module · §4 Dữ liệu & kết quả Bài 1 · §5 Kiểm thử & quy tắc.
- **References**: [`LAB2-PLAN.MD`](../../../docs/plan/plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_00_INFRASTRUCTURE.md`](../../../docs/plan/plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md), [`PHASE_01_ARIMA_DATASET1.md`](../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`LAB2_INF_EX1_PREPROCESS_PLAN.md`](../../../docs/plan/plan_before_process/lab2/LAB2_INF_EX1_PREPROCESS_PLAN.md), [`CODE_BASE_AUDIT.md`](../../../docs/description&report/labs/lab2/CODE_BASE_AUDIT.md), [`RESULTS_REPORTING.md`](../../../.agents/rules/RESULTS_REPORTING.md), [`rule_code.md`](../../../docs/rule_for_human&AI/rule_code/rule_code.md).
- **Created**: 2026-12-27T16:20:00+07:00
- **Last Updated**: 2026-12-27T16:18:00+07:00

`[STATUS: IN PROGRESS]`

---

## 1. CÀI ĐẶT & CHẠY

```powershell
pip install -r src/lab/lab_2/requirements.txt
python -m nbconvert --to notebook --execute --inplace src/lab/lab_2/notebook/01_eda_dataset1.ipynb
python -m pytest src/lab/lab_2 -q
```

`.env` chứa `LAB2_ENV=local` (bị gitignore); `.env.example` là template được commit. Khi chạy trên máy khác thiếu cache, `data_loader` tự tải hai dataset theo URL trong `config/config.yaml`.

---

## 2. CẤU TRÚC THƯ MỤC

```text
src/lab/lab_2/
├── .env  .env.example  requirements.txt  README.md
├── config/config.yaml       tham số tập trung (URL, freq, 80/20, s=12, d/D, ADF, ACF/PACF,...)
├── data/
│   ├── Data.CSV             seed do Human cung cấp (byte-for-byte = a10.csv)
│   └── raw/                 cache a10.csv, airline-passengers.csv (gitignored)
├── notebook/01_eda_dataset1.ipynb
├── src/
│   ├── config_loader/       paths.py, environment.py, loader.py
│   ├── data_loader/         acquisition.py, cleaning.py
│   ├── metrics/             MAE, RMSE, MAPE
│   ├── visualization/       plot_series, plot_rolling_statistics, plot_monthly_profile
│   └── __tests__/           unit test
├── utils/                   artifact_io.py (save/load PNG, CSV, summary.json) + __tests__/
├── results/exercise_1_eda/  3 PNG, 3 CSV, summary.json, REPORT.md
├── config/__tests__/, notebook/__tests__/, __tests__/
└── docs/plan/...            plan before process & audit (ở gốc repo)
```

---

## 3. HỢP ĐỒNG MODULE (`LAB2-INF`)

| Module | API chính | Hành vi |
|---|---|---|
| `config_loader` | `load_config`, `validate_config`, `load_env`, `resolve_lab_paths` | Nạp YAML, kiểm khóa bắt buộc, nạp `.env` không ghi đè biến hệ thống, trả đường dẫn chuẩn |
| `data_loader` | `load_series(config, key)`, `load_raw_dataframe(config, key)` | Cache-first → seed `Data.CSV` → tải URL (`.part` + retry/timeout); parse ngày theo format config, `asfreq("MS")`, kiểm 204/144 quan sát, tăng dần, không trùng/thiếu/NaN |
| `metrics` | `compute_metrics(y_true, y_pred)` | `{"mae", "rmse", "mape"}` (%) ; `ValueError` nếu độ dài lệch, rỗng, NaN hoặc `y_true` có 0 |
| `visualization` | `plot_series`, `plot_rolling_statistics`, `plot_monthly_profile` | Trả `matplotlib.figure.Figure`, không tự lưu file |
| `utils` (`utils/artifact_io.py`) | `ensure_exercise_output_dir`, `save_figure`, `save_dataframe_csv`, `save_summary_json` | Ghi/tải PNG, CSV, JSON tại `results/exercise_N_<tên>/` theo DPI/định dạng config; unit test tại `utils/__tests__/` |

Các module `stationarity`, `diagnostics`, `arima_model`, `sarima_model` do EX2–EX6 xây dựng sau trên cùng hạ tầng này.

---

## 4. KẾT QUẢ BÀI 1 (`LAB2-EX1`)

Dataset 1: 204 quan sát, `1991-07-01` → `2008-06-01`, freq `MS`, không khuyết. Mean `10.6944`, std `5.9570`.

- **Xu hướng**: có, tăng rõ rệt — 12 tháng đầu `3.4945` → 12 tháng cuối `23.1710` (~6.63 lần); rolling std `w=12` tăng `0.6300` → `2.9587`.
- **Mùa vụ**: có, chu kỳ 12 tháng — đỉnh tháng 1 `14.1715`, tháng 12 `12.7316`, đáy tháng 2 `8.6128`; `ACF(12) = 0.9829`.
- **Khả năng dừng**: sơ bộ là không dừng (`ACF(1) = 0.9289`, trung bình và phương sai trượt không hằng định); kết luận ADF chính thức thuộc `LAB2-EX2`.

Artifact: [`REPORT.md`](results/exercise_1_eda/REPORT.md), [`summary.json`](results/exercise_1_eda/summary.json), 3 PNG, 3 CSV.

---

## 5. KIỂM THỬ & QUY TẮC

Bốn tầng kiểm thử: `config/__tests__` (schema), `src/__tests__` (module), `utils/__tests__` (I/O), `notebook/__tests__` (smoke notebook), `__tests__` (hợp đồng bàn giao + kiểm tra style Rule 034–036: không comment/docstring/icon trong code). Tổng: **35 passed**.

Notebook chỉ đọc config, gọi module `src/`, hiển thị bảng/biểu đồ, xuất artifact và trả lời câu hỏi bằng số liệu đã chạy; không hardcode tham số, không shuffle, không sửa raw data.
