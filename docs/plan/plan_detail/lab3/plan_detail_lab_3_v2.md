# Lab 3 · Kế hoạch triển khai dự báo phụ tải AEP

<div align="center">
<p>⚡ <strong>TIME-SERIES</strong>　·　🟤 Bronze → ⚪ Silver → 🟡 Gold　·　🔒 <strong>Test đóng băng</strong></p>
<p><strong>PLAN DETAIL　/　V2.0</strong>　 ·　 02/01/2027　 ·　 Dự báo 1 giờ và 24 giờ</p>
</div>

> **Quyết định chính.** Đo chênh lệch MAE theo MW giữa XGBoost và Persistence trên cùng các giờ đích. Chọn cấu hình bằng CV trên gold/split/train, đánh giá sau khóa trên gold/split/val. Test Bronze không tham gia bất kỳ bước nào sau khi niêm phong.

**Căn cứ** · Ảnh đề Lab 3, `plan_overview_lab_3_v2.md`, `machine_learning_pipeline&rule.md` và yêu cầu chia hai lần. Bản này thay hướng dẫn triển khai V1.0. Đây là kế hoạch cùng mã tham chiếu, chưa phải repo đã chạy. Quy tắc không mở test của Lab được ưu tiên hơn bước chấm test trong quy trình ML tổng quát.

| Điểm cần tìm | Vị trí | Tiêu chí hoàn thành |
|---|---|---|
| Dữ liệu được đi đâu? | §01–03 | Hai vùng quyền Bronze, biên nhận công bố, không truy cập lại test |
| Tạo mẫu thế nào? | §04–06 | Lưới giờ và cờ thiếu, bảng X/y, lần chia thứ hai, fold |
| Chọn mô hình ra sao? | §07–09 | EDA phân tích, Persistence, E00–E07, kiểm đường dự báo, model khóa |
| Đánh giá và báo cáo | §10–11 | Điểm validation, lỗi, gain, notebook, câu trả lời |
| Kiểm thử và phục hồi | §12–14 | T01–T15, ma trận yêu cầu, giới hạn và thứ tự chạy lại |

## 01　🧭 Hợp đồng dữ liệu và thứ tự thực thi

### 2.1　5W1H và bản chất dữ liệu

| Câu hỏi | Trả lời cho Lab 3 |
|---|---|
| What · Dự báo gì? | Phụ tải thực AEP_MW ở giờ đích, biến liên tục. Không gán lớp cao/thấp để thay bài toán chính |
| Why · Vì sao? | Kiểm tra giá trị bổ sung của học máy so với số đo gần nhất, đặc biệt vào các giờ biến động lớn |
| Who · Ai dùng? | Người làm Lab kiểm chứng phương pháp. Nhóm vận hành phụ tải là tình huống ứng dụng minh họa |
| Where · Phạm vi? | Một chuỗi AEP của PJM. Không suy rộng kết quả cho toàn bộ các vùng |
| When · Thời điểm? | Phát hành sau khi biết số đo giờ T, mục tiêu chính T+1, mở rộng T+1…T+24 |
| How · Cách kiểm chứng? | Lag và rolling nhân quả → CV mở rộng trong train con → khóa mô hình → chấm validation cố định |

<table>
<tr><th colspan="2">📖 P00–P01　Đọc đề → xác định 5W1H → cấu hình → kiểm môi trường</th></tr>
<tr><td colspan="2" align="center">↓<br>📥 <strong>P02</strong>　AEP_hourly.csv → kiểm khóa giờ → sắp tăng → chia 80/20 lần 1</td></tr>
<tr><td align="center">🟤 <strong>bronze/train</strong> · 80% đầu<br>↓</td><td align="center">🔒 <strong>bronze/test</strong> · 20% cuối<br>Đóng băng ngay · kết thúc nhánh</td></tr>
<tr><td align="center">🔎 <strong>P03</strong>　EDA chất lượng và preprocessing<br>↓<br>⚪ <strong>silver/train</strong></td><td>Chỉ kiểm tra và biến đổi xác định trước. Không ước lượng ngưỡng từ toàn bộ train ngoài.</td></tr>
<tr><td align="center">🧩 <strong>P04</strong>　Processing → lag, rolling, nhãn, cờ<br>↓<br>🟡 <strong>gold/train</strong></td><td>Giữ nguyên lưới và mốc giờ. Ghi xong, xác nhận, đọc lại rồi mới chia.</td></tr>
<tr><td colspan="2" align="center">↓<br>✂️ <strong>P05</strong>　Sắp tăng theo giờ đích → chia 80/20 lần 2</td></tr>
<tr><td align="center">🟢 <strong>gold/split/train</strong> · 80% đầu<br>P06–P08 · EDA phân tích → CV → chọn X và tham số → fit → khóa</td><td align="center">🟠 <strong>gold/split/val</strong> · 20% cuối<br>Giữ riêng đến khi khóa → P09 · đánh giá một bước và 24 bước</td></tr>
<tr><td colspan="2" align="center">↓<br>📦 <strong>P10</strong>　So sánh, phân tích lỗi, giải thích, trả lời đề, kiểm tra và xuất báo cáo</td></tr>
</table>

### Ranh giới đọc và ghi

Mọi đường dẫn dữ liệu dưới đây tính từ `ROOT/data/lab_3/`. Mỗi phiên bản dùng một thư mục dữ liệu độc lập, không ghi đè phiên bản đã niêm phong. Tệp kết quả đặt riêng trong `ROOT/artifacts/lab_3/<run_id>/`.

| Bước | Chỉ đọc | Được ghi | Điều bị chặn |
|---|---|---|---|
| Khởi tạo một lần | raw/AEP_hourly.csv | bronze/train/AEP_hourly.csv, bronze/test/AEP_hourly.csv và manifest ngoài nhánh test | Tạo lag, EDA giá trị, học tham số trước lần chia đầu |
| EDA kỹ thuật, làm sạch | bronze/train | silver/train/hourly.parquet và nhật ký train | Mở raw thay thế đường dẫn train, dựng lưới kéo dài vào test |
| Tạo đặc trưng | silver/train | gold/train/samples.parquet và schema | Thống kê học trên toàn bộ dữ liệu, xóa hàng trước khi chia |
| Chia lần 2 | gold/train đã ghi xong | gold/split/train/samples.parquet, gold/split/val/samples.parquet | Chia lại theo số lag hoặc điểm số, lọc NaN rồi mới chia |
| Phát triển | gold/split/train | CV, EDA phân tích, lựa chọn và mô hình khóa | Đọc Gold cha, Silver, Bronze, val, raw |
| Đánh giá | Mô hình khóa, lịch sử cuối gold/split/train và gold/split/val theo quy tắc giờ | Bảng dự báo, điểm validation, phân tích | Fit, chỉnh tham số, dùng số thực sau gốc trong multi-step |
| Báo cáo | Manifest công khai của lần chạy và kết quả được phép | Notebook, hình, tóm tắt, kiểm chứng | Chạy lại pipeline ngầm, đọc trực tiếp dữ liệu đóng băng |

**Cơ chế bảo vệ.** Chạy bước ingest bằng tiến trình riêng. Phát triển dùng danh sách đường dẫn cho phép theo stage, ưu tiên chỉ gắn các tệp cần thiết vào môi trường chạy. Chặn đường dẫn vượt thư mục qua symlink, cấm quét đệ quy data root. Quyền chỉ đọc vẫn cho phép xem test nên phải chặn cả đọc. Sau khi đóng băng không dùng head, stat, đếm hàng, tái băm, sao chép, kiểm tra phân phối, dự báo hoặc ghi lại test. Chỉ dùng biên và số lượng đã ghi ở thời điểm chia. Không tạo nhánh test dưới Silver hay Gold, kể cả thư mục trống, cache, tệp chuyển đổi tạm hoặc đường dẫn liên kết.

### Cây dữ liệu sau khi hoàn tất hai lần chia

```text
data/lab_3/
├── raw/AEP_hourly.csv
├── bronze/
│   ├── train/AEP_hourly.csv
│   └── test/AEP_hourly.csv
├── silver/
│   └── train/hourly.parquet
└── gold/
    ├── train/samples.parquet
    └── split/
        ├── train/samples.parquet
        └── val/samples.parquet
```

**Phân biệt hai đường dẫn dễ nhầm.** gold/train là bảng cha chứa cả thời kỳ val. gold/split/train mới là đầu vào để phát triển mô hình. Không huấn luyện trực tiếp trên bảng cha.

### Ba khái niệm cần tách rõ trong mã

| Tên trong mã | Dữ liệu | Hành động cho phép |
|---|---|---|
| outer_train | bronze/train, sau đó silver/train và gold/train | Chỉ kiểm kỹ thuật, áp quy tắc cố định và tạo đặc trưng nhìn lùi. Chưa học tham số |
| inner_train | gold/split/train | Tạo fold FIT và CV_VALID. Dùng CV_VALID để so sánh, chọn đặc trưng, tuning. Fit lại trên inner_train khi đã chọn |
| holdout_val | gold/split/val | Chỉ chấm cấu hình khóa. Không dùng làm eval_set, chọn p hay chọn ngưỡng. Không báo điểm này như điểm test |

**Một dòng dự báo** có `origin=T`, `target_time=t`, `horizon=h` và t = T + h giờ. Ở chế độ một bước, t là index của dòng supervised và lag_k tại t lấy y[t−k]. Ở chế độ nhiều bước, mỗi dự báo sau T chỉ dùng lịch sử thật đến T và các giá trị do model vừa sinh. Giả định số đo có sẵn ngay sau giờ T. Nếu nguồn công bố trễ phải điều chỉnh lịch phát hành và lag trước khi chạy.

<details>
<summary><strong>🧠 Bảng tra 21 bước ML từ A đến U và cách áp dụng</strong></summary>

Sơ đồ A–U là khung tư duy. Lịch chạy theo §01 và §11 và nguyên tắc an toàn ở §14, §18, §21 của file quy tắc. Bước bảo vệ test đặt trước mọi EDA giá trị. Chốt metric và fold trước khi chạy tìm kiếm.

| Mã | Nội dung trong pipeline | Cách áp dụng, phạm vi và đầu ra |
|---|---|---|
| A | Define problem | 5W1H ở §02. Ghi tần suất, độ trễ công bố, đơn vị và mục tiêu một bước |
| B | Core nature | Hồi quy có giám sát trên quan sát phụ thuộc thời gian. Kiểm chất lượng nhãn và giờ đo |
| C | Data geometry | P03 kiểm cấu trúc train ngoài. P06 khảo sát phân phối và quan hệ trên train con. Lưu bảng, hình và nhận xét |
| D | Missing và outlier | Mất giờ khác mất số đo. Giữ lưới và cờ. Ngưỡng học được chỉ fit trong phần fit của từng fold |
| E | Scaling | Không scale mặc định với cây, RF hoặc hồi quy tuyến tính thông thường ở đây. Nếu thử scaler, fit lại từng fold và lưu cùng model |
| F | Encoding, số chiều | Không có biến phân loại trong X. Không mã hóa timestamp. Đo chi phí và số cột khi tăng p |
| G | Mất cân bằng | Đỉnh tải là vùng đích hiếm của hồi quy. Báo tần suất và lỗi vùng đỉnh. Không SMOTE, stratify hay cân bằng lớp |
| H | Feature engineering | Lag, rolling lùi và nhãn theo giờ đích. Kiểm thay đổi tương lai không làm đổi X quá khứ |
| I | Chống leakage | Hai lần chia vật lý, giới hạn đọc từng giai đoạn. Phân biệt phép biến đổi cố định với thao tác fit |
| J | Chiến lược chia | Chọn chronological split và TimeSeriesSplit. Loại random split, StratifiedKFold và KFold thông thường |
| K | Baseline | Một quy tắc Persistence ở mọi fold và validation. Lưu chênh lệch MAE theo MW |
| L | No Free Lunch | XGB học ngưỡng và tương tác, LR đối chứng tuyến tính, RF trung bình hóa cây. Không mặc định XGB thắng |
| M | Bias và variance | So MAE fit với MAE ngoài fold, độ phân tán qua fold và thay đổi theo độ sâu. Phân biệt bias dự báo có dấu với bias mô hình |
| N | Tuning | Tìm kiếm lưới nhỏ, seed cố định. Random và Bayesian không cần cho 8 tổ hợp |
| O | Metric | MAE chính, RMSE và bias phụ, báo n và độ phủ. Không dùng Accuracy, F1 hoặc ROC cho nhãn MW |
| P | CV | Cửa sổ fit mở rộng theo thời gian trên train con. Lưu từng fold và mean ± std |
| Q | Thực nghiệm | Mỗi so sánh thay một yếu tố. Khi đổi cả bộ rolling thì chỉ kết luận về cả bộ, tách thêm mean/std để quy kết riêng |
| R | Bất định | Chênh lệch lỗi ghép cặp, khoảng tin cậy theo khối khi đủ dữ liệu. Không giả định các giờ độc lập |
| S | Phân tích lỗi | So theo giờ, ngày, đỉnh và chân trời. Ưu tiên nhóm có tần suất × mức nghiêm trọng cao |
| T | Giải thích | Gain theo lag và độ ổn định toàn cục. Lần ngược một dự báo lỗi về đầu vào. SHAP cục bộ là tùy chọn |
| U | Cải tiến | Lưu giả thuyết, sửa một yếu tố, kiểm lại trên train con. Không quay sang test khi val không như kỳ vọng |

