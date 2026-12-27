# PHASE_00_INFRASTRUCTURE.md — Hạ tầng dùng chung của Lab 2 (cấu hình, dữ liệu, chỉ số, lưu kết quả)

- **Motivation/Background**: Mọi bài của Lab 2 cần cùng một cách đọc cấu hình, tải hai dataset của đề, tính MAE/RMSE/MAPE và lưu kết quả. Nếu mỗi người tự viết thì trùng code và kết quả không so sánh được.
- **Purpose**: Đặc tả đầu vào, đầu ra, tham số và tiêu chí nghiệm thu của nhóm module hạ tầng (`config_loader`, `data_loader`, `metrics`, `utils`) cho hạng mục `LAB2-INF`.
- **Overview Pipeline**: Lấy yêu cầu từ đề `excercise_stats_models.pdf` và từ plan overview ([`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD)), tách thành yêu cầu có mã `REQ-00-xx`, mỗi yêu cầu kèm hợp đồng vào/ra và cách kiểm.
- **Detailed Plan**: §1 Phạm vi & tiêu chí nghiệm thu; §2 Hợp đồng đầu vào/đầu ra; §3 Luồng thực thi; §4 Đặc tả kỹ thuật & edge case; §5 Liên kết.
- **References**: [`.agents/templates/PHASE_DOC_TEMPLATE.md`](../../../../.agents/templates/PHASE_DOC_TEMPLATE.md), [`.agents/rules/MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`.agents/rules/NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`.agents/rules/RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md), `pandas`, `statsmodels`, `matplotlib`, `PyYAML`.
- **Created**: 2026-12-24T12:28:21+07:00
- **Last Updated**: 2026-12-27T16:18:00+07:00

`[STATUS: COMPLETED]`

### Metadata

- **Phase ID**: `PHASE-00`
- **Phase Name**: Hạ tầng dùng chung của Lab 2
- **Overview ID**: `LAB2-INF`
- **Status**: Done
- **Người phụ trách**: **Trương Hoài Tú** (theo [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3.1); sở hữu `config/config.yaml`, `.env`/`.env.example`, `requirements.txt`
- **Target Modules** (đã tạo trong `src/lab/lab_2/`): `src/config_loader`, `src/data_loader`, `src/metrics`, `src/visualization`, `utils` (lưu/tải artifact)

---

## 1. SCOPE & OBJECTIVE

### 1.1 Background

Đề yêu cầu hai dataset tải theo link cố định, chia train/test 80/20 và ba chỉ số MAE, RMSE, MAPE. Các tham số này phải nằm trong `config/config.yaml`, không hardcode trong code hay notebook. Phase này chỉ cung cấp phần nền; không chứa logic phân tích chuỗi thời gian.

### 1.2 Yêu cầu và tiêu chí nghiệm thu

| Mã | Yêu cầu | Nguồn |
|---|---|---|
| `REQ-00-01` | `config/config.yaml` chứa mọi tham số ở bảng §2.1; code và notebook không hardcode các giá trị đó. | Quy tắc nhóm; đề (80/20, `s = 12`, `d = 1`, `D = 1`) |
| `REQ-00-02` | `data_loader` tải dataset 1 và dataset 2 theo đúng link của đề, lưu vào `data/raw/`, lần sau dùng cache. | Đề, mục DATASET |
| `REQ-00-03` | `data_loader` trả về chuỗi có `DatetimeIndex` tần suất tháng (`MS`), tăng dần, không trùng, không thiếu. | Đề, Bài 1 ("chuyển date thành index thời gian") |
| `REQ-00-04` | `metrics` tính MAE, RMSE, MAPE theo công thức ở §4. | Đề, Bài 5 ("MAE, RMSE, MAPE") |
| `REQ-00-05` | `utils` (`utils/artifact_io.py`) lưu/tải biểu đồ `.png`, bảng `.csv`, `summary.json` vào `results/exercise_N_<tên>/` theo một quy ước duy nhất. | Quy tắc nhóm, [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md) |
| `REQ-00-06` | Mỗi module có unit test; test không cần mạng khi đã có cache. | Quy tắc nhóm |

**Tiêu chí nghiệm thu** (đánh dấu khi xong):

- [x] Có `config/config.yaml` đủ khóa ở §2.1 và test kiểm schema (khóa thiếu thì lỗi rõ ràng).
- [x] `load_series("dataset1")` trả về đúng 204 quan sát, từ 1991-07-01 đến 2008-06-01, tần suất `MS`.
- [x] `load_series("dataset2")` trả về đúng 144 quan sát, từ 1949-01-01 đến 1960-12-01, tần suất `MS`.
- [x] Chạy lần hai không tải lại (đọc từ `data/raw/`).
- [x] `metrics` cho kết quả khớp số tính tay trên một ví dụ nhỏ; ném lỗi khi có giá trị thật bằng 0 trong MAPE.
- [x] `utils` tạo đúng thư mục `results/exercise_N_<tên>/` và ghi/đọc được `.png`, `.csv`, `summary.json`.
- [x] Toàn bộ test của phase này qua (tổng Lab 2: `35 passed`).

**Không thuộc phạm vi:** kiểm định ADF, ACF/PACF, mô hình, vẽ biểu đồ phân tích (thuộc [`PHASE_01_ARIMA_DATASET1.md`](PHASE_01_ARIMA_DATASET1.md) và [`PHASE_02_SARIMA_ADVANCED.md`](PHASE_02_SARIMA_ADVANCED.md)).

### 1.3 Câu bắt buộc khi giao việc cho agent

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

---

## 2. INPUT & OUTPUT CONTRACTS

### 2.1 Cấu hình `config/config.yaml`

| Khóa | Giá trị | Nguồn |
|---|---|---|
| `datasets.dataset1.url` | `https://raw.githubusercontent.com/selva86/datasets/master/a10.csv` | Đề |
| `datasets.dataset1.filename` / `date_column` / `value_column` | `a10.csv` / `date` / `value` | Đo ngày 2026-12-24: tiêu đề `"date","value"`, ngày dạng `YYYY-MM-DD` |
| `datasets.dataset2.url` | `https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv` | Đề |
| `datasets.dataset2.filename` / `date_column` / `value_column` | `airline-passengers.csv` / `Month` / `Passengers` | Đo ngày 2026-12-24: tiêu đề `"Month","Passengers"`, tháng dạng `YYYY-MM` |
| `datasets.*.freq` | `MS` | Cả hai dataset là chuỗi theo tháng |
| `split.test_ratio` | `0.2` | Đề (train 80%, test 20%) |
| `seasonal.period` | `12` | Đề (`s = 12`) |
| `seasonal.d` / `seasonal.D` | `1` / `1` | Đề, phần gợi ý SARIMA |
| `adf.alpha` / `adf.regression` / `adf.autolag` / `adf.maxlag` | `0.05` / `c` / `AIC` / `null` | Đề xuất (đề không chỉ định) |
| `adf.max_d` | `2` | Đề xuất |
| `acf_pacf.nlags` / `acf_pacf.alpha` | `40` / `0.05` | Đề xuất (Lab 1 dùng 40 lag) |
| `arima.candidates` | `[[1,1,1],[2,1,1]]` | Ví dụ trong đề, thay nếu ACF/PACF cho kết quả khác |
| `diagnostics.ljung_box_lags` | `[10, 20]` | Đề xuất |
| `random_seed` | `42` | Đề xuất |
| `download.retries` / `download.timeout_seconds` | `5` / `60` | Đề xuất |

### 2.2 `data_loader`

- **Đầu vào:** `config` (dict đã nạp), khóa dataset (`"dataset1"` hoặc `"dataset2"`).
- **Đầu ra:** `pandas.Series` có `DatetimeIndex` tần suất `MS`, giá trị `float64`, tên `value`.
- **Tệp ghi:** `data/raw/<filename>` (bản gốc, không sửa); `data/` bị `.gitignore` bỏ qua.

### 2.3 `metrics`

- **Đầu vào:** hai mảng cùng độ dài: giá trị thực `y_true`, giá trị dự báo `y_pred`.
- **Đầu ra:** `dict` `{"mae": float, "rmse": float, "mape": float}`; MAPE tính theo phần trăm.

### 2.4 `utils` (`utils/artifact_io.py`)

- **Đầu vào:** số bài, tên bài, đối tượng cần lưu/tải (`Figure`, `DataFrame`, `dict`).
- **Đầu ra:** tệp trong `results/exercise_<N>_<tên>/`: `NN_<mô tả>.png`, `<tên>.csv`, `summary.json`.

---

## 3. EXECUTION PIPELINE

```text
config/config.yaml ──► config_loader ──► data_loader ──► (series cho các phase sau)
                                      └► metrics, utils (lưu/tải artifact cho notebook từng bài)
```

Lệnh kiểm tra phase (từ gốc repo):

```bash
python -m pytest src/lab/lab_2 -q
# 35 passed
```

---

## 4. TECHNICAL SPECIFICATION & EDGE CASES

**Công thức chỉ số** (n là số điểm test):

- `MAE = mean(|y − ŷ|)`
- `RMSE = sqrt(mean((y − ŷ)²))`
- `MAPE = mean(|y − ŷ| / |y|) × 100`

**Quy tắc kỹ thuật:**

- Cache-first: chỉ tải khi `data/raw/<filename>` chưa tồn tại.
- Tải về file tạm `<tên>.part`, đủ dung lượng mới đổi tên thành file chính; tải dở dang thì xoá file tạm và báo lỗi rõ ràng. Tránh để lại file hỏng bị coi là đã có.
- Đặt `User-Agent` tường minh khi tải; số lần thử lại và thời gian chờ lấy từ `download.*` trong config.
- Chuyển cột ngày về `DatetimeIndex` bằng định dạng khai báo trong config (dataset 1: `%Y-%m-%d`, dataset 2: `%Y-%m`), sau đó `asfreq("MS")`.

**Edge case cần xử lý:**

| Tình huống | Hành vi mong đợi |
|---|---|
| Không có mạng và chưa có cache | Báo lỗi nêu rõ file nào thiếu và link cần tải; không tạo file rỗng. |
| Cột ngày không parse được, trùng ngày, thiếu tháng hoặc có `NaN` | Báo lỗi, không tự nội suy trong hạ tầng. |
| Số quan sát khác giá trị kỳ vọng (204 / 144) | Báo lỗi rõ, vì đây là dấu hiệu tải sai file. |
| `y_true` có giá trị bằng 0 | `metrics` ném `ValueError` ở MAPE, không trả về `inf`. |
| `y_true`, `y_pred` khác độ dài | Ném `ValueError`. |
| Thiếu khóa trong `config.yaml` | Ném lỗi nêu tên khóa thiếu. |

---

## 5. ASSOCIATED LINKS

- Plan overview: [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
- Phase kế tiếp: [`PHASE_01_ARIMA_DATASET1.md`](PHASE_01_ARIMA_DATASET1.md), [`PHASE_02_SARIMA_ADVANCED.md`](PHASE_02_SARIMA_ADVANCED.md), [`PHASE_03_FINAL_REPORT.md`](PHASE_03_FINAL_REPORT.md).
- Khung thư mục Lab 2: [`src/lab/lab_2/README.md`](../../../../src/lab/lab_2/README.md).
- Plan before process cho phase này (đã lập, Human duyệt 2026-12-27): [`LAB2_INF_EX1_PREPROCESS_PLAN.md`](../../plan_before_process/lab2/LAB2_INF_EX1_PREPROCESS_PLAN.md), theo Rule 014 của [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md).
- Audit kiến trúc & kiểm chứng: [`CODE_BASE_AUDIT.md`](../../../../docs/description&report/labs/lab2/CODE_BASE_AUDIT.md).
