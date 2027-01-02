# PHASE_00_INFRASTRUCTURE.md — Hạ tầng dùng chung của Lab 2 (cấu hình, dữ liệu, chỉ số, lưu kết quả)

- **Motivation/Background**: Mọi bài của Lab 2 cần cùng một cách đọc cấu hình, nạp hai dataset, tính MAE/RMSE/MAPE và lưu kết quả. Nếu mỗi người tự viết thì trùng code và kết quả không so sánh được.
- **Purpose**: Đặc tả đầu vào, đầu ra, tham số và tiêu chí nghiệm thu của nhóm module hạ tầng (`config_loader`, `data_loader`, `metrics`, `artifact_io`) cho hạng mục `LAB2-INF`.
- **Overview Pipeline**: Lấy yêu cầu từ đề `excercise_stats_models.pdf` và từ plan overview ([`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD)), tách thành yêu cầu có mã `REQ-00-xx`, mỗi yêu cầu kèm hợp đồng vào/ra và cách kiểm.
- **Detailed Plan**: §1 Phạm vi & tiêu chí nghiệm thu; §2 Hợp đồng đầu vào/đầu ra; §3 Luồng thực thi; §4 Đặc tả kỹ thuật & edge case; §5 Liên kết.
- **References**: [`.agents/templates/PHASE_DOC_TEMPLATE.md`](../../../../.agents/templates/PHASE_DOC_TEMPLATE.md), [`.agents/rules/MD_CONVENTION.md`](../../../../.agents/rules/MD_CONVENTION.md), [`.agents/rules/NAMING_CONVENTION.md`](../../../../.agents/rules/NAMING_CONVENTION.md), [`.agents/rules/RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md), [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md), `pandas`, `statsmodels`, `matplotlib`, `PyYAML`.
- **Created**: 2026-12-24T12:28:21+07:00
- **Last Updated**: 2026-12-28T22:00:00+07:00

`[STATUS: COMPLETED]`

### Metadata

- **Phase ID**: `PHASE-00`
- **Phase Name**: Hạ tầng dùng chung của Lab 2
- **Overview ID**: `LAB2-INF`
- **Status**: Completed
- **Người phụ trách**: người nhận `LAB2-EX1` (theo [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD) §3.1); sở hữu thêm `config/config.yaml`
- **Target Modules** (sẽ tạo trong `src/lab/lab_2/src/`): `config_loader`, `data_loader`, `metrics`, `artifact_io`

---

## 1. SCOPE & OBJECTIVE

### 1.1 Background

Dataset 1 lấy theo link của đề. Dataset 2 dùng AirPassengers của Lab 1. Bài 5 chia train/test 80/20 và dùng MAE, RMSE, MAPE. Bài nâng cao giữ năm 1960 làm test. Nguồn dữ liệu và tham số chia tập nằm trong `config/config.yaml`, không hardcode trong code hay notebook. Phase này chỉ cung cấp phần nền; không chứa logic phân tích chuỗi thời gian.

### 1.2 Yêu cầu và tiêu chí nghiệm thu

| Mã | Yêu cầu | Nguồn |
|---|---|---|
| `REQ-00-01` | `config/config.yaml` chứa mọi tham số ở bảng §2.1; code và notebook không hardcode các giá trị đó. | Quy tắc nhóm (giữ năm 1960 làm test cho bài nâng cao); đề (80/20 cho Bài 5, `s = 12`, `d = 1`, `D = 1`) |
| `REQ-00-02` | `data_loader` tải dataset 1 theo link của đề vào `data/raw/` của Lab 2 và dùng cache ở các lần sau. Dataset 2 đọc trực tiếp từ file gốc của Lab 1 ở chế độ chỉ đọc. | Đề, mục DATASET; quy ước dùng lại dữ liệu Lab 1 |
| `REQ-00-03` | `data_loader` trả về chuỗi có `DatetimeIndex` tần suất tháng (`MS`), tăng dần, không trùng, không thiếu. | Đề, Bài 1 ("chuyển date thành index thời gian") |
| `REQ-00-04` | `metrics` tính MAE, RMSE, MAPE theo công thức ở §4. | Đề, Bài 5 ("MAE, RMSE, MAPE") |
| `REQ-00-05` | `artifact_io` lưu biểu đồ `.png`, bảng `.csv`, `summary.json` vào `results/exercise_N_<tên>/` theo một quy ước duy nhất. | Quy tắc nhóm, [`RESULTS_REPORTING.md`](../../../../.agents/rules/RESULTS_REPORTING.md) |
| `REQ-00-06` | Mỗi module có unit test; test không cần mạng khi đã có cache. | Quy tắc nhóm |

**Tiêu chí nghiệm thu** (đánh dấu khi xong):

- [x] Có `config/config.yaml` đủ khóa ở §2.1 và test kiểm schema (khóa thiếu thì lỗi rõ ràng).
- [x] `load_series("dataset1")` trả về đúng 204 quan sát, từ 1991-07-01 đến 2008-06-01, tần suất `MS`.
- [x] `load_series("dataset2")` trả về đúng 144 quan sát, từ 1949-01-01 đến 1960-12-01, tần suất `MS`.
- [x] Dataset 1 chạy lần hai không tải lại (đọc cache Lab 2). Dataset 2 đọc đúng file gốc Lab 1, không tải hoặc tạo bản sao trong Lab 2.
- [x] `metrics` cho kết quả khớp số tính tay trên một ví dụ nhỏ; ném lỗi khi có giá trị thật bằng 0 trong MAPE.
- [x] `artifact_io` tạo đúng thư mục `results/exercise_N_<tên>/` và ghi được `.png`, `.csv`, `summary.json`.
- [x] Toàn bộ test của phase này qua.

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
| `datasets.dataset2.path` | `src/lab/lab_1/data/raw/AirPassengers.csv` (tương đối từ gốc repo) | AirPassengers gốc của Lab 1 |
| `datasets.dataset2.date_column` / `value_column` | `Month` / `#Passengers` | Header file gốc Lab 1: `Month,#Passengers`, tháng dạng `YYYY-MM` |
| `datasets.*.freq` | `MS` | Cả hai dataset là chuỗi theo tháng |
| `split.test_ratio` | `0.2` | Đề, Bài 5 trên dataset 1 (train 80%, test 20%) |
| `seasonal.test_start` | `"1960-01-01"` | Dataset 2: train trước mốc này, test từ mốc này đến hết chuỗi (`1960-12-01`) |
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
- **Tệp ghi:** Chỉ dataset 1 được ghi vào `data/raw/<filename>` của Lab 2 (bản gốc, không sửa). Dataset 2 đọc tại `datasets.dataset2.path`. Các thư mục `data/` bị `.gitignore` bỏ qua.

### 2.3 `metrics`

- **Đầu vào:** hai mảng cùng độ dài: giá trị thực `y_true`, giá trị dự báo `y_pred`.
- **Đầu ra:** `dict` `{"mae": float, "rmse": float, "mape": float}`; MAPE tính theo phần trăm.

### 2.4 `artifact_io`

- **Đầu vào:** số bài, tên bài, đối tượng cần lưu (`Figure`, `DataFrame`, `dict`).
- **Đầu ra:** tệp trong `results/exercise_<N>_<tên>/`: `NN_<mô tả>.png`, `<tên>.csv`, `summary.json`.

---

## 3. EXECUTION PIPELINE

```text
config/config.yaml ──► config_loader ──► data_loader ──► (series cho các phase sau)
                                      └► metrics, artifact_io (được gọi từ notebook của từng bài)
```

Lệnh kiểm tra phase (từ gốc repo):

```bash
python -m pytest src/lab/lab_2/__tests__ -q
```

---

## 4. TECHNICAL SPECIFICATION & EDGE CASES

**Công thức chỉ số** (n là số điểm test):

- `MAE = mean(|y − ŷ|)`
- `RMSE = sqrt(mean((y − ŷ)²))`
- `MAPE = mean(|y − ŷ| / |y|) × 100`

**Quy tắc kỹ thuật:**

- Dataset 1 dùng cache-first: chỉ tải khi `data/raw/<filename>` chưa tồn tại. Dataset 2 luôn đọc file gốc Lab 1.
- Tải về file tạm `<tên>.part`, đủ dung lượng mới đổi tên thành file chính; tải dở dang thì xoá file tạm và báo lỗi rõ ràng. Tránh để lại file hỏng bị coi là đã có.
- Đặt `User-Agent` tường minh khi tải; số lần thử lại và thời gian chờ lấy từ `download.*` trong config.
- Chuyển cột ngày về `DatetimeIndex` bằng định dạng khai báo trong config (dataset 1: `%Y-%m-%d`, dataset 2: `%Y-%m`), sau đó `asfreq("MS")`.

**Edge case cần xử lý:**

| Tình huống | Hành vi mong đợi |
|---|---|
| Dataset 1 chưa có cache và không có mạng | Báo lỗi nêu rõ file nào thiếu và link cần tải; không tạo file rỗng. |
| Thiếu file gốc dataset 2 | Báo đường dẫn thiếu và hướng dẫn chuẩn bị AirPassengers theo [README Lab 1](../../../../src/lab/lab_1/README.md). |
| Cột ngày không parse được, trùng ngày, thiếu tháng hoặc có `NaN` | Báo lỗi, không tự nội suy trong hạ tầng. |
| Số quan sát khác giá trị kỳ vọng (204 / 144) | Báo lỗi rõ, vì đây là dấu hiệu dữ liệu đầu vào sai hoặc thiếu. |
| `y_true` có giá trị bằng 0 | `metrics` ném `ValueError` ở MAPE, không trả về `inf`. |
| `y_true`, `y_pred` khác độ dài | Ném `ValueError`. |
| Thiếu khóa trong `config.yaml` | Ném lỗi nêu tên khóa thiếu. |

---

## 5. ASSOCIATED LINKS

- Plan overview: [`LAB2-PLAN.MD`](../../plan_overview/lab2/LAB2-PLAN.MD).
- Phase kế tiếp: [`PHASE_01_ARIMA_DATASET1.md`](PHASE_01_ARIMA_DATASET1.md), [`PHASE_02_SARIMA_ADVANCED.md`](PHASE_02_SARIMA_ADVANCED.md), [`PHASE_03_FINAL_REPORT.md`](PHASE_03_FINAL_REPORT.md).
- Khung thư mục Lab 2: [`src/lab/lab_2/README.md`](../../../../src/lab/lab_2/README.md).
- Plan before process cho phase này (sẽ tạo): `docs/plan/plan_before_process/lab2/`, theo Rule 014 của [`rule_code.md`](../../../../docs/rule_for_human&AI/rule_code/rule_code.md).