</details>

## 02　🏗️ P00 · Khởi tạo kiến trúc và giao diện

**Đích** · `/TOTAL_LAB-PARACTICE_TIME_SERIES/src/lab/lab_3`. Giữ nguyên PARACTICE. Gọi thư mục này là LAB và gốc repo là ROOT. Kiểm tra trên máy thực trước khi tạo, không tự tạo đường dẫn tuyệt đối ở thư mục hệ thống. Đọc AGENTS.md, README, quy tắc dependency, test và .gitignore hiện hành. Kiểm kê bằng `git status --short`, `git rev-parse --show-toplevel` và danh sách file. Giữ thay đổi đang có.

### Cây triển khai mục tiêu

```text
lab_3/
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── __tests__/
│   ├── .gitkeep
│   ├── README.md
│   ├── test_lab_contract.py
│   └── test_end_to_end.py
├── config/
│   ├── README.md
│   ├── lab_3.yaml
│   └── __tests__/
│       ├── .gitkeep
│       ├── README.md
│       └── test_lab_config.py
├── notebook/
│   ├── README.md
│   ├── lab_3_energy_forecasting.ipynb
│   └── __tests__/
│       ├── .gitkeep
│       ├── README.md
│       └── test_notebook_execution.py
└── src/
    ├── README.md
    ├── __init__.py
    ├── run_lab.py
    ├── __tests__/
    │   ├── .gitkeep
    │   ├── README.md
    │   └── test_entrypoint.py
    ├── domain/
    │   ├── README.md
    │   ├── __init__.py
    │   ├── forecast_spec.py
    │   ├── lag_features.py
    │   ├── rolling_features.py
    │   ├── error_metrics.py
    │   └── __tests__/
    │       ├── README.md
    │       ├── test_lag_features.py
    │       ├── test_rolling_features.py
    │       └── test_error_metrics.py
    ├── application/
    │   ├── README.md
    │   ├── __init__.py
    │   ├── profile_train.py
    │   ├── verify_run.py
    │   ├── ports.py
    │   ├── build_samples.py
    │   ├── split_timeline.py
    │   ├── evaluate_folds.py
    │   ├── tune_xgboost.py
    │   ├── forecast_one_step.py
    │   ├── forecast_recursive.py
    │   ├── run_experiments.py
    │   └── __tests__/
    │       ├── README.md
    │       ├── test_two_splits.py
    │       ├── test_profile_train.py
    │       ├── test_verify_run.py
    │       ├── test_samples.py
    │       ├── test_split_timeline.py
    │       ├── test_forecast_recursive.py
    │       └── test_model_selection.py
    ├── infrastructure/
    │   ├── README.md
    │   ├── __init__.py
    │   ├── read_config.py
    │   ├── freeze_bronze.py
    │   ├── stage_access.py
    │   ├── layer_store.py
    │   ├── read_aep.py
    │   ├── audit_hours.py
    │   ├── align_hours.py
    │   ├── write_artifacts.py
    │   ├── __tests__/
    │   │   ├── README.md
    │   │   ├── test_stage_access.py
    │   │   ├── test_read_aep.py
    │   │   ├── test_align_hours.py
    │   │   └── test_artifacts.py
    │   └── models/
    │       ├── README.md
    │       ├── __init__.py
    │       ├── naive.py
    │       ├── linear_regression.py
    │       ├── random_forest.py
    │       ├── xgboost_regressor.py
    │       └── __tests__/
    │           ├── README.md
    │           └── test_model_interfaces.py
    └── reporting/
        ├── README.md
        ├── __init__.py
        ├── write_summary.py
        ├── error_analysis.py
        ├── plot_series.py
        ├── plot_forecasts.py
        ├── plot_errors.py
        ├── rank_features.py
        ├── build_tables.py
        └── __tests__/
            ├── README.md
            └── test_reporting.py
```

**Chiều phụ thuộc.** Domain đứng độc lập. Application dùng domain và các giao diện trong ports. Infrastructure hiện thực giao diện, reporting tiêu thụ bảng kết quả. Điểm vào lắp các thành phần, notebook gọi cùng luồng. Dùng hàm thuần cho tác vụ không trạng thái. Chỉ tạo class khi cần giữ trạng thái model hoặc tập hợp cấu hình có kiểm tra.

**Quy ước tên.** Dùng snake_case, tệp hành động đặt theo động từ và đối tượng, mỗi tệp có một trách nhiệm chính. Tránh gom xử lý vào utils.py, helpers.py hoặc một class Lab3. Mỗi `__init__.py` chỉ xác định package hoặc xuất giao diện ổn định. Mỗi test đặt tên theo hành vi, ví dụ `test_lag_24_uses_exact_previous_day`.

**Mẫu README ở từng tầng.** Nêu mục đích, danh sách file, đầu vào/đầu ra và đơn vị, ví dụ gọi từ gốc, phụ thuộc được phép, trường hợp lỗi, lệnh kiểm thử. README của `__tests__` mô tả tình huống, dữ liệu giả, kết quả kỳ vọng và cách chạy riêng. README gốc có thêm link dữ liệu, sơ đồ, cài đặt, quy ước giờ, seed, cách tái lập và bảng liên kết với đề.

| File | Hàm cần có, đầu vào → đầu ra |
|---|---|
| src/application/split_timeline.py | split_bronze(order_keys), split_gold(target_times), make_cv_folds(inner_index). Ba hàm riêng, không cắt lại khi gọi model |
| src/infrastructure/freeze_bronze.py | publish_once(rows, boundaries) ghi cả hai phần một lần và trả biên nhận. Không cung cấp hàm mở lại test |
| src/infrastructure/stage_access.py | allowed_inputs(stage) và resolve_input(stage, key) kiểm đường dẫn thực trước khi mở tệp |
| src/infrastructure/layer_store.py | write_new, read_allowed, validate_schema. Ghi tạm đúng phạm vi, xuất bản nguyên tử và ghi phiên bản |
| src/application/profile_train.py | audit_structure và describe_inner_train tách kiểm tra chất lượng khỏi quyết định phân tích |
| src/application/verify_run.py | Đối chiếu schema, nguồn, mốc chia, số cặp, dự báo, metric và truy cập theo biên nhận |
| src/reporting/error_analysis.py | summarize_groups và paired_deltas từ kết quả CV hoặc validation, tách rõ protocol |
| `src/infrastructure/__tests__/test_stage_access.py` và `src/application/__tests__/test_two_splits.py` | Dữ liệu giả và bộ theo dõi thao tác mở tệp. Không chạy kiểm thử vào dữ liệu thật |

### Hợp đồng lập trình dùng chung

Trong `domain/forecast_spec.py` dùng dataclass bất biến cho FeatureSpec và ForecastSpec. Trong `application/ports.py` định nghĩa các kiểu dữ liệu chuyển giữa bước và Protocol cho dịch vụ bên ngoài. Không biến file ports thành nơi chứa xử lý.

| Kiểu | Trường bắt buộc và bất biến |
|---|---|
| FeatureSpec | name, lags, windows, ddof. Các lag là tuple số nguyên dương duy nhất. windows rỗng cho bản chỉ lag. history_hours là max của lag và cửa sổ |
| ForecastSpec | frequency, primary_horizon, recursive_hours, origin_stride_hours. Một đơn vị trễ là một giờ trên trục đã chốt |
| HourlyData | series float64 với DatetimeIndex đều, tăng, duy nhất. flags cùng index. Các giá trị không dùng được là NaN, lý do nằm trong flags |
| Samples | X DataFrame, y Series, valid Series boolean, spec. Cả ba giữ index đầy đủ cho đến khi lấy mẫu từng fold |
| Fold | fold_id, fit_start, fit_stop, val_start, val_stop theo khoảng trái đóng, phải mở. Tất cả là giờ đích |
| Regressor | fit(X, y) và predict(X) trả vector độ dài số hàng. Adapter XGB bổ sung gain_by_feature() dùng booster thật |
| ModelFactory | create(model_id, params, seed) trả instance mới. Không dùng lại model đã fit giữa hai fold |
| ArtifactStore | write_table, write_json, save_model, commit, fail. Nhận đường dẫn tương đối trong run, từ chối ghi đè run đã hoàn thành |
| RunResult | run_id, stage, status, output_dir, paths, failures. Lỗi phải có phase, tệp liên quan và lý do |

Các chữ ký trong bảng là giao diện cần viết. Các khối Python dưới đây minh họa phần có thể kiểm riêng bằng dữ liệu giả, không phải mã nguồn đầy đủ của repository.

**Kiểu cần bổ sung** · BronzeReceipt chứa dataset_version, source_hash, n_source, requested_cut, actual_cut, n_train, n_test, train_end, test_start và trạng thái sealed. GoldReceipt có n_grid, cut, train_end, val_start, schema_id, inner_train_id, val_id. StageContext giữ stage và các tài nguyên cho phép. Selection là cấu hình khóa, không chứa dữ liệu thô. Không truyền đường dẫn test trong đối tượng dùng chung.

## 03　⚙️ P01–P02 · Môi trường, cấu hình và chia Bronze

### P01 · Dựng môi trường

Ưu tiên môi trường và lockfile sẵn có. Nếu repo chưa quy định, dùng Python 3.11. Từ LAB tạo requirements.txt gồm pandas, numpy, scikit-learn, xgboost, matplotlib, PyYAML, joblib, pyarrow, scipy. requirements-dev.txt gồm pytest, jupyterlab, ipykernel, nbformat, nbclient. Ghi phiên bản thực sau khi kiểm tra tương thích. Không cài gói trong cell notebook.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pip check
python -m ipykernel install --user --name lab3-aep --display-name "Lab 3 · AEP"
python -c "import sys, pandas, numpy, sklearn, xgboost, yaml, joblib, matplotlib; print(sys.executable)"
```

Windows PowerShell dùng `py -3.11 -m venv .venv` và `.\.venv\Scripts\Activate.ps1`. Kiểm tra sys.executable của notebook trùng với interpreter trên. Nếu lỗi import, cài bằng đúng interpreter và kiểm tra lại trước khi debug model.

**File config/lab_3.yaml** giữ nguyên mặc định của Overview. Dùng một nguồn tham số cho CLI và notebook.


```yaml
project: lab_3
seed: 42
paths:
  data_root: ../../../data/lab_3
  raw_csv: ../../../data/lab_3/raw/AEP_hourly.csv
  outputs: ../../../artifacts/lab_3
data:
  datetime: Datetime
  target: AEP_MW
  frequency: 1h
  clock: source_labels
  ambiguous_hours: mask
  missing: keep_grid_mask_invalid_rows
features:
  base_lags: [1, 2, 3, 24, 168]
  p_grid: [1, 3, 6, 12, 24, 48, 168]
  windows: [6, 24, 168]
  std_ddof: 1
split:
  bronze_train_fraction: 0.80
  gold_train_fraction: 0.80
  shuffle: false
  freeze_test: true
  cv_source: gold/split/train
  n_splits: 5
  validation_hours: 672
  gap_hours: 0
forecast:
  primary_horizon: 1
  recursive_hours: 24
  origin_stride_hours: 24
models:
  baseline: persistence
  linear: {fit_intercept: true}
  xgb: {objective: "reg:squarederror", n_estimators: 300, max_depth: 6, learning_rate: 0.05, tree_method: hist, n_jobs: 2}
  rf: {n_estimators: 200, max_depth: 16, min_samples_leaf: 2, n_jobs: 2}
search:
  n_estimators: [200, 400]
  max_depth: [3, 6]
  learning_rate: [0.03, 0.1]
selection:
  primary: MAE
  secondary: RMSE
  importance: gain
```

| File và lời gọi dự kiến | Việc cần code | Verify và sửa |
|---|---|---|
| infrastructure/read_config.py · load_config(path) | Dùng yaml.safe_load, kiểm khóa bắt buộc và khóa lạ, hợp nhất tham số chỉ khi được khai báo. LAB = path.resolve().parent.parent. Chỉ ghép paths với LAB ở mức chuỗi, chưa truy cập tệp dữ liệu | Chạy cùng file từ hai thư mục làm việc phải ra cùng đường dẫn. Sai thì bỏ phụ thuộc cwd |
| domain/forecast_spec.py · validate_specs(cfg) | Từ chối lag 0, trùng, âm, window ≤ ddof, một trong hai tỷ lệ khác 0,80, shuffle khác false, freeze_test khác true, cv_source khác gold/split/train hoặc baseline khác persistence, tần suất khác 1h. Bản này hỗ trợ h chính = 1, gap = 0, stride > 0 | Báo tên khóa, giá trị và điều kiện. Nếu cần hỗ trợ gap khác 0, cập nhật đồng thời cách chia và lịch phát hành |
| src/run_lab.py · main(argv) | argparse nhận --config, --stage và --selection cho validate. Kiểm đường dẫn, tạo store, truyền factory và cfg vào run_experiments.py | Thiếu selection khi validate phải dừng trước khi đọc giá trị holdout. main trả 0 khi hoàn thành, khác 0 khi lỗi |
| infrastructure/write_artifacts.py · begin_run(stage, cfg) | Tạo run_id từ thời điểm, stage và mã cấu hình. Ghi trạng thái running, bản config đã giải, Python, dependencies, seed, phiên bản mã nếu có | Không trùng thư mục. Dùng file tạm cùng hệ thống tệp rồi đổi tên khi hoàn tất. Đánh dấu failed nếu ghi dở |

### 3.1　Ràng buộc truy cập theo stage

**Thứ tự bắt buộc trong run_lab.py** · parse_args → đọc cấu hình thuần → kiểm stage, khóa và biên nhận → cấp đúng tài nguyên → chạy use case → xác nhận đầu ra → ghi trạng thái. Không gọi exists, resolve, stat hoặc glob trên mọi đường dẫn YAML lúc khởi động. Chỉ xử lý đường dẫn sau khi kiểm quyền theo khóa logic. Khi đã có biên nhận Bronze, từ chối ingest trước mọi thao tác chạm nguồn.

Trong `stage_access.py`, dùng bảng quyền bên dưới cho các tập dữ liệu. Các manifest và model có danh sách riêng, gắn với đúng run_id. Không nhận đường dẫn trực tiếp từ notebook. Không cho phép bất kỳ stage nào đọc bronze/test, kể cả lúc ghi. Đoạn ví dụ chỉ kiểm quyền logic, không thay cho quyền hệ điều hành.

```python
READ_DATA = {
    "ingest": {"raw"},
    "silver": {"bronze/train"},
    "gold": {"silver/train"},
    "split-gold": {"gold/train"},
    "develop": {"gold/split/train"},
    "validate": {"gold/split/train", "gold/split/val"},
    "report": set(),
}

