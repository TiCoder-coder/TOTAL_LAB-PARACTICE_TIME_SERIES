# Lab 2 — Bài 1: Khám phá dữ liệu (EDA) — Trương Hoài Tú

- **Motivation/Background**: Đề Lab 2 yêu cầu load dataset 1 (`a10.csv`), chuyển cột `date` thành index thời gian, vẽ chuỗi và nhận diện xu hướng, mùa vụ, khả năng dừng làm tiền đề cho kiểm định ADF và ARIMA ở các bài sau.
- **Purpose**: Báo cáo kết quả EDA có số liệu thực đo và ngữ cảnh 5W1H cho `LAB2-EX1`, đồng thời ghi nhận hợp đồng hạ tầng `LAB2-INF` dùng chung cho EX1–EX6.
- **Overview Pipeline**: [`config/config.yaml`](../../config/config.yaml) → [`config_loader`](../../src/config_loader/__init__.py) → [`data_loader`](../../src/data_loader/__init__.py) (seed từ [`Data.CSV`](../../data/Data.CSV) sang `data/raw/a10.csv`) → [`visualization`](../../src/visualization/__init__.py) → [`utils`](../../utils/__init__.py) (`utils/artifact_io.py`) → [`01_eda_dataset1.ipynb`](../../notebook/01_eda_dataset1.ipynb) → [`summary.json`](summary.json) + bảng CSV + biểu đồ PNG.
- **Detailed Plan**: §0 Cách chạy · §1 Dữ liệu & cấu trúc · §2 Kết quả EDA (5W1H) · §3 Trả lời 3 câu hỏi của đề · §4 Hạ tầng `LAB2-INF` · §5 Phạm vi & lưu ý.
- **References**: [`LAB2-PLAN.MD`](../../../../../docs/plan/plan_overview/lab2/LAB2-PLAN.MD), [`PHASE_00_INFRASTRUCTURE.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_00_INFRASTRUCTURE.md), [`PHASE_01_ARIMA_DATASET1.md`](../../../../../docs/plan/plan_detail/lab2/PHASE_01_ARIMA_DATASET1.md), [`RESULTS_REPORTING.md`](../../../../../.agents/rules/RESULTS_REPORTING.md), [`LAB2_INF_EX1_PREPROCESS_PLAN.md`](../../../../../docs/plan/plan_before_process/lab2/LAB2_INF_EX1_PREPROCESS_PLAN.md), `pandas`, `matplotlib`, `PyYAML`.
- **Created**: 2026-12-27T16:10:00+07:00
- **Last Updated**: 2026-12-27T16:18:00+07:00

[STATUS: COMPLETED]

---

## 0. Cách chạy

```powershell
pip install -r src/lab/lab_2/requirements.txt
python -m nbconvert --to notebook --execute --inplace src/lab/lab_2/notebook/01_eda_dataset1.ipynb
python -m pytest src/lab/lab_2/__tests__ -q
```

Notebook nộp bài: [`01_eda_dataset1.ipynb`](../../notebook/01_eda_dataset1.ipynb) (đã thực thi, có output và hình inline).

---

## 1. Dữ liệu & cấu trúc

Nguồn đề: `https://raw.githubusercontent.com/selva86/datasets/master/a10.csv` (Monthly Retail Sales). Theo phương án đã duyệt D1, [`data_loader`](../../src/data_loader/__init__.py) ưu tiên cache `data/raw/a10.csv`; khi chưa có thì seed từ [`Data.CSV`](../../data/Data.CSV) do Human cung cấp (nội dung byte-for-byte giống `a10.csv`), nếu vẫn thiếu mới tải URL.

| Thuộc tính | Giá trị thực đo | Bằng chứng |
|---|---|---|
| Số quan sát | 204 | [`summary.json`](summary.json) |
| Khoảng thời gian | `1991-07-01` → `2008-06-01` | [`summary.json`](summary.json) |
| Index | `DatetimeIndex`, freq `MS`, tăng dần, không trùng | [`01_eda_dataset1.ipynb`](../../notebook/01_eda_dataset1.ipynb) ô 2 |
| Giá trị | `float64`, tên `value`, không `NaN` | [`eda_descriptive_stats.csv`](eda_descriptive_stats.csv) |
| Mean / Std / Min / Median / Max | `10.6944` / `5.9570` / `2.81452` / `9.3193` / `29.6654` | [`eda_descriptive_stats.csv`](eda_descriptive_stats.csv) |

---

## 2. Kết quả EDA (5W1H)

> **5W1H — Đặc trưng xu hướng của dataset 1**
> - **What**: Trung bình 12 tháng đầu, 12 tháng cuối, trung bình năm, rolling mean/std cửa sổ `w = 12` và `ACF(1)`, `ACF(12)` trên toàn bộ 204 quan sát.
> - **Why**: Trả lời câu hỏi (1) xu hướng và hỗ trợ nhận diện sơ bộ tính dừng của đề.
> - **When**: Đo ngày 2026-12-27, lần thực thi notebook cuối cùng, seed `random_seed = 42` (không dùng RNG cho EDA).
> - **Where**: [`summary.json`](summary.json), [`yearly_mean.csv`](yearly_mean.csv), [`02_rolling_statistics.png`](02_rolling_statistics.png); chạy local Python 3.11.9, CPU.
> - **Who**: Trương Hoài Tú — cho nhóm Lab 2 và giảng viên.
> - **How**: `data_loader.load_series(config, "dataset1")` → `rolling(12).mean()/std()`, `autocorr(lag=1/12)`; không shuffle, không nội suy, không sửa raw data.

| Chỉ số | Giá trị | Ý nghĩa / cách tính |
|---|---:|---|
| `first_12m_mean` | `3.4945` | Trung bình 12 tháng đầu (1991-07 → 1992-06) |
| `last_12m_mean` | `23.1710` | Trung bình 12 tháng cuối (2007-07 → 2008-06); gấp ~6.63 lần đầu chuỗi |
| `rolling_mean_last` | `23.1710` | Rolling mean `w=12`, tăng từ `3.4945` (giá trị hợp lệ đầu tiên) → xu hướng tăng liên tục |
| `rolling_std_first_valid` → `rolling_std_last` | `0.6300` → `2.9587` | Độ phân tán cửa sổ tăng ~4.70 lần → phương sai không hằng định |
| `acf_lag_1` | `0.9289` | Tự tương quan tháng liền trước rất mạnh |
| `acf_lag_12` | `0.9829` | Tương quan cùng tháng các năm rất mạnh |

> **5W1H — Đặc trưng mùa vụ của dataset 1**
> - **What**: Trung bình giá trị theo tháng 1–12 gộp qua 17 năm và tỷ lệ đỉnh/đáy.
> - **Why**: Trả lời câu hỏi (2) mùa vụ của đề và làm căn cứ cho `s = 12` ở bài nâng cao.
> - **When**: Đo ngày 2026-12-27, cùng một lần thực thi notebook như bảng trên.
> - **Where**: [`monthly_profile.csv`](monthly_profile.csv), [`03_monthly_profile.png`](03_monthly_profile.png), [`summary.json`](summary.json).
> - **Who**: Trương Hoài Tú — cho nhóm Lab 2 và giảng viên.
> - **How**: `series.groupby(series.index.month).agg(["mean", "std"])`; không loại trừ xu hướng, nên profile tháng phản ánh cả xu hướng lẫn mùa vụ tương đối.

| Tháng | Trung bình | Ghi chú |
|---|---:|---|
| 1 | `14.1715` | Đỉnh trung bình theo tháng |
| 12 | `12.7316` | Cao thứ hai (mùa cuối năm) |
| 2 | `8.6128` | Đáy trung bình theo tháng |
| Tỷ lệ đỉnh/đáy | `1.6454` | `14.1715 / 8.6128` |

---

## 3. Trả lời 3 câu hỏi của đề (Bài 1)

1. **Chuỗi có xu hướng không?** **Có, xu hướng tăng rõ rệt.** Trung bình 12 tháng đầu `3.4945` → 12 tháng cuối `23.1710`; trung bình năm tăng đều từ `3.574` (1991) đến `22.506` (2008) ([`yearly_mean.csv`](yearly_mean.csv)); rolling mean `w=12` tăng đơn điệu ([`02_rolling_statistics.png`](02_rolling_statistics.png)).
2. **Có dấu hiệu mùa vụ không?** **Có, chu kỳ 12 tháng.** Trung bình tháng 1 `14.1715` và tháng 12 `12.7316` cao nhất, tháng 2 `8.6128` thấp nhất (tỷ lệ `1.6454`); `ACF(12) = 0.9829` ([`03_monthly_profile.png`](03_monthly_profile.png)).
3. **Chuỗi có khả năng dừng không?** **Không (đánh giá sơ bộ bằng EDA).** Rolling mean không hằng định, rolling std tăng từ `0.6300` lên `2.9587`, `ACF(1) = 0.9289` → vi phạm điều kiện trung bình và phương sai không đổi của chuỗi dừng (xem `chapter3_part1.pdf` về tính dừng). **Kết luận chính thức bằng ADF statistic/p-value thuộc `LAB2-EX2`**, không thực hiện ở bài này để giữ đúng phân công.

---

## 4. Hạ tầng dùng chung `LAB2-INF`

| Module | Chức năng | Hợp đồng chính | Test |
|---|---|---|---|
| [`config_loader`](../../src/config_loader/__init__.py) | Đọc `config.yaml`, nạp `.env`, resolve đường dẫn, kiểm schema | `load_config()`, `validate_config()`, `load_env()`, `resolve_lab_paths()` | [`test_config.py`](../../config/__tests__/test_config.py) |
| [`data_loader`](../../src/data_loader/__init__.py) | Cache-first, seed local, tải URL có retry, parse ngày/`MS`, kiểm 204/144 | `load_series(config, "dataset1"|"dataset2") -> pd.Series` | [`test_data_loader.py`](../../src/__tests__/test_data_loader.py), [`test_data_loader_validation.py`](../../src/__tests__/test_data_loader_validation.py) |
| [`metrics`](../../src/metrics/__init__.py) | MAE, RMSE, MAPE (`%`), lỗi khi `y_true` có 0 hoặc độ dài lệch | `compute_metrics(y_true, y_pred) -> dict` | [`test_metrics.py`](../../src/__tests__/test_metrics.py) |
| [`utils`](../../utils/__init__.py) | Lưu/tải PNG, CSV, `summary.json` vào `results/exercise_N_<tên>/` (`utils/artifact_io.py`) | `ensure_exercise_output_dir`, `save_figure`, `save_dataframe_csv`, `save_summary_json` | [`test_artifact_io.py`](../../utils/__tests__/test_artifact_io.py) |
| [`visualization`](../../src/visualization/__init__.py) | `plot_series` cho Bài 1 và Bài 3; thêm rolling/monthly profile cho EDA | Trả `matplotlib.figure.Figure`, không tự lưu | [`test_artifact_io.py`](../../utils/__tests__/test_artifact_io.py) |

`.env` tại [`../.env`](../../.env) chứa biến không nhạy cảm (`LAB2_ENV=local`), bị gitignore theo lựa chọn của Human; template tại [`.env.example`](../../.env.example). Không hardcode URL, `test_ratio`, `alpha`, `s`, `d/D`, `nlags`, `seed`, `dpi` trong code.

---

## 5. Phạm vi & lưu ý

- Không gọi ADF/ACF/PACF/ARIMA ở bài này; các module `stationarity`, `diagnostics`, `arima_model`, `sarima_model` thuộc EX2–EX6.
- Dữ liệu gốc [`Data.CSV`](../../data/Data.CSV) và `data/raw/` không bị ghi đè; mọi artifact nằm trong [`results/exercise_1_eda/`](.).
- `data/` và `.env` bị `.gitignore` bỏ qua theo quyết định của Human; khi clone sang máy khác, `data_loader` tự tải dataset theo URL trong config.