def allow_read(stage, key, sealed, locked=False):
    if stage not in READ_DATA or key not in READ_DATA[stage]:
        raise PermissionError((stage, key))
    if (stage == "ingest" and sealed) or (stage != "ingest" and not sealed):
        raise PermissionError("Sai trạng thái Bronze")
    if stage == "validate" and not locked:
        raise PermissionError("Chưa khóa mô hình")
    return key
```

**Thực thi thật.** Tách tiến trình ingest khỏi tiến trình xử lý. Chỉ mount đường dẫn được phép, chặn symlink và alias ra ngoài thư mục cấp cho stage. Sau ingest không cấp quyền raw hay test. Lớp kiểm tra cần chặn trước I/O. Với develop chỉ cấp gold/split/train, không cấp thư mục cha gold/train. Với validate chỉ cấp thêm val và model khóa. Report chỉ cần artifacts đã duyệt. Kiểm quyền ghi riêng cho từng stage ở §01, cấm tự ghi từ notebook. Nếu không cách ly được bằng quyền hệ thống, ghi rõ giới hạn và không tuyên bố đã xác minh cách ly.

### P02 · B01, B04 · Chuẩn bị nguồn và chia lần thứ nhất

**Điều kiện cho toàn bộ P02 kể cả tải nguồn** · Chỉ chạy khi chưa có biên nhận và không có dấu ghi dở.

Mở [Hourly Energy Consumption trên Kaggle](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption?select=AEP_hourly.csv). Theo đề, dữ liệu PJM có tần suất giờ trong hơn 10 năm. Lab dùng riêng vùng AEP, đại lượng phụ tải MW. Không đổi đơn vị sang MWh.

1. Kiểm đúng chủ sở hữu robikscube. Tải AEP_hourly.csv hoặc giải nén riêng tệp này từ ZIP. Không chọn PJME hoặc tệp tổng hợp. Không đưa thông tin đăng nhập vào notebook.
2. Đặt tại `ROOT/data/lab_3/raw/AEP_hourly.csv`. Nếu đã có, so mã SHA-256. Bản khác nội dung phải giữ riêng, cập nhật config và tạo run mới. Kiểm tra ignore ở ROOT vì .gitignore trong LAB không quản lý data và artifacts bên ngoài.
3. Trong `read_aep.py`, viết `inspect_source(path) → source_manifest`. Kiểm tồn tại, kích thước dương, chữ ký nội dung hợp CSV, không phải HTML/ZIP. Đọc hash theo khối. Ghi URL, tên, phiên bản nếu có, thời điểm lấy nếu biết, thời điểm kiểm, bytes, SHA-256 và header.
4. Viết `read_raw(path, cfg) → DataFrame`. Đọc trước header thật, phát hiện tên cột trùng trước khi parser đổi tên. Đọc hai trường dạng chuỗi để phân biệt thiếu và lỗi parse. Ghi source_row theo thứ tự bản ghi. Xác nhận Datetime và AEP_MW. Lưu danh sách cột dư, không đưa chúng vào mô hình.

Chạy các thao tác nguồn trên đúng một lần. Giữ nguyên nội dung MW khi chia, đọc chuỗi với keep_default_na=False để tránh tự biến đổi ký hiệu thiếu. Chỉ parse bản sao khóa giờ. Nếu timestamp thiếu, lệch phút hoặc format không xác minh được, dừng trước công bố. Không bỏ dòng tùy ý. Không tự gán múi giờ. Giữ source_row làm khóa kiểm đếm trong bộ nhớ. Tệp xuất chỉ có hai trường gốc. Ghi ánh xạ source_row cho phía train nếu cần truy vết.

**Hàm chia đề xuất** · Hai phiên bản dùng chung sắp xếp ổn định. Bronze cho phép giờ trùng trong cùng phía. Gold yêu cầu lưới duy nhất. Trong ví dụ, cột order_time đã được parse trước khi gọi. Dùng phép chia nguyên để xử lý chính xác trường hợp sát biên.

```python
import pandas as pd
import numpy as np

def ordered_split(frame, key, *, gold=False):
    t = frame[key]
    if not pd.api.types.is_datetime64_any_dtype(t) or t.isna().any():
        raise ValueError("Khóa giờ chưa hợp lệ")
    a = frame.sort_values(key, kind="stable")
    hours = pd.DatetimeIndex(a[key])
    n = len(a)
    if n < 2:
        raise ValueError("Cần hai phần không rỗng")
    if gold and not hours.equals(pd.date_range(hours[0], periods=n, freq="1h")):
        raise ValueError("Gold phải liên tục, không trùng")
    wanted = 4 * n // 5
    cut = wanted
    if hours[cut-1] == hours[cut]:
        left = hours.searchsorted(hours[cut], side="left")
        right = hours.searchsorted(hours[cut], side="right")
        choices = [int(i) for i in (left, right) if 0 < i < n]
        if not choices:
            raise ValueError("Không tách được nhóm cùng giờ")
        cut = min(choices, key=lambda i: (abs(i-wanted), i))
    if not hours[cut-1] < hours[cut]:
        raise ValueError("Biên thời gian không nghiêm ngặt")
    return a.iloc[:cut].copy(), a.iloc[cut:].copy(), (wanted, cut)
```

**Gọi trong split_timeline.split_bronze.** Truyền danh sách khóa giờ và source_row, sau đó chọn dòng gốc theo thứ tự các ID trả về. Kiểm giao ID rỗng, hợp đúng toàn bộ ID, tổng số hàng, hàng trước biên có giờ nhỏ hơn hàng sau biên. Nếu mốc 80% rơi giữa nhóm trùng giờ, chọn biên gần nhất, hòa chọn phía ít dòng train hơn. Lưu tỷ lệ thực. Không tính EDA phụ tải trước bước này.

**Công bố một lần qua freeze_bronze.publish_once.** Tạo dấu đang ghi độc quyền bên ngoài hai nhánh. Kiểm tra trước trong bộ nhớ, ghi hai tệp theo dòng vào vùng chuẩn bị được bảo vệ trên cùng hệ thống tệp, theo dõi số dòng và hash khi ghi, flush và đóng. Xuất bản cả thư mục Bronze mới qua đổi tên nguyên tử khi đích chưa tồn tại. Đặt trạng thái sealed ở biên nhận ngoài Bronze. Không đọc lại test để kiểm tra. Nếu lỗi giữa chừng hoặc không chắc việc công bố đã xảy ra, trạng thái blocked, ngăn chạy lại tự động. Không tự xóa bản đã xuất, không mở test để phục hồi. Tiến trình sau chỉ tin biên nhận thành công và tài nguyên được cấp.

## 04　🔎 P03 · B01 · Từ bronze/train đến silver/train

**Đầu vào** · Chỉ bronze/train/AEP_hourly.csv. Đối chiếu với phần train trong BronzeReceipt. P03 được phép mô tả cấu trúc, khóa, lỗi và missing. Không học ngưỡng hay chọn feature vì đoạn này chứa cả val tương lai.

| Thứ tự gọi | Input và xử lý | Output, kiểm tra và khắc phục |
|---|---|---|
| 1 · audit_hours.parse_fields(bronze_train) | Giữ chuỗi gốc. Parse Datetime với format được xác minh từ file. Ép AEP_MW thành số, gắn cờ lỗi, NaN, ±inf, giá trị không dương và phút/giây lệch giờ | Ghi source_row và reason. Lỗi có hệ thống phải sửa parser, không bỏ hàng loạt. Giờ không giải được cần cách ly và báo số lượng |
| 2 · audit_hours.classify_duplicates(parsed) | Kiểm thứ tự ban đầu, nhóm timestamp lặp, phân biệt hàng lặp đã xác minh và giờ mơ hồ. So sánh các giá trị trong nhóm | Chỉ gộp dòng lặp khi có bằng chứng. Nếu không xác minh được, đánh dấu cả giờ là thiếu, giữ bản ghi gốc. Không tùy tiện lấy mean hoặc dòng cuối |
| 3 · align_hours.to_hourly(parsed, policy) | Sắp tăng ổn định, dựng pd.date_range từ giờ đầu đến giờ cuối, freq="1h", reindex sau khi index duy nhất. Phân biệt thiếu timestamp và có timestamp nhưng mất MW | Một dòng mỗi giờ. Giữ ô NaN, không nội suy hai chiều. Nếu thiếu cả mốc đầu/cuối hợp lệ thì dừng kiểm lại nguồn |
| 4 · audit_hours.summarize(hourly) | Đếm hàng thô, giờ phân biệt, số ô lưới, khoảng trống dài nhất, dòng lỗi, giờ mơ hồ, giờ hợp lệ. Tách thống kê dòng thô khỏi thống kê ô giờ | Tổng giờ hợp lệ + số giờ thiếu theo hợp các cờ = số giờ lưới. Các cờ có thể chồng nhau. Không cộng số lỗi thành số dòng loại |
| 5 · layer_store.write_new | Tạo bảng Silver có target_time, AEP_MW, observed, missing_hour, missing_value, ambiguous_hour, invalid_numeric, nonpositive, source_ref | Ghi silver/train/hourly.parquet, nạp lại trong bước xác nhận ghi. So index, schema, cờ và giá trị bằng nhau kể cả vị trí NaN |

**Giờ mùa hè và múi giờ.** Với clock=source_labels, nếu CSV không ghi offset, dùng nhãn giờ gốc. Giờ lặp chưa rõ nguyên nhân bị đánh dấu mơ hồ. Lag 24 khi đó mang nghĩa 24 ô nhãn, có thể khác 24 giờ thực quanh DST. Nếu xác minh được offset, chuẩn hóa trục bằng quy tắc có tài liệu, lưu ánh xạ nhãn cũ → mới và tính lại b. Không tự suy ra UTC. Không dùng phép xóa hàng trước shift vì sẽ nén khoảng cách.

**Định nghĩa cờ.** observed là có số thực hữu hạn và xác định được thời điểm duy nhất. missing_hour nghĩa là không có bản ghi nguồn. missing_value chỉ áp dụng khi có dòng nhưng ô MW rỗng. invalid_numeric áp dụng cho chuỗi không phải số hoặc vô hạn. Giờ trùng mơ hồ giữ một ô thiếu. nonpositive là cảnh báo, không tự xóa. Nếu chỉ có nhãn giờ địa phương thì không kết luận nguyên nhân DST chỉ từ một cặp giờ trùng.

**Hợp đồng đầu ra.** min/max của lưới lấy riêng từ Bronze train. Không kéo lưới tới giờ đầu test. Ghi data/quality.json, gap_runs.csv, rejected_hours.csv chỉ từ nhánh này. Kiểm số ô bằng độ dài lưới kỳ vọng và số ô thực cộng số ô không dùng được. Không cộng trùng các nguyên nhân. Nếu thiếu giờ thì giữ NaN để không làm lệch các lag. Không backfill, không nội suy hai phía, không tạo nhãn thay thế. Lỗi cấu trúc nguồn chưa giải quyết thì dừng, không quay lại raw sau khi đã niêm phong.

## 05　🧩 P04 · B02, B03, A01 · Tạo đặc trưng và chia X/y

### 5.1　Viết hàm theo thứ tự gọi

1. `lag_features.py · make_lags(y, lags)` trả một cột lag_k cho từng k đã khai báo, giữ tên, thứ tự và index.
2. `rolling_features.py · make_rolling(y, windows, ddof)` tính từ y dịch một giờ, cửa sổ nhìn lùi đủ w điểm. Không dùng center=True. Nếu không có rolling thì trả DataFrame cùng index, không có cột.
3. `build_samples.py · build_samples(y, spec)` ghép hai bảng theo index, xác nhận các cột duy nhất, tách nhãn, trả Samples. Cờ hợp lệ của X tách khỏi cờ nhãn để có thể dự báo giờ chưa có số thực.
4. `build_samples.common_mask(y, max_history)` kiểm đủ lịch sử 1–168 cho phép đối chứng. Dùng thêm mặt nạ tự nhiên của mỗi thiết kế để báo độ phủ. Không yêu cầu 168 giờ lịch sử khi chỉ suy luận một model đã chọn có ít lag hơn.
5. Tại P04 chỉ ghi data/feature_schema.json. Sang develop mới xuất data/supervised_preview.csv và data/coverage.csv từ train con. Schema ghi tên, dtype, thứ tự, lag, window, ddof, đơn vị MW và chỉ số giờ đích.

**Mẫu Python tham chiếu** gộp phép tính để dễ thử. Khi triển khai tách theo ba file trên. Các khối Python trong tài liệu dùng chung import theo thứ tự.

```python
import numpy as np
import pandas as pd

def design(y, lags, windows=(), ddof=1):
    idx = y.index
    if not isinstance(idx, pd.DatetimeIndex) or not len(idx):
        raise ValueError("Cần lưới giờ")
    if not idx.equals(pd.date_range(idx[0], periods=len(idx), freq="1h")):
        raise ValueError("Lưới giờ lệch, thiếu hoặc trùng")
    if not lags or min(lags) < 1 or len(set(lags)) != len(lags):
        raise ValueError("Lag không hợp lệ")
    if any(w <= ddof for w in windows) or len(set(windows)) != len(windows):
        raise ValueError("Cửa sổ không hợp lệ")
    cols = {f"lag_{k}": y.shift(k) for k in lags}
    past = y.shift(1)
    for w in windows:
        r = past.rolling(w, min_periods=w)
        cols[f"roll_mean_{w}"] = r.mean()
        cols[f"roll_std_{w}"] = r.std(ddof=ddof)
    X = pd.DataFrame(cols, index=idx)
    usable_x = np.isfinite(X).all(axis=1)
    return X, y.rename("actual_mw"), usable_x & np.isfinite(y)
```

### 5.2　Kiểm từng ô bằng một chuỗi nhỏ

Giả sử 08–12 giờ có 100, 110, 120, 140, 130 MW. Cửa sổ 3 dùng riêng cho phép thử. Không đưa 3 vào windows chính vì ví dụ này.

| Gốc | Đích | lag_1 | lag_2 | lag_3 | mean_3 | std_3 mẫu | y |
|---|---|---:|---:|---:|---:|---:|---:|
| 10h | 11h | 120 | 110 | 100 | 110,00 | 10,00 | 140 |
| 11h | 12h | 140 | 120 | 110 | 123,33 | 15,28 | 130 |

```python
toy = pd.Series([100., 110., 120., 140., 130.],
                index=pd.date_range("2026-01-01 08:00", periods=5, freq="1h"))
X, target, valid = design(toy, [1, 2, 3], [3])
assert valid.sum() == 2 and target.iloc[3] == 140
np.testing.assert_allclose(X.iloc[3], [120, 110, 100, 110, 10])
np.testing.assert_allclose(X.iloc[4, -2:], [370/3, np.sqrt(700/3)])
changed = toy.copy()
changed.iloc[3:] = 9999
pd.testing.assert_series_equal(X.iloc[3], design(changed, [1, 2, 3], [3])[0].iloc[3])
```

**Lỗi hay gặp.** Nếu lag_1 của 11h bằng 140 thì đang đưa nhãn vào X. Dịch dữ liệu, không dịch timestamp. Nếu nhãn 11h bằng 130 thì đã dịch nhãn dư một lần. Nếu std_3 bằng 8,16 ở hàng đầu, kiểm tra ddof. Nếu giờ 09h thiếu, lag_2 của 11h phải rỗng, lag_3 vẫn là 100. Nếu kết quả khác, dựng lại lưới trước shift.

### 5.3　Định nghĩa tập đặc trưng và xử lý bộ nhớ

| Tên | Cột | Kích thước X khi có n dòng |
|---|---|---|
| base | lag_1, lag_2, lag_3, lag_24, lag_168 | n × 5 |
| dense_p | Mọi lag 1…p với p trong p_grid | n × p |
| sparse | [1,2,3], [1,2,3,24], [1,2,3,24,168] | n × 3, 4 hoặc 5 |
| base_roll | base cộng mean và std tại 6, 24, 168 | n × 11 |

Tạo một ma trận lag lớn nhất nếu đủ bộ nhớ, sau đó chọn cột theo spec. Nếu thiếu RAM, sinh từng thiết kế, ghi điểm và giải phóng trước thiết kế tiếp theo. Mặt nạ chung tính độc lập bằng lịch sử lùi 168 giờ đầy đủ, không phụ thuộc thứ tự sinh X. Dùng float64 cho kiểm tra tham chiếu. Nếu dùng float32 cho model, kiểm lại sai lệch và ghi dtype. Không gọi dropna trên toàn bảng rồi mới xác định biên thời gian.

### 5.4　Ghi Gold trước khi chia

`gold` chỉ nhận Silver đã kiểm. Tạo bảng cha một lần bằng design với lags từ 1 đến 168, windows 6, 24, 168 và ddof=1. Ghi target_time, actual_mw, 174 cột đặc trưng, cờ chất lượng và các mặt nạ theo thiết kế vào gold/train/samples.parquet. Ghi cả phần đầu chưa đủ lịch sử. Không đưa các cờ hoặc nhãn vào ma trận huấn luyện. Cờ của bộ 168 lag không được dùng thay cờ riêng của bộ 5 lag khi báo số mẫu tự nhiên.

**Kiểm khi ghi.** So số dòng và index toàn bộ với Silver. Thử 3 giờ đích hợp lệ ở đầu, giữa, cuối bằng tính tay tự động, chỉ ghi pass/fail và không xuất số MW của phần val tương lai. Chỉ sinh mẫu minh họa thật từ train con sau khi chia. Nếu bộ nhớ không đủ, xuất theo khối, giữ 168 giờ thực trước mỗi khối làm ngữ cảnh và loại phần chồng khỏi đầu ra. So kết quả từng khối với chạy nguyên lưới trên fixture. Công bố schema_id sau khi ghi thành công.

## 06　📅 P05 · B04 · Chia lần hai và tạo fold

**Stage split-gold.** Đọc lại đúng gold/train/samples.parquet. Không dùng object Silver hay chia trên số hàng hợp lệ. Gọi ordered_split(gold_frame, "target_time", gold=True). Kiểm ghép theo thứ tự khôi phục đúng Gold, cột và mọi ô NaN giữ vị trí. Ghi gold/split/train/samples.parquet và gold/split/val/samples.parquet, GoldReceipt trong splits/gold_receipt.json. Sau khi công bố ngắt quyền truy cập Gold cha và val ở tiến trình develop.

**Ví dụ kiểm tay.** 10.000 giờ đều, không lặp hay thiếu → Bronze 8.000 / 2.000 → Silver và Gold 8.000 → Gold con 6.400 / 1.600. CV đầu có 3.040 giờ fit, còn 2.872 hàng sau warm-up 168. Khi M khác số dòng Bronze train, các tỷ lệ 64% / 16% / 20% chỉ là minh họa. Luôn báo riêng số dòng thô, số giờ lưới và số mẫu dùng thật.

<table>
<tr><th>Trong gold/split/train</th><th>Lịch sử</th><th>Khối 1</th><th>Khối 2</th><th>Khối 3</th><th>Khối 4</th><th>Khối 5</th></tr>
<tr><td>Fold 1</td><td>Fit</td><td>Val nội bộ</td><td>—</td><td>—</td><td>—</td><td>—</td></tr>
<tr><td>Fold 2</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td><td>—</td><td>—</td><td>—</td></tr>
<tr><td>Fold 3</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td><td>—</td><td>—</td></tr>
<tr><td>Fold 4</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td><td>—</td></tr>
<tr><td>Fold 5</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td></tr>
</table>

**Stage develop.** Đọc lại riêng train con, đặt target_time làm index. Kiểm lưới duy nhất, đủ mẫu, sau đó mới gọi hàm sau. test_size là tên tham số cho khối CV_VALID của thư viện.

```python
from sklearn.model_selection import TimeSeriesSplit

def make_cv_folds(inner_idx, folds=5, width=672, history=168):
    if len(inner_idx) <= folds * width + history:
        raise ValueError("Không đủ phần fit đầu")
    expected = pd.date_range(inner_idx[0], periods=len(inner_idx), freq="1h")
    if not inner_idx.equals(expected):
        raise ValueError("Phải chia trước khi lọc hàng")
    splitter = TimeSeriesSplit(n_splits=folds, test_size=width, gap=0)
    return [(inner_idx[a], inner_idx[b]) for a, b in splitter.split(inner_idx)]
```

Sau khi có biên, lọc từng phần bằng **cùng mặt nạ** đủ nhãn và lịch sử 168 giờ để đối chiếu E00–E06. Báo thêm n tự nhiên từng thiết kế. Kiểm từng fold sau lọc còn mẫu, khóa fit và CV_VALID không giao nhau, các khối CV_VALID không trùng, giờ cuối fold nằm trước val theo GoldReceipt. Không bỏ fold để lấy điểm tốt hơn. Nếu thiếu lịch sử, ghi blocked hoặc điều chỉnh tham số CV có lưu lý do trước khi mở val. Không thay hai tỷ lệ.

**Ví dụ kiểm tự động** · Dữ liệu đảo thứ tự không làm đổi hai biên. Thiếu một giá trị MW không được làm xê dịch cut. Bộ 10 dòng trùng giờ ở biên minh họa quy tắc phá hòa.

```python
idx = pd.date_range("2024-01-01", periods=10000, freq="1h")
fixture = pd.DataFrame({"time": idx, "mw": np.arange(10000.)}).iloc[::-1]
outer, frozen, cuts = ordered_split(fixture, "time")
assert cuts == (8000, 8000) and len(frozen) == 2000
outer.loc[outer.index[90], "mw"] = np.nan
inner, val, cuts = ordered_split(outer.iloc[::-1], "time", gold=True)
assert cuts == (6400, 6400) and len(val) == 1600
blocks = make_cv_folds(pd.DatetimeIndex(inner.time))
assert len(blocks) == 5 and len(blocks[0][0]) == 3040
assert all(a[-1] < b[0] <= b[-1] < val.time.min() for a, b in blocks)
dups = pd.DataFrame({"time": idx.take([0,1,2,3,4,5,6,7,7,8])})
assert ordered_split(dups, "time")[2] == (8, 7)
```

Đoạn trên kiểm thuật toán trên bộ nhớ giả trước bước công bố. Không tạo hoặc mở tệp Bronze thật.

## 07　🌳 P06 · B05, B06, B07 · EDA phân tích, baseline và XGBoost

**Chỉ dùng gold/split/train.** Tách bảng mô tả train con khỏi quyết định dùng để chọn biến. Khi khảo sát để đặt giả thuyết ưu tiên cửa sổ fit đầu. Mọi quy tắc có tham số phải ước lượng riêng trên fit của từng fold rồi transform CV_VALID. Khi fit để khóa, chỉ học trên train con. Không sửa ngược Silver hoặc Gold cha.

| Góc nhìn | Phân tích cần làm | Bằng chứng và cách xử lý |
|---|---|---|
| Cấu trúc và nhãn | shape, dtype, giờ đầu cuối, đếm NaN theo cột, số giờ mất do lag, số chuỗi thiếu liên tiếp | Kiểm cờ hợp lệ, chứng minh không đưa nhãn, ID hoặc timestamp vào X |
| Đơn biến | Min, Q1, median, Q3, max, IQR, p01, p95, p99, mean, std, skewness, kurtosis. Histogram, KDE nếu đủ biến thiên và boxplot | Phân biệt lệch, đa đỉnh, đuôi dài. IQR chỉ đánh dấu nghi vấn. Kiểm giờ gần kề và cùng giờ tuần trước trước khi kết luận |
| Thời gian | Đường theo giờ, phóng to 168 giờ, trung vị ngày, heatmap thứ × giờ có số mẫu, khoảng thiếu theo tháng | Ghi biến động đỉnh, đáy và thay đổi mức. Không tự động thêm đặc trưng lịch hoặc sai phân vì thấy xu hướng |
| Quan hệ | Scatter y với lag 1/24/168, heatmap tương quan các lag và rolling, ACF trên đoạn đều liên tục đủ dài và phương sai dương | Ghi chiều dài đoạn, cỡ mẫu, sự trùng tín hiệu. Không chọn p bằng PACF lớn nhất hay bỏ biến chỉ vì tương quan thấp |
| Vùng hiếm | Xác định đỉnh bằng p95 của phần fit, giữ ngưỡng cho phần chấm tương ứng | So MAE đỉnh, số giờ, độ phủ và bias. Không có mẫu thì ghi không xác định, không điền 0 |

Gọi `profile_train.describe_inner_train(inner_train, cfg)` trả các bảng tóm tắt. `plot_series.py` nhận bảng, tạo hình có đơn vị MW, khoảng thời gian và số mẫu thực. Chỉ sử dụng các giờ của train con. Nếu dùng EDA để đặt ngưỡng học từ dữ liệu, ước lượng lại ngưỡng từ phần fit mỗi fold.

| Câu hỏi | Cách tính hoặc vẽ | Cách kiểm tra và sử dụng |
|---|---|---|
| Phụ tải dao động trong phạm vi nào? | count, missing, min, Q1, median, mean, Q3, max, std, p01, p99. Vẽ histogram và boxplot | So số mẫu hữu hạn với quality. Chênh mean–median gợi ý lệch phân phối. Không loại đỉnh tự động |
| Mức nền có đổi theo năm? | Vẽ đường toàn train, bổ sung trung vị ngày cùng dải min–max. Vẽ riêng 168 giờ đầu có dữ liệu liên tục | Ghi các giai đoạn đổi mức, đối chiếu MAE từng fold. Nếu không có đoạn đủ 168 giờ, hiển thị đoạn dài nhất và công bố độ dài |
| Có quy luật ngày và tuần? | Nhóm theo giờ 0–23 và thứ 0–6, tính count, median và IQR. Heatmap 7 × 24 dùng median, ô thiếu để trống | Tổng count bằng số MW hợp lệ. So nhóm có cùng cỡ mẫu hợp lý. Dùng E03 để kiểm lag 24 và 168, không đưa cột lịch vào X |
| Lỗi tập trung ở đâu? | Vẽ số giờ thiếu theo tháng, phân bố độ dài khoảng trống, 5 khoảng dài nhất | Nếu mất nhiều cửa sổ, báo độ phủ từng thiết kế và mặt nạ chung trước khi so sánh |
| Quá khứ liên hệ với hiện tại thế nào? | Trên đoạn train liên tục dài nhất, trừ trung bình đoạn. Ở lag k chia tổng tích độ lệch của cặp cách k giờ cho tổng bình phương độ lệch toàn đoạn | Kèm chiều dài đoạn và số cặp. Nếu phương sai 0 hoặc đoạn quá ngắn, báo không tính được. Đọc lag 1, 24, 168 khi đủ mẫu. ACF chỉ mô tả, xu hướng có thể làm ACF cao |
| Có giờ đỉnh khó dự báo? | Ghi phân vị 95 của train để mô tả đỉnh. Nếu dùng trên validation, tính phân vị từ fit tương ứng | Báo riêng MAE giờ đỉnh và số giờ. Nếu không có đỉnh theo ngưỡng thì ghi thiếu bằng chứng, không báo 0 |

**Tệp EDA** · data/train_stats.csv, data/hour_profile.csv, data/inner_gap_runs.csv, figures/train_profile.png, figures/hour_week.png, figures/train_acf.png nếu tính được. Notebook sau mỗi hình có ba câu ngắn về điều quan sát được, giới hạn diễn giải và thí nghiệm sẽ kiểm chứng. Nếu EDA làm thay đổi bộ thí nghiệm, ghi phiên bản kế hoạch trước khi chấm test.

### 7.1　Bộ tạo mô hình

| Tệp trong infrastructure/models | Lời gọi và logic | Kiểm thử bắt buộc |
|---|---|---|
| naive.py | persistence(last_value, steps) trả cùng giá trị đã quan sát cho mọi h. Khi chấm từng giờ tra lag_1, giữ chung giờ đích với XGB | Không dùng giá trị thay thế khi giờ gần nhất bị thiếu. Baseline không cần fit |
| xgboost_regressor.py | make_xgb(params, seed) → XGBRegressor(random_state=seed, **params). Hợp nhất tham số gốc và override trước khi truyền. Fit với DataFrame giữ tên cột | Đúng objective reg:squarederror, số cây và độ sâu. Hai lần tạo cho hai fold phải khác instance |
| linear_regression.py | make_linear(params) → LinearRegression(**params). Fit intercept. Đọc rank nếu cột phụ thuộc tuyến tính | Rolling mean có thể là tổ hợp tuyến tính của các lag. Ghi cảnh báo khi hạng thiếu, không diễn giải hệ số riêng lẻ là nguyên nhân |
| random_forest.py | make_rf(params, seed) → RandomForestRegressor(random_state=seed, **params) | Xác nhận n_estimators, max_depth, min_samples_leaf và giới hạn n_jobs |

**Trong application/evaluate_folds.py** viết `evaluate_candidate(spec, candidate, samples, folds, common, factory)`. Với mỗi fold, tạo model mới, lấy X/y bằng .loc trên index đã lọc, đo fit bằng perf_counter. Gọi `forecast_one_step.predict_rows(model, X_val, schema)`, kiểm danh sách cột đúng thứ tự, trả vector hữu hạn dài n. Ghép y thật bằng index chính xác. Ghi fold, cấu hình, feature_set, thời gian, metric train và validation, trạng thái, số hàng. Ghi dự báo validation theo giờ vào cv/oof.csv, chỉ giữ dự báo ngoài phần fit cho từng fold.

### 7.2　Công thức kiểm tra được từ CSV

Trong `domain/error_metrics.py`, quy ước e = actual − prediction. e dương tương ứng dự báo thiếu. MAE, RMSE và bias cùng đơn vị MW. Không tính metric bằng cách để pandas tự căn lại các index đã xô lệch.

```python
def score(actual, pred):
    if not actual.index.equals(pred.index) or not actual.index.is_unique:
        raise ValueError("Khóa mẫu không khớp hoặc trùng")
    a, p = actual.to_numpy(dtype=float), pred.to_numpy(dtype=float)
    if not len(a) or not (np.isfinite(a).all() and np.isfinite(p).all()):
        raise ValueError("Mẫu rỗng hoặc có giá trị không hữu hạn")
    e = a - p
    return dict(n=len(e), mae=np.abs(e).mean(),
                rmse=np.sqrt(np.mean(e**2)), bias=e.mean())
```

Chạy thử với actual [10, 20], prediction [8, 21]. Kỳ vọng n=2, MAE=1,5, RMSE=√2,5, bias=0,5. RMSE phải ≥ MAE với cùng mẫu. Báo thay đổi MAE theo MW và phần trăm bằng 100 × (MAE đối chứng − MAE model) / MAE đối chứng. Mẫu số 0 thì báo chênh MW, không tạo vô hạn. Khi gộp nhiều bước, dùng khóa (origin,horizon,target_time) duy nhất cho từng model.

### 7.3　B07 · Lag nào quan trọng nhất?

- Adapter XGB lấy `model.get_booster().get_score(importance_type="gain")`. Lưu ánh xạ tên cột thực. Nếu dùng f0, f1, … hãy tra vị trí trong schema. Không suy f1 là lag 1.
- `reporting/rank_features.py · rank_gain(scores, schema)` kiểm khóa lạ, ghép tất cả cột, điền 0 cho cột chưa dùng. Xếp gain giảm dần, giữ đồng hạng. Không tuyên bố có lag thắng nếu mọi gain bằng 0.
- Xuất ba góc nhìn gồm E01 chỉ lag, toàn bộ biến của XGB cuối, và riêng các lag trong model cuối. Nếu hai model trùng, dùng cùng dữ liệu và ghi alias. Ghi thêm top lag từng fold để xem tính ổn định.
- Gain là mức cải thiện trung bình tại các lần chia dùng biến. Nó không cho biết chiều tác động hoặc quan hệ nhân quả. Khi lag và rolling chia sẻ tín hiệu, có thể bỏ lag đứng đầu trong một đối chứng trên CV trước khi khóa, fit lại và báo thay đổi MAE. Không dùng test để định nghĩa thêm thí nghiệm.


**Kiểm tra Persistence.** Với 10h là 120 MW, dự báo 11h là 120. Khi biết 11h thực là 140 thì dự báo 12h là 140 trong giao thức cập nhật. Nếu phát hành từ 10h cho cả ngày thì dự báo 12h vẫn là 120. Không tính thêm mốc lặp chu kỳ.

## 08　🧪 P07 · A03, A04 · Thiết kế so sánh và chọn tham số

<table>
<tr><th>Thí nghiệm</th><th>Điều thay đổi</th><th>Đầu ra cần đọc</th></tr>
<tr><td>E00</td><td>Persistence</td><td>MAE và RMSE của một baseline trên cùng khóa thời gian</td></tr>
<tr><td>E01</td><td>XGB gốc, đúng 5 lag</td><td>Điểm tham chiếu và thứ hạng lag</td></tr>
<tr><td>E02</td><td>XGB gốc, p = 1, 3, 6, 12, 24, 48, 168</td><td>lag_study.csv, số mẫu tự nhiên và mẫu chung, thời gian</td></tr>
<tr><td>E03</td><td>Lag 1–3 → thêm 24 → thêm 168</td><td>Tách lợi ích riêng của độ trễ ngày và tuần</td></tr>
<tr><td>E04</td><td>E01 cộng 6 cột rolling</td><td>rolling_study.csv so sánh cặp trên từng fold</td></tr>
<tr><td>E05</td><td>XGB tuning, giữ tập X được chọn</td><td>tuning.csv, độ phân tán và lựa chọn tham số</td></tr>
<tr><td>E06</td><td>Linear Regression và Random Forest</td><td>So sánh trên bộ base và X đã chọn</td></tr>
<tr><td>E07</td><td>XGB đệ quy và Persistence cố định gốc</td><td>Điểm riêng h=1…24, số gốc và độ phủ</td></tr>
</table>

### 8.1　Quy trình gọi trong run_experiments.py

1. Xây danh sách spec cho E01–E04. Tạo khóa theo lags, windows, ddof, model, tham số hiệu lực, seed, dữ liệu và mốc fold. E02 với p=3 trùng E03 ban đầu. E03 cuối trùng E01. Fit một lần, giữ bảng ánh xạ thí nghiệm. Không đếm điểm lặp vào trung bình.
2. Chạy E00 độc lập từ chuỗi lịch sử. Chạy E01–E04 với cấu hình XGB gốc, cùng hàng FIT/CV_VALID. Lưu MAE train, mean MAE CV_VALID, std giữa fold, RMSE, thời gian và tỷ lệ mẫu mất. Dùng mean của điểm năm fold, trọng số mỗi fold bằng nhau.
3. Chọn X bằng MAE trung bình thấp nhất, nếu hòa xét RMSE rồi số cột, sau đó mã spec theo thứ tự cố định. Không dùng điểm đã làm tròn để xếp hạng. E00 là đối chứng, không tham gia chọn X.
4. `tune_xgboost.py · search_grid(base_params, grid, selected_X, folds)` tạo tích Descartes 2 × 2 × 2. Override từng khóa bằng ứng viên. Giữ seed, tree_method và objective. Dùng cùng evaluate_candidate. Dự kiến 8 tổ hợp × 5 fold = 40 lượt fit, ngoài điểm gốc đã có. Không chạy song song cả vòng tìm kiếm và từng model.
5. Ghi cả ứng viên lỗi với fold và thông báo. Kiểm tra lỗi hệ thống trước khi chọn. Chỉ so cấu hình hoàn tất cả năm fold và điểm hữu hạn. Đưa bản gốc trên cùng X vào so sánh. Chọn theo MAE, RMSE, độ sâu nhỏ hơn, ít cây hơn, rồi mã ứng viên. Không bật early stopping bằng tập đang chấm.
6. Fit E06 trên cùng bộ X chọn và trên bộ 5 lag. Nếu hai bộ trùng nhau, chỉ chạy một lần. So với XGB gốc trên cùng X và XGB đã chọn trên X chọn. Ghi rõ bộ đặc trưng và ngân sách tuning ưu tiên XGB. Không suy mô hình thắng tuyệt đối.

**Điều kiện chọn.** So MAE fit với CV_VALID theo từng fold. Cả hai cùng cao có thể do thiếu tín hiệu. Fit thấp nhưng ngoài fold cao cần kiểm độ phức tạp và đổi phân phối. Đánh giá thay đổi cả bộ rolling bằng E04. Nếu muốn gán đóng góp từng nhóm, chạy thêm mean-only và std-only trên cùng X cơ bản và cùng fold. Không rút ra tác động riêng từ một thí nghiệm thay nhiều yếu tố.

**Tự kiểm Q02.** Nếu tăng p làm train MAE giảm nhưng validation MAE tăng, thảo luận nguy cơ quá khớp và độ biến động qua fold. Nếu mẫu tự nhiên giảm, tách tác động đó khỏi tác động mô hình bằng mẫu chung. Nếu E03 gần bằng E02 ở p lớn, nêu đánh đổi số cột và thời gian. Không viết trước kết luận khi chưa có dữ liệu.

## 09　🔁 P08 · A02 · Multi-step từ một gốc cố định

### 9.1　Tách lịch sử dự báo khỏi nhãn chấm

Trong `forecast_recursive.py` viết `make_origins(start, stop, hours, stride)` với khoảng điểm đích [start, stop). Gốc đầu là start − 1 giờ, mỗi gốc sau dịch 24 giờ, chỉ lấy khi T+24 < stop. Tạo toàn bộ lịch gốc trước khi xem độ lớn của nhãn. Nếu lưới không khuyết, 672 giờ có 28 gốc. Khi thiếu dữ liệu, báo số gốc dự kiến, số gốc đủ lịch sử, số gốc đủ 24 nhãn và lý do loại.

| Giờ đích | One-step cập nhật mỗi giờ | Recursive từ T = 10h |
|---|---|---|
| 11h | lag_1 = số thật 10h | lag_1 = số thật 10h |
| 12h | lag_1 = số thật 11h đã công bố | lag_1 = dự báo 11h |
| 13h | lag_1 = số thật 12h đã công bố | lag_1 = dự báo 12h |
| 10h ngày sau | lag_24 = số thật 10h hôm trước | lag_24 vẫn là số thật lúc T |

**Thuật toán.** Lấy H = max(lag lớn nhất, cửa sổ lớn nhất) của XGB cho cả XGB và Persistence. Trong E07 yêu cầu H giờ lịch sử đủ liên tiếp cho mọi model tại gốc. Không dùng thông tin sau gốc để tính cột. Dùng nhãn tương lai chỉ ở bước ghép kết quả để chấm. Ở gốc mới có thể bổ sung số thực đến gốc đó, không nối dự báo của đường trước vào lịch sử thật.

```python
def recursive_path(model, history, lags, windows=(), steps=24, ddof=1):
    width = max((*lags, *windows))
    buf = history.iloc[-width:].astype(float).copy()
    if len(buf) != width or not np.isfinite(buf).all() or steps < 1:
        raise ValueError("Thiếu lịch sử hoặc sai chân trời")
    out = {}
    for _ in range(steps):
        t = buf.index[-1] + pd.Timedelta(hours=1)
        buf.loc[t] = np.nan
        Xrow = design(buf, lags, windows, ddof)[0].iloc[[-1]]
        if not np.isfinite(Xrow.to_numpy()).all():
            raise ValueError("Thiếu feature")
        pred = float(model.predict(Xrow)[0])
        if not np.isfinite(pred):
            raise ValueError("Dự báo không hữu hạn")
        buf.loc[t] = pred
        out[t] = pred
        buf = buf.iloc[-width:]
    return pd.Series(out, name="prediction_mw")
```

Khối trên ưu tiên khả năng kiểm tra. Khi tối ưu, có thể tạo một hàng trực tiếp từ buffer, nhưng phải so khớp với bản tham chiếu ở từng h, kể cả thứ tự cột và ddof. Model truyền vào cần kiểm schema trước predict. Tại h=1, X và dự báo phải khớp với bản một bước có cùng lịch sử. Persistence tại mọi h dùng y[T].

**Thử nghiệm độc lập không cần XGBoost.** Model giả luôn cộng 1 MW vào lag_1. Đường 24 bước phải tăng đều dù dữ liệu sau gốc bị đổi. Kiểm tra thêm với model thật trong lúc triển khai.

```python
class PlusOne:
    def predict(self, X):
        return X["lag_1"].to_numpy() + 1

s = pd.Series(np.arange(200.), index=pd.date_range("2026-01-01", periods=200, freq="1h"))
T = s.index[167]
f = recursive_path(PlusOne(), s.loc[:T], [1, 24, 168], [6, 24, 168])
np.testing.assert_allclose(f, np.arange(168., 192.))
s.loc[s.index > T] = -999
g = recursive_path(PlusOne(), s.loc[:T], [1, 24, 168], [6, 24, 168])
pd.testing.assert_series_equal(f, g)
```

**Đánh giá.** Với mỗi fold, fit lại cấu hình đã chọn chỉ trên fit của fold đó. Chấm E07 trên các giờ validation của fold. Đây là kiểm tra phát triển vì cấu hình được chọn từ toàn bộ CV. Báo MAE/RMSE/bias từng h, n_origin, điểm gộp từ mọi cặp gốc–h, đánh dấu h=1,6,12,24. Không dùng trung bình các RMSE thay cho RMSE gộp. So sánh hai chế độ chỉ trên giờ đích chung, ghi rõ lịch cập nhật dữ liệu khác nhau.

### 9.2　Khóa lựa chọn và huấn luyện trước khi cấp quyền validate

1. Từ điểm CV chốt ứng viên, danh sách model so sánh và giao thức trước khi mở val. Giữ E01, XGB gốc trên X chọn, XGB đã chọn, RF và LR trên base và bộ đã chọn. Tránh fit lặp khi hai cấu hình trùng. Persistence lưu quy tắc, không có trọng số.
2. Tạo instance mới. Fit trên đúng các giờ hợp lệ chung của gold/split/train, không dùng trọng số fold cuối. Nếu thêm scaler hoặc imputer sau này, lưu cùng model và chỉ fit trên tập này.
3. Lưu XGBoost qua save_model/load_model định dạng JSON. Với RF và LR dùng joblib chỉ từ nguồn tin cậy. Kiểm tên cột, dtype, thứ tự. So dự báo trước/sau nạp trên 5 hàng train bằng allclose với rtol=atol=1e−6. Sai thì sửa trước khi cấp quyền đánh giá.
4. Ghi cv/selection.json lưu ID hai biên nhận, config_hash, code_version, schema_id, seed, danh sách feature theo thứ tự, tham số, model_id, đường dẫn và hash tệp mô hình, khoảng CV, quy tắc mask, metric, chiến lược gốc và ngưỡng p95 tính từ train con. Chỉ chuyển sang trạng thái locked khi đầy đủ bằng chứng. Không tái băm test hoặc raw.
5. Mỗi lần validate xác minh selection và trạng thái đã chấm từ sổ run trước khi đọc val. Giữ nguyên bộ lựa chọn. Nếu lỗi kỹ thuật sau khi đã đọc val, áp dụng §13, không tự chạy tìm kiếm tiếp.


## 10　🔐 P09 · Đánh giá trên validation cố định

**Đầu vào** gồm selection và model đã khóa, lịch sử cuối train con cùng gold/split/val. Không dùng train cha để lấy ngữ cảnh. Chạy một đợt đối chiếu với các model đã định. Trước mỗi phép chấm kiểm model_id, giờ đích, độ phủ và giao khóa. Không xáo trộn, fit bổ sung, early stopping hay tune trên val.

- **Một bước cập nhật mỗi giờ.** Ở t đầu val, lag_1 dùng số thực cuối train con nếu hợp lệ. Các t sau có thể dùng số thực val đã công bố trước t. Không cập nhật trọng số. So dự báo theo lô với từng giờ trên một đoạn để phát hiện lệch nhãn. Chấm E00, E01, XGB gốc trên X chọn, XGB đã chọn và E06 theo cùng mặt nạ. Ánh xạ alias cho cấu hình trùng.
- **Nhiều bước.** Áp dụng P08 riêng cho val. Mỗi gốc chỉ đọc lịch sử thực đến T. Cô lập hàm tạo nhãn khỏi hàm dự báo. Nếu thiếu dự báo do lỗi model, báo lỗi thay vì loại gốc khó. Không gộp hai giao thức vào cùng một điểm.

**Cách tính.** Đặt e = actual − prediction. Sai số dương nghĩa là dự báo thấp. Với n cặp hợp lệ, MAE = tổng |e| / n và RMSE = căn bậc hai của (tổng e² / n). Cả hai đều tính bằng MW. Báo bias = trung bình e, số mẫu và tỷ lệ giờ chấm được. Không chấm trên nhãn được điền. Mức giảm MAE so với đối chứng = 100 × (MAE đối chứng − MAE model) / MAE đối chứng. Nếu mẫu số bằng 0 thì chỉ báo chênh lệch MW.

**Đọc biểu đồ.** Vẽ toàn kỳ validation ở độ phân giải phù hợp, phóng to 168 giờ đầu, vẽ phần dư theo giờ và đường MAE theo h. Phân tích ít nhất một thời điểm dự báo thiếu và một thời điểm dự báo thừa nếu có. Không gán nguyên nhân thời tiết, lễ hoặc sự kiện khi dữ liệu chưa chứng minh.

**Điều phối validate** · verify_run.check_selection → layer_store.read_allowed → forecast_one_step.predict_rows và forecast_recursive.recursive_path → ghép nhãn → error_metrics.score → error_analysis → verify_run.verify_outputs. Không có fit trong chuỗi gọi này. Với một bước, so đoạn đầu với dự báo lần lượt từng giờ. Với nhiều bước, tách bộ cung cấp lịch sử khỏi bảng nhãn. Nếu truy cập được y(T+1) trong hàm dự báo từ T, dừng và sửa.

### 10.1　Kiểm chứng bảng kết quả

1. Tách hai giao thức. Mỗi tệp có khóa duy nhất (model_id, feature_set, origin, horizon, target_time). Kiểm giờ đích bằng gốc cộng số giờ h, actual đúng giá trị chân thực của val và prediction hữu hạn. Không chấm nhãn thiếu hoặc tự điền.
2. Chốt trước mặt nạ dùng chung cho một bước theo lịch sử 168 giờ và nhãn. Với E07, lưu riêng mặt nạ các gốc đủ lịch sử và nhãn. Khi so h=1 với dự báo cập nhật, chỉ xét phần giao có cùng lịch sử và cùng model. Báo cả số giờ đủ điều kiện và số giờ thực chấm. Nếu model lỗi, không rút bớt các khóa để cải thiện điểm.
3. Đọc lại bảng dự báo trong tiến trình validate và tính lại MAE, RMSE, bias từ số chưa làm tròn. Kiểm RMSE ≥ MAE, n đúng, tỷ lệ phần trăm có mẫu số hợp lệ. Không lấy trung bình RMSE của từng block để thay RMSE tổng. Phân biệt trung bình theo fold và gộp từng dòng.
4. Đối chiếu từng mốc với E00. Để so sánh nhiều bước, tính theo cùng gốc và h. Chỉ xếp hạng các mô hình trên cùng giao thức. Lưu cả trường hợp baseline tốt hơn XGB.

### 10.2　Độ bất định, lỗi và khả năng giải thích

**R · Độ ổn định và ý nghĩa thực tiễn.** Với so sánh chính một bước, tính d(t) = |e_Persistence(t)| − |e_XGB(t)| trên các giờ chung. Trung bình d dương cho biết XGB giảm MAE bao nhiêu MW. Báo thay đổi theo phần trăm và chi phí. Đề xuất khoảng tin cậy 95% bằng bootstrap khối liên tiếp cho chuỗi d trên val nếu đủ dữ liệu và phụ thuộc thời gian phù hợp. Chọn trước khối 168 giờ, kiểm độ nhạy 24 giờ, 2.000 lần, seed 42. Chỉ lấy khối trong đoạn liên tục, không ghép qua giờ thiếu. Không làm xáo trộn dữ liệu fit hoặc thay thứ tự chia. Nếu quá ít khối, độ phủ thấp hoặc có thay đổi chế độ mạnh, chỉ báo thống kê mô tả và giới hạn. Không áp t-test độc lập lên từng giờ hoặc xem 5 fold chồng lịch sử là 5 mẫu độc lập.

**S · Phân tích lỗi.** Ghi 5W của mỗi con số gồm metric, tập, phiên bản/thời điểm, lý do so với mốc và nhóm giờ. Chọn trường hợp thiếu và thừa lớn, so cùng giờ có dự báo tốt. Tách sai nhãn, lỗi timestamp, mất lịch sử, tín hiệu thiếu, đỉnh hiếm và dịch chuyển phân phối. Với mỗi nhóm, báo số ca, MAE và tổng |e|, xếp ưu tiên theo tần suất × MAE. Tránh cộng trùng các nhóm chồng lấn.

**T · Giải thích cục bộ.** Chọn một dự báo sai lớn và một dự báo gần đúng. Hiển thị lag, rolling, giá trị thật, Persistence và XGB. Nếu dùng SHAP, lưu phiên bản, chỉ dùng mẫu nền từ train con và kiểm tổng đóng góp cộng giá trị nền khớp dự báo trên cùng thang đo. Không hoán vị ngẫu nhiên các giờ của chuỗi gốc. Nếu không chạy SHAP, ghi đây là phân tích trường hợp, không gán đóng góp định lượng.

**Thiết kế phân tích ghép cặp trong error_analysis.py** · paired_deltas nhận một bảng XGB đã chọn và Persistence, kiểm khóa tương ứng trước khi nối one-to-one. Tính chênh lỗi từng giờ. Nếu dùng bootstrap khối, chọn trước ngưỡng thực hành tối thiểu 8 khối không chồng lấn đủ 168 giờ trong các đoạn liên tục. Đây là điều kiện vận hành đề xuất, không bảo đảm suy luận thống kê chính xác. Nếu đạt, lấy các cửa sổ trượt 168 giờ liên tục làm khối ứng viên. Dùng seed cố định lấy khối có hoàn lại đến đủ n giờ, cắt phần dư, lưu 2.000 giá trị trung bình và hai phân vị 2,5% và 97,5%. Ghi tỷ lệ giờ không thuộc bất kỳ khối hợp lệ nào. Nếu có khoảng trống đáng kể, ngừng suy luận hoặc công bố riêng phạm vi liên tục đã xét. Không bootstrap lại dữ liệu để fit. Không coi khoảng tin cậy chứa 0 là chứng minh hai model tương đương.

**Phân tích nhóm** · ngưỡng đỉnh dùng từ selection, không tính lại trên val. Xuất group_type, group_key, n, mae_mw, bias_mw, sum_abs_error_mw và coverage. Không lấy trung bình không trọng số của các nhóm để khôi phục MAE toàn kỳ. Mỗi biểu đồ nêu thời kỳ, tập, model, chân trời và đơn vị. Kết luận nào có thay đổi model mới phải chuyển thành giả thuyết cho vòng sau.

### 10.3　Tệp bàn giao từng giai đoạn

| Giai đoạn | Tệp bằng chứng tại `artifacts/lab_3/<run_id>/` | Nội dung kiểm tra |
|---|---|---|
| Ingest | meta/source_manifest.json, splits/bronze_receipt.json | Nguồn, số hàng và biên hai phía ghi trong lần chia, trạng thái niêm phong. Không lưu bản sao giá trị test |
| Silver | data/quality.json, data/gap_runs.csv, data/rejected_hours.csv | Chỉ lỗi train ngoài, nguyên nhân và hành động |
| Gold | data/feature_schema.json, splits/gold_receipt.json | Lưới, kiểu, thứ tự cột, số mẫu, biên val |
| Develop | data/train_stats.csv, data/coverage.csv, splits/folds.csv, cv/oof.csv | Số mẫu tự nhiên và chung, mốc fold, dự báo ngoài fold |
| Thí nghiệm | cv/fold_scores.csv, cv/lag_study.csv, cv/rolling_study.csv, cv/tuning.csv, cv/selection.json | ID, bộ X, tham số, chi phí, mean ± std, lý do chọn |
| Model | models/xgb_base.json, models/xgb_selected.json, models/linear.joblib, models/rf.joblib | Một tệp mỗi cấu hình duy nhất, thêm hậu tố bộ X nếu cần. Schema kèm theo. Chỉ nạp joblib tự tạo đáng tin cậy |
| Validation | validation/one_step.csv, validation/multi_step.csv | model_id, feature_set, origin, horizon, target_time, actual_mw, prediction_mw, error_mw |
| Phân tích | validation/metrics.csv, validation/by_horizon.csv, validation/importance.csv, validation/error_groups.csv, validation/paired_deltas.csv | n, coverage, MAE, RMSE, bias, độ bất định khi phù hợp, thứ hạng và nhóm lỗi |
| Hình | figures/train_profile.png, splits.png, lag_study.png, importance.png, actual_vs_predicted.png, errors.png, horizon_errors.png | Đơn vị và phạm vi rõ ràng. Không có đồ thị test |
| Báo cáo | report/lab_3_executed.ipynb, report/summary.md, report/verification.json, meta/run_manifest.json | Môi trường, seed, phiên bản, liên kết run trước, kiểm chứng và giới hạn |

Mọi tệp trong cùng một ô dùng chung thư mục với tên đầu tiên trừ khi có đường dẫn riêng. Thêm meta/resolved_config.yaml, meta/environment.txt, data/supervised_preview.csv chỉ từ inner_train và schema theo model. Báo cáo lưu tham chiếu đúng ID của từng giai đoạn, không tự tìm bản mới nhất. Không ghi tệp có dữ liệu phụ tải test dưới bất kỳ tên nào. Tệp summary.md chỉ nói rõ test được niêm phong và chưa đánh giá.

## 11　📓 P10 · Cách gọi, notebook và câu trả lời

### 11.1　Chạy từ thư mục LAB sau khi đã triển khai

**Giao diện CLI sau khi triển khai** · Từ lab_3. Đối số stage là bắt buộc. Chỉ ingest mới nhận quyền đọc raw và quyền ghi một lần vào hai thư mục Bronze. Không tạo lệnh mở khóa test. Với mỗi stage, xác minh bằng manifest của stage trước và đường dẫn được cấp riêng, không dò tìm đệ quy. Chỉ định phiên bản dữ liệu và lựa chọn CV chính xác khi có nhiều run.

```bash
python -m pytest -q
python -m src.run_lab --config config/lab_3.yaml --stage ingest
python -m src.run_lab --config config/lab_3.yaml --stage silver
python -m src.run_lab --config config/lab_3.yaml --stage gold
python -m src.run_lab --config config/lab_3.yaml --stage split-gold
python -m src.run_lab --config config/lab_3.yaml --stage develop
python -m src.run_lab --config config/lab_3.yaml --stage validate --selection "${SELECTION_PATH:?Chưa đặt đường dẫn selection.json}"
python -m src.run_lab --config config/lab_3.yaml --stage report
```

Đặt SELECTION_PATH bằng đường dẫn cv/selection.json do develop vừa trả về. Dòng ingest chỉ chạy một lần trên phiên bản mới. Khi có biên nhận, bỏ qua dòng đó. Kiểm thử dùng thư mục tạm và fixture, tuyệt đối không thao tác lên Bronze thật.

**Cách nối các stage.** Mỗi stage in run_id, output_dir, đường dẫn biên nhận hoặc selection, cùng trạng thái. Một hồ sơ phiên chạy chỉ rõ các ID được phép nối với nhau. Không tra toàn bộ cây dữ liệu để tìm run. Đặt biến Bash bằng `export SELECTION_PATH="/duong-dan-thuc/cv/selection.json"` trước lệnh validate. PowerShell dùng `$env:SELECTION_PATH` và `--selection "$env:SELECTION_PATH"`. Khi chỉ muốn dựng lại báo cáo, gọi riêng report trên phiên đã xác minh.

| Stage | Hàm nối trong run_experiments.py | Điểm dừng |
|---|---|---|
| ingest | inspect_source → read_raw → split_bronze → publish_once | Nếu đã có trạng thái hoặc không rõ lần ghi trước, dừng trước I/O nguồn |
| silver | audit_structure → parse_fields → classify_duplicates → to_hourly → summarize → write_new | Giờ không hợp lệ, cờ sai, thay đổi giá trị không giải thích được |
| gold | build_samples → kiểm index và lệch nhãn → write_new | Thay số hàng hoặc có feature dùng thời điểm đích |
| split-gold | read_allowed → split_gold → kiểm khôi phục → ghi hai phần và biên nhận | Giờ trùng, mất giờ, sai biên hoặc ghi không đủ cả hai phần |
| develop | describe_inner_train → make_cv_folds → evaluate_candidate → search_grid → evaluate_recursive → refit_locked → save_selection | Fold thiếu mẫu, lỗi chưa xử lý, thiếu model, nạp lại không khớp |
| validate | check_selection → predict_rows và recursive_path → score → verify_outputs | Chưa khóa, đã chấm, sai schema, số mẫu hoặc khóa |
| report | build_tables → plot → write_summary → execute_notebook | Notebook đọc dữ liệu gốc, thiếu bảng, lỗi cell hoặc mức kết luận vượt bằng chứng |

### 11.2　Từng mục trong notebook/lab_3_energy_forecasting.ipynb

| Cell nhóm | Gọi gì và hiển thị gì | Kết luận cần viết |
|---|---|---|
| 00–01 | Markdown đề bài, import, đường dẫn, kernel, config, run_id và source_hash | Nêu gốc dự báo, đơn vị, chu kỳ và giới hạn |
| 02–03 | Đọc quality, hiển thị preview train con và các giờ lỗi, plot_series cho EDA | Nêu một phát hiện và cách xử lý có căn cứ |
| 04–05 | Chạy design trên ví dụ 5 giờ và xem preview train con từ artifacts, in X.shape, y.shape, 2 dòng và giờ nguồn | Giải thích vì sao lag_1 không nhìn thấy nhãn |
| 06 | Hiển thị hai biên nhận, folds, splits.png và coverage | Chứng minh không shuffle và giữ lịch sử qua biên |
| 07–09 | Đọc E00, E01, điểm từng fold, dự báo validation và gain | Hoàn thành B05–B07 trước khi phân tích mở rộng |
| 10–11 | E02–E04, lag_study.png, bảng so sánh rolling, số cột và chi phí | Đọc thay đổi theo p và đóng góp của cửa sổ |
| 12 | E05, bảng tuning, cấu hình gốc và cấu hình chọn, E06 | Nêu lý do chọn và ngân sách từng model |
| 13 | E07, một đường 24 giờ, bảng h=1/6/12/24, horizon_errors.png | Giải thích tích lũy sai số nếu quan sát được |
| 14–15 | Chỉ đọc kết quả validation, metrics, actual_vs_predicted.png, errors.png, importance.png | So sánh cùng giờ và xem trường hợp sai lớn |
| 16–17 | Viết Q01–Q03, giới hạn, tóm tắt và liên kết artifacts | Mỗi nhận định có bảng hoặc hình đối chiếu |

**Quy tắc chạy lại.** Notebook mặc định tái tạo bảng và hình từ artifacts đã khóa, thực thi lại ví dụ nhỏ và các assert. Nếu cần chạy pipeline từ đầu, chỉ dùng các stage hợp lệ theo biên nhận, không chạy lại ingest. Cấu hình nbclient với cwd=LAB, đúng kernel và allow_errors=False. Khi kiểm tự động dùng fixture riêng, không yêu cầu Kaggle. Chỉ ghi notebook đã chạy vào report, không ghi đè bản nguồn.

### 11.3　Phân công mã báo cáo

- `plot_series.py` tạo train_profile, hour_week, train_acf khi có thể và splits. Đảm bảo vùng tô train con và val kết thúc đúng mốc.
- `plot_forecasts.py` tạo actual_vs_predicted cho toàn val và phóng to 168 giờ lịch đầu. Tách đường 24 bước ở gốc hợp lệ đầu tiên. Không nối qua khoảng thiếu như thể dữ liệu liên tục.
- `plot_errors.py` tạo errors, lag_study, horizon_errors. Ghi n, MW, trục h hoặc p, đường mốc 0 cho sai số có dấu. Dải biến động CV phải ghi rõ là độ lệch chuẩn giữa fold.
- `rank_features.py` xuất bảng và importance.png, ghi rõ cách tính gain, không trộn gain với số lần chia.
- `build_tables.py` tạo bảng so sánh, lọc đúng protocol, đối chiếu khóa và làm tròn ở bước trình bày. `write_summary.py` đưa kết quả đã kiểm và nhận xét vào summary.md, không tự viết kết luận nếu thiếu dữ liệu.

### 11.4　Ba câu hỏi bắt buộc

**Q01 · XGBoost so với Linear Regression.** Dẫn bảng điểm trên base trước rồi đến X chọn. Nêu chênh MAE theo MW, RMSE, bias, giờ đỉnh và thời gian fit. Hồi quy tuyến tính dùng tổng có trọng số, còn XGB có thể học tương tác và ngưỡng. Kết luận theo từng thiết kế. Nếu hai metric chọn hai model khác nhau, ưu tiên MAE theo quy ước và trình bày đánh đổi.

**Q02 · Tăng p.** Lập bảng p, số mẫu tự nhiên, số mẫu chung, MAE train, mean và std MAE validation, thời gian fit. Nêu đoạn cải thiện, bão hòa hoặc suy giảm nếu có. Đối chiếu với E03 để xem thêm lag ngày hoặc tuần có đủ không. Ví dụ p=24 dùng đủ 24 cột, còn [1,2,3,24] chỉ có 4 cột.

**Q03 · Khi nào XGBoost phù hợp hơn ARIMA?** Trình bày điều kiện dữ liệu đủ lớn, cơ chế phi tuyến hoặc tương tác giữa nhiều lag, yêu cầu dự báo điểm và khả năng kiểm định ngoài mẫu. Nêu trường hợp nên thử ARIMA khi cấu trúc tuyến tính sau biến đổi hợp lý, cần tính diễn giải theo động học hoặc khoảng dự báo dựa trên giả định mô hình. Nếu mùa vụ nổi bật, thảo luận SARIMA. Nếu không fit ARIMA, dùng lập luận điều kiện, không tuyên bố thắng trên AEP.

## 12　🧰 Kế hoạch kiểm thử T01–T15

Mỗi test chạy trên dữ liệu tạo cục bộ, dùng thư mục tạm riêng. Không truy cập mạng, không ghi vào raw, không dùng điểm thật làm điều kiện pass. Dùng cấu hình nhỏ cho smoke test, giữ nguyên nguyên tắc chia thời gian. Nếu thư mục `__tests__` không được thu thập, kiểm bằng `python -m pytest --collect-only -q` và chạy chỉ định từng đường dẫn.

| Mã và file | Dữ liệu hoặc thao tác gây lỗi | Kỳ vọng để xác nhận hoặc sửa |
|---|---|---|
| T01 · test_read_aep.py, test_align_hours.py | Tệp sai header, giờ đảo, giờ lặp khác MW, mất giờ 09h, timestamp lệch phút | Sai schema bị chặn. Ô 09h còn ở đúng vị trí. Lý do lỗi và số hàng khớp |
| T02 · test_lag_features.py, test_rolling_features.py | Bảng 5 giờ ở §05, lag 0, window ≤ ddof, trùng tên | Khớp 2 dòng mẫu, chặn tham số sai. Kiểm mean và std đến dung sai 1e−6 |
| T03 · test_samples.py, test_profile_train.py | Thay nhãn tại t và tất cả giờ sau. Thay riêng giá trị val giả | X[t] không đổi. EDA train và quyết định chọn không đổi. Ma trận sau t có thể đổi đúng quy tắc |
| T04 · test_split_timeline.py | 6.000 ô giờ, thêm NaN rồi chia lại, thử chuỗi quá ngắn | Biên không dịch. Đúng 5 fold, 672 giờ mỗi fold. Báo lỗi nếu không đủ lịch sử |
| T05 · test_error_metrics.py, test_model_interfaces.py | Ví dụ hai nhãn ở §07, đảo khóa, dự báo NaN, model giả và model thật cấu hình nhỏ | Metric khớp tay, cấm khóa lệch, mỗi predict trả đúng số hàng, model không dùng chung trạng thái |
| T06 · test_reporting.py, test_artifacts.py | Đảo cột, thiếu cột gain, gain hòa, nạp lại model | Kiểm schema, trả tên đúng, giữ đồng hạng, cột không dùng bằng 0, dự báo sau nạp khớp |
| T07 · test_forecast_recursive.py | Model PlusOne, đổi số thực sau T, thử kiểm tra h=1 qua hai luồng, thiếu lịch sử đầu | Giữ nguyên đường 24 bước, đủ khóa, không đọc nhãn tương lai, ghi gốc thiếu lịch sử |
| T08 · test_model_selection.py | 8 tổ hợp × 5 fold, một cấu hình lỗi, hai cấu hình hòa, một tổ hợp có điểm NaN | Ghi đủ trạng thái, không chọn thiếu fold. Kiểm tiêu chí phá hòa và trường hợp bản gốc thắng |
| T09 · test_lab_config.py, test_entrypoint.py, test_notebook_execution.py | Đổi cwd, thiếu selection, kernel mới, run giả | Đường dẫn ổn định, lỗi CLI rõ ràng. Notebook chạy từ đầu trên fixture, đủ các mục trả lời |
| T10 · test_lab_contract.py, test_end_to_end.py, test_verify_run.py | Pipeline thu nhỏ từ CSV giả đến báo cáo. Cố tình sửa một dòng prediction, trùng khóa hoặc đổi checksum | Luồng sạch đạt, dữ liệu sửa bị phát hiện. Không phát hành kết quả sai |
| T11 · test_stage_access.py | Gắn bộ ghi thao tác tệp giả, thử truy cập raw, test, symlink, glob, stat sau ingest và thử ingest lần hai | Chặn trước I/O, bộ đếm truy cập vùng cấm bằng 0. Report chỉ thấy artifacts |
| T12 · test_two_splits.py | Tạo hai nguồn giả chỉ khác giá trị val, chạy lại quy trình với cùng mốc thời gian | Tập X train con, thống kê phân tích, điểm CV và lựa chọn không đổi. Hash toàn nguồn có thể đổi |
| T13 · test_model_interfaces.py | Kiểm Persistence một bước và 24 giờ với lịch sử thay đổi | h=1 bằng y(T), 24 giá trị từ cùng gốc giống nhau, không có baseline khác |
| T14 · test_two_splits.py | Đảo thứ tự, tạo nhóm trùng tại biên, gây thiếu một giờ, so p=1 và p=168 | Đúng hai biên, tỷ lệ thực ghi lại, không sinh test tại Silver/Gold, mốc val không phụ thuộc p |
| T15 · test_model_selection.py | Đưa holdout_val vào fit, tuning, early stopping hoặc cố gọi validate trước khi có selection hợp lệ | Chặn theo stage, provenance và ranh giới thời gian, ghi lý do và mã lỗi |

### 12.1　Kiểm T12 bằng cách thay đổi riêng nhãn validation

Đổi toàn bộ MW từ mốc val trở đi trên bản sao giả trong bộ nhớ. Tạo lại đặc trưng rồi so sánh đầy đủ các dòng train con. X của giờ đầu val vẫn phải giống nhau vì chỉ nhìn về quá khứ. Sang giờ thứ hai, lag_1 thay đổi là đúng đối với dự báo cập nhật từng giờ. Phép thử này không thay thế kiểm tra khóa lựa chọn và huấn luyện thật.

```python
base_y = pd.Series(np.arange(8000.), index=idx[:8000])
altered_y = base_y.copy()
altered_y.iloc[6400:] += 500
def all_gold_features(y):
    return design(y, list(range(1, 169)), [6, 24, 168])[0]

u, v = all_gold_features(base_y), all_gold_features(altered_y)
assert u.shape == (8000, 174)
pd.testing.assert_frame_equal(u.iloc[:6401], v.iloc[:6401])
assert v.iloc[6401]["lag_1"] - u.iloc[6401]["lag_1"] == 500
```

### 12.2　Fixture tích hợp tối thiểu

Dùng 1.000 giờ giả liên tục, y = 100 + 10 sin(2πt/24) + 0,01t, tạo trong thư mục tạm, t đảo thứ tự khi ghi. Dùng hai fold × 48 giờ, lịch sử 168 và H=24, giảm số cây và grid trong cấu hình riêng. Giữ hai tỷ lệ 80/20. Kết quả kỳ vọng là 800 giờ Bronze train, 200 giờ đóng băng, 640 giờ train con và 160 giờ val. Fit đầu có 544 giờ trước warm-up, 376 hàng sau lọc. Val đủ 6 đường trọn 24 giờ, 16 giờ cuối không đủ đường, vẫn chấm được một bước. Chạy lần hai với lỗi giả ở timestamp và MW để xác nhận cờ hợp lệ và độ phủ.

```python
def persistence(last, steps=1):
    if not np.isfinite(last) or steps < 1:
        raise ValueError("Thiếu giá trị tại gốc hoặc h sai")
    return np.full(steps, last, dtype=float)

assert persistence(120)[0] == 120 and persistence(140)[0] == 140
assert np.all(persistence(120, 24) == 120)
for stage in READ_DATA:
    for key in ["bronze/test", "raw"]:
        try:
            allow_read(stage, key, sealed=True, locked=True)
        except PermissionError:
            continue
        raise AssertionError((stage, key))
assert allow_read("develop", "gold/split/train", True) == "gold/split/train"
small = fixture.iloc[-1000:]
a, b, _ = ordered_split(small, "time")
c, d, _ = ordered_split(a, "time", gold=True)
assert [len(x) for x in (a,b,c,d)] == [800,200,640,160]
cv = make_cv_folds(pd.DatetimeIndex(c.time), folds=2, width=48)
assert len(cv[0][0]) - 168 == 376 and divmod(len(d),24) == (6,16)
```

**Phạm vi kiểm chứng** · Các ví dụ trên kiểm thuật toán thuần. T11 thực tế còn cần kiểm quyền hệ thống, thao tác ngoài dự kiến trong thư viện, cache, file tạm và symlink. T09–T10 cần notebook và CLI đã triển khai. Chỉ đánh dấu hoàn thành khi có log chạy tương ứng.

## 13　🛠️ Phát hiện sai, sửa và xác minh lại

<table>
<tr><th>🔎 Phát hiện</th><th>→ 🧩 Khoanh vùng</th><th>→ 🛠️ Sửa</th><th>→ 🔁 Kiểm lại</th></tr>
<tr><td>Dừng bước phụ thuộc, giữ bằng chứng lỗi</td><td>Tạo ví dụ nhỏ nhất tái hiện được sai lệch</td><td>Sửa tại hàm tạo ra lỗi, bổ sung test hồi quy</td><td>Chạy test lỗi cũ, nhóm liên quan, toàn suite và tái tạo đầu ra bị ảnh hưởng</td></tr>
</table>

| Triệu chứng | Kiểm tra nguồn lỗi | Phạm vi chạy lại |
|---|---|---|
| Giờ đích lệch, lag lấy sai ngày | So bronze/train trong giai đoạn Silver, trục đã align, thứ tự shift và xử lý DST | P03–P10. Hủy hiệu lực split và model cũ |
| Thay tương lai làm X quá khứ thay đổi | Tìm rolling không shift, center=True, bfill, nội suy qua mốc hoặc fit biến đổi trên toàn chuỗi | P04–P10 và T03 |
| Các model có n bằng nhau nhưng giờ khác nhau | So khóa đối xứng hai tập, kiểm mẫu chưa mask | P05–P10 và T04 |
| Tuning thắng bất thường | Kiểm model dùng lại giữa fold, biến nhãn trong X, val lọt vào eval_set, khóa cache thiếu tham số | Sửa nguyên nhân sớm nhất, chạy lại CV cùng T08 |
| Multi-step tốt bất thường hoặc h=1 không khớp | Kiểm bộ nhớ, gốc, ddof, thứ tự cột và nguồn lag | P08–P10 và T07. Nếu lỗi ở feature dùng chung, quay lại P04 |
| Điểm tổng khác CSV | Kiểm dấu sai số, trùng khóa, làm tròn, sai công thức RMSE gộp | Tính lại từ dự báo bất biến nếu chỉ sai báo cáo. Nếu sai metric chọn model, chạy lại P06 trở đi |
| Hình hoặc bảng sai nhãn | Đối chiếu đơn vị, gốc, số mẫu và đường dẫn manifest | P10 và T06, T09–T10. Không cần fit lại khi dữ liệu dự báo đúng |
| Sự cố lần ghi Bronze | Kiểm trạng thái công bố ngoài vùng khóa, tuyệt đối không đọc thử raw hoặc test | Dừng phiên nếu chưa xác định được trạng thái. Không tự công bố lại |
| Lỗi nguồn truy cập | Kiểm khóa logic, symlink và manifest, ghi sự cố | Hủy hiệu lực kết quả bị ảnh hưởng. Sửa quyền rồi kiểm lại trên fixture, không dùng test thật |
| Hai biên khác nhau giữa các thí nghiệm | So GoldReceipt, tìm chỗ dropna hoặc cắt theo số mẫu | Sửa phần chọn hàng và tái tạo CV trên cùng biên. Không thay biên Bronze đã khóa |

**U · Vòng lặp.** Trước khi mở val, dùng lỗi ngoài fold để đặt giả thuyết, đổi một yếu tố, chạy lại trên đúng các fold và lưu cả kết quả bất lợi. Nếu dùng nhận xét từ val để sửa mô hình thì đánh dấu val đã tham gia phát triển, không tuyên bố đây là kiểm chứng độc lập nữa. Cần dữ liệu tương lai mới cho kết luận độc lập. Không tự động chuyển sang Bronze test.

**Nhật ký sửa** · report/verification.json có check_id, phase, expected, observed, status, evidence_path, root_cause, fix, rerun_ids và remaining_risk. Không ghi đè bằng chứng thất bại. Chỉ đóng lỗi sau khi tái hiện được lỗi cũ, bản sửa vượt test và kiểm tra hồi quy không phát hiện lỗi mới. Nếu thiếu dữ liệu hoặc môi trường, đánh dấu blocked kèm điều kiện để tiếp tục.

**Chốt sau lỗi.** Nếu val đã được mở, không tự chạy lại validate sau khi sửa. Giữ bằng chứng lần chấm, ghi rõ phạm vi ảnh hưởng và lý do. Với lỗi trình bày, chỉ dựng lại báo cáo từ dự báo bất biến. Nếu sửa logic hoặc thay model sau khi thấy val, ghi kết quả mới là phát triển và cần thêm dữ liệu tương lai để đánh giá độc lập. Không mở Bronze test thay thế.

## 14　✅ Ma trận đối chiếu cuối cùng

| Mã | Phần đáp ứng | Bằng chứng khi hoàn thành Lab |
|---|---|---|
| B01 | P02–P03 · Dữ liệu | source_manifest, quality, EDA, T01 |
| B02 | P04 · Lag | Bảng 5 giờ, tên cột, T02 |
| B03 | P04 · X/y | schema, kích thước, kiểm tương lai T03 |
| B04 | P02, P05 · Hai lần chia thời gian | bronze_receipt, gold_receipt, folds, T04, T14 |
| B05 | P06 · XGBoost | Cấu hình, model base và kiểm nạp lại |
| B06 | P06, P09 · Dự đoán | one_step, metrics, T05, T10 |
| B07 | P06, P09 · Feature importance | importance.csv, lag đứng đầu hoặc đồng hạng, T06 |
| A01 | P04, P07 · Rolling | E04 so E01 và T02 |
| A02 | P08 · A02 · Multi-step | E07, multi_step, by_horizon, T07 |
| A03 | P07 · TimeSeriesSplit | E05, tuning, selection, T08 |
| A04 | P07, P09 · Random Forest | E06 và điểm cùng giờ đích |
| Q01 | P10 · Linear Regression | E06, số liệu và đánh đổi |
| Q02 | P10 · Số lag p | E02 so E03, đồ thị, chi phí và độ phủ |
| Q03 | P10 · So với ARIMA | Điều kiện lựa chọn, giới hạn bằng chứng |

### Kiểm soát bổ sung của V2

- [ ] T11 và T15 xác nhận giới hạn truy cập tệp và điều kiện khóa trước validate.
- [ ] T12 và T14 xác nhận hai mốc chia, độ phủ, tính độc lập của train và việc không tạo bản sao test.
- [ ] T13 xác nhận Persistence là baseline duy nhất ở cả hai giao thức.
- [ ] Báo cáo tách điểm CV và validation, không có điểm test. Một run hợp lệ có thể cho kết quả XGB thua baseline.

### Điều kiện bàn giao

- [ ] Xác nhận đúng AEP và MW, có nguồn, checksum và cách chạy từ môi trường sạch.
- [ ] Cây thư mục khớp dự án thực, README và `__tests__` đầy đủ. T01–T15 có bằng chứng chạy.
- [ ] Kiểm chứng được ít nhất một dòng X/y và một đường 24 giờ từ số liệu nguồn.
- [ ] Mỗi thí nghiệm có cấu hình, mốc thời gian, độ phủ và kết quả hoặc trạng thái lỗi minh bạch.
- [ ] Tính lại điểm từ CSV, kiểm model sau nạp lại và xác nhận notebook chạy được.
- [ ] Trả lời ba câu hỏi bằng bảng hoặc lập luận phù hợp. Ghi rõ hạn chế và rủi ro còn tồn tại.

**Tài liệu đối chiếu khi code** · [Nguồn Kaggle](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption?select=AEP_hourly.csv) · [TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) · [XGBoost Python API](https://xgboost.readthedocs.io/en/stable/python/python_api.html). Kiểm phiên bản cài thực trước khi dùng API. Những ô nghiệm thu trên dành cho lần triển khai và chưa được đánh dấu trong bản kế hoạch.
