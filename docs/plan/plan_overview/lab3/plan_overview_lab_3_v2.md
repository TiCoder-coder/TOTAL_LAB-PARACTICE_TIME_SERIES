# Lab 3 · Dự báo phụ tải điện AEP bằng Machine Learning

<div align="center">
<p>⚡ <strong>TIME-SERIES</strong>　·　🟤 Bronze　→　⚪ Silver　→　🟡 Gold　·　🔒 <strong>Test đóng băng</strong></p>
<p>PLAN OVERVIEW　/　V2.0　 ·　 02/01/2027　 ·　 XGBoost Regressor</p>
</div>

## 01　🎯 Quyết định thiết kế

**Mục tiêu** là chuyển chuỗi phụ tải đơn biến thành bài toán hồi quy có giám sát, dự báo giờ kế tiếp và xác định liệu XGBoost có giảm sai số so với việc giữ nguyên giá trị vừa quan sát. Thử thêm dự báo 24 giờ từ một gốc cố định. Đơn vị đánh giá là MW.

**Hai lần chia theo thời gian.** Sắp tăng trước từng lần chia. Lần đầu tách 80% lịch sử và 20% cuối ở Bronze. Sau khi lưu và xác nhận lần ghi đầu, không mở lại test. Chỉ nhánh train đi qua Silver và Gold. Sau khi ghi thành công gold/train, đọc lại, sắp tăng và chia tiếp 80% train, 20% validation. Không shuffle ở bất kỳ lần chia nào.

**Phạm vi nghiệm thu** · Kết quả gồm điểm CV và validation. Không có điểm test. Quy tắc giữ nguyên test của người dùng được ưu tiên hơn bước đánh giá test một lần trong §18 và §21 của tài liệu ML. Không mở test kể cả sau khi chọn xong mô hình. Không có bước tự động refit trên cả Gold rồi chấm test. Plan Detail V1.0 cần đồng bộ trước khi dùng để triển khai. Những chỉ dẫn cũ về đọc lại toàn CSV, lệnh final chấm test và baseline theo mùa hết hiệu lực trong kế hoạch này.

### 1.1　Quy ước dùng xuyên suốt

- **Một chuỗi đơn biến.** Chỉ khai thác lịch sử phụ tải AEP. Thời gian dùng làm khóa, kiểm tra độ trễ, chia mẫu và vẽ hình. Không đưa thời tiết, vùng khác hoặc đặc trưng lịch vào thí nghiệm chính.
- **Một bước.** Ký hiệu giờ đã biết cuối cùng là T, giờ đích là t = T + 1 giờ. Một hàng mang chỉ số t. Cột lag_1 là y tại T, nhãn là y tại t. Giả định số thực có sẵn ngay cuối giờ, ghi rõ nếu tình huống thực tế có độ trễ công bố.
- **Nhiều bước.** Tại cùng T, phát hành một đường dự báo từ T+1 tới T+24. Trong đường này tuyệt đối không đọc số thực sau T. So sánh riêng với dự báo từng giờ được cập nhật.
- **Đơn vị quyết định.** Dùng MAE để chọn cấu hình trên các fold thời gian. Dùng RMSE để xem mức nhạy với sai số lớn. Lưu số mẫu, chi phí và thời điểm để giải thích từng kết quả.

**Baseline duy nhất** · Persistence, còn gọi là naïve một bước, dự báo ŷ(T+1|T) = y(T). Với 24 bước, lặp cùng giá trị y(T) cho cả đường. Lag 24 và 168 chỉ là đầu vào tiềm năng của mô hình học máy. Linear Regression và Random Forest là đối thủ so sánh theo đề. ARIMA chỉ cần thảo luận điều kiện sử dụng.

### 1.2　Bản đồ yêu cầu

| Mã | Yêu cầu phải thể hiện | Điểm kiểm tra hoặc đầu ra |
|---|---|---|
| B01 | Chuẩn bị dữ liệu | Nhật ký nguồn, kiểm tra chất lượng, lưới giờ |
| B02 | Tạo lag features | Bảng lag có giờ đích và lịch sử đúng vị trí |
| B03 | Chia X và y | Danh sách cột, kích thước, kiểm tra khớp chỉ số |
| B04 | Chia train/test theo thời gian | Mốc chia, số dòng, sơ đồ fold, không xáo trộn |
| B05 | Huấn luyện XGBoost | Cấu hình ban đầu, mô hình XGBoost chỉ dùng lag |
| B06 | Dự đoán và đánh giá | Dự báo từng giờ, MAE, RMSE, biểu đồ sai số |
| B07 | Tìm lag ảnh hưởng mạnh nhất | Bảng gain đầy đủ và giải thích có điều kiện |
| A01 | Thêm rolling mean và rolling std | Đối chứng có và không có rolling |
| A02 | Dự báo multi-step | Dự báo cố định gốc và sai số từng chân trời |
| A03 | Tune hyperparameter bằng TimeSeriesSplit | Điểm từng fold, tiêu chí chọn và cấu hình thắng CV |
| A04 | So sánh với Random Forest | Cùng đặc trưng, gốc, nhãn và metric |
| Q01 | So sánh XGBoost và Linear Regression | Đối chiếu định lượng và diễn giải giả định |
| Q02 | Điều gì xảy ra khi tăng số lag p? | Đường sai số, số mẫu và thời gian theo p |
| Q03 | Khi nào XGBoost phù hợp hơn ARIMA? | Lập luận theo dữ liệu và nhu cầu dự báo |

## 02　⚡ Dữ liệu bắt buộc

**[Hourly Energy Consumption · robikscube trên Kaggle](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption?select=AEP_hourly.csv)**

Theo đề, bộ dữ liệu PJM ghi nhận phụ tải theo giờ trong hơn 10 năm. Lab chọn tệp **AEP_hourly.csv** cho vùng American Electric Power (AEP). Đại lượng dự báo là công suất phụ tải tính bằng megawatt (MW). Không cộng các giá trị MW rồi gọi tổng đó là MW tiêu thụ. Nếu tính năng lượng cần nêu phép tích phân theo thời gian và đơn vị MWh, ngoài phạm vi Lab này.

| Trường dự kiến | Kiểu sau khi đọc | Vai trò và quy tắc |
|---|---|---|
| Datetime | Timestamp | Khóa thời gian. Parse rõ định dạng, sắp tăng, kiểm tra trùng, thiếu, độ lệch phút và múi giờ |
| AEP_MW | Số thực | Duy nhất một chuỗi y. Kiểm tra giá trị thiếu, vô hạn, không hợp lệ và bất thường |

**Giới hạn xác minh.** Header dự kiến dựa trên [ví dụ sử dụng đúng tệp AEP](https://github.com/amarakramali/load-forecasting-xgboost). Phải đọc lại header CSV gốc khi triển khai. Chưa chốt số dòng, thời điểm đầu/cuối, múi giờ, số giờ thiếu hoặc trùng. Không thay bằng PJME_hourly.csv hay bảng tổng hợp nhiều vùng.

### 2.1　5W1H và bản chất dữ liệu

| Câu hỏi | Trả lời cho Lab 3 |
|---|---|
| What · Dự báo gì? | Phụ tải thực AEP_MW ở giờ đích, biến liên tục. Không gán lớp cao/thấp để thay bài toán chính |
| Why · Vì sao? | Kiểm tra giá trị bổ sung của học máy so với số đo gần nhất, đặc biệt vào các giờ biến động lớn |
| Who · Ai dùng? | Người làm Lab kiểm chứng phương pháp. Nhóm vận hành phụ tải là tình huống ứng dụng minh họa |
| Where · Phạm vi? | Một chuỗi AEP của PJM. Không suy rộng kết quả cho toàn bộ các vùng |
| When · Thời điểm? | Phát hành sau khi biết số đo giờ T, mục tiêu chính T+1, mở rộng T+1…T+24 |
| How · Cách kiểm chứng? | Lag và rolling nhân quả → CV mở rộng trong train con → khóa mô hình → chấm validation cố định |

## 03　🧭 Luồng thực thi và quyền truy cập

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

## 04　🧠 Ánh xạ 21 bước A–U của machine_learning_pipeline&rule.md

Sơ đồ A–U là khung tư duy. Lịch chạy theo §03 và nguyên tắc an toàn ở §14, §18, §21 của file quy tắc. Bước bảo vệ test đặt trước mọi EDA giá trị. Chốt metric và fold trước khi chạy tìm kiếm.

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

## 05　🏗️ Tổ chức thư mục và Clean Architecture

**Thư mục đích theo yêu cầu** là `/TOTAL_LAB-PARACTICE_TIME_SERIES/src/lab/lab_3`. Giữ nguyên cách viết PARACTICE. Cây dưới đây là thiết kế đề xuất theo khung đã cung cấp, chưa xác nhận cấu trúc thực trên máy. Trước khi tạo file, đọc hướng dẫn dự án, tái sử dụng cấu hình và tiện ích đã có.

### 5.1　Cây thư mục đầy đủ

Quy ước **mọi thư mục mã, cấu hình, notebook và thư mục gốc** có README.md cùng thư mục `__tests__` chứa README.md. Thư mục kiểm thử là điểm cuối, không lồng `__tests__` vô hạn. Giữ .gitkeep sẵn có theo khung và bổ sung README còn thiếu. Dữ liệu và kết quả tạo tự động lưu ngoài cây mã.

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

### 5.2　Trách nhiệm, phụ thuộc và cách đặt tên

| Khu vực | Tệp và trách nhiệm | Không đặt tại đây |
|---|---|---|
| Gốc | README hướng dẫn chạy, requirements cho phụ thuộc, .gitignore cho môi trường, cache và đầu ra. Kiểm thử toàn luồng bằng dữ liệu nhỏ tự tạo | CSV gốc, secret, mã huấn luyện |
| config | lab_3.yaml chứa giá trị có thể thay. README định nghĩa kiểu, đơn vị, giá trị mặc định, giới hạn | Mã Python, đường dẫn cá nhân cố định |
| notebook | Một notebook kể lại tiến trình và gọi các hàm đã kiểm tra. README nêu kernel, thứ tự chạy, cách đọc bảng | Bản sao của feature engineering hoặc vòng tuning |
| src | run_lab.py là điểm nối cấu hình, bộ đọc, mô hình, báo cáo và luồng ứng dụng | Logic cửa sổ, công thức metric |
| domain | forecast_spec định nghĩa tần suất, chân trời, lag. lag_features và rolling_features tách hai phép biến đổi. error_metrics tính từng chỉ số | I/O, đường dẫn, thư viện mô hình |
| application | ports mô tả giao diện đọc, ghi, fit, predict. build_samples trả X/y. split_timeline cấp mốc. evaluate_folds và tune_xgboost chấm và chọn. Hai file forecast tách hai chế độ dự báo. run_experiments chỉ điều phối | Đọc CSV trực tiếp, vẽ hình hoặc tự định nghĩa lại mô hình |
| infrastructure | read_config đọc và kiểm YAML. read_aep đọc nguồn. audit_hours phát hiện vấn đề. align_hours chuẩn hóa lưới. write_artifacts lưu kết quả và manifest | Tự quyết định giờ cắt hoặc model thắng |
| infrastructure/models | Một tệp cho mỗi họ mô hình. naive chỉ trả giá trị đã biết gần nhất. Các bộ bọc nhận cấu hình, tạo model mới và cung cấp fit/predict | Tuning, chọn fold hoặc đọc test |
| reporting | plot_series cho dữ liệu, plot_forecasts cho dự báo, plot_errors cho sai số, rank_features cho gain, build_tables cho bảng tổng hợp | Fit lại model hoặc sửa dữ liệu đầu vào |

**Chiều phụ thuộc.** Domain đứng độc lập. Application dùng domain và các giao diện trong ports. Infrastructure hiện thực giao diện, reporting tiêu thụ bảng kết quả. Điểm vào lắp các thành phần, notebook gọi cùng luồng. Dùng hàm thuần cho tác vụ không trạng thái. Chỉ tạo class khi cần giữ trạng thái model hoặc tập hợp cấu hình có kiểm tra.

**Quy ước tên.** Dùng snake_case, tệp hành động đặt theo động từ và đối tượng, mỗi tệp có một trách nhiệm chính. Tránh gom xử lý vào utils.py, helpers.py hoặc một class Lab3. Mỗi `__init__.py` chỉ xác định package hoặc xuất giao diện ổn định. Mỗi test đặt tên theo hành vi, ví dụ `test_lag_24_uses_exact_previous_day`.

**Mẫu README ở từng tầng.** Nêu mục đích, danh sách file, đầu vào/đầu ra và đơn vị, ví dụ gọi từ gốc, phụ thuộc được phép, trường hợp lỗi, lệnh kiểm thử. README của `__tests__` mô tả tình huống, dữ liệu giả, kết quả kỳ vọng và cách chạy riêng. README gốc có thêm link dữ liệu, sơ đồ, cài đặt, quy ước giờ, seed, cách tái lập và bảng liên kết với đề.

### 5.3　Các file bổ sung bắt buộc cho quy trình hai lần chia

Các tệp sau đã được đưa vào cây trên. Giữ mỗi tệp trong đúng tầng và cập nhật README của tầng đó.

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

## 06　🛠️ Quy trình triển khai chi tiết

### P00 · Đọc đề và kiểm tra điểm xuất phát

1. Đọc mục 01–05, mở ảnh đề cạnh bảng mã yêu cầu. Xác nhận đúng một vùng AEP, mục tiêu chính một giờ và đủ bốn phần nâng cao.
2. Xác định thư mục thật của repository, đọc AGENTS.md, README, môi trường Python, công cụ quản lý gói, quy ước notebook, test, lưu dữ liệu và Git. Kiểm tra thay đổi đang có. Không ghi đè notebook hoặc thay cấu hình chung.
3. Liệt kê file đã có, file cần thêm và phần có thể dùng lại. Khóa tên chỉ số thời gian, tên đặc trưng và định nghĩa nhãn trước khi viết logic.

**Điều kiện chuyển tiếp** — có đường dẫn gốc hợp lệ và một quy ước thống nhất cho giờ đích. Nếu cấu trúc thực khác sơ đồ, ghi bảng ánh xạ và giữ nguyên dữ liệu người dùng.

### P01 · Môi trường và cấu hình

Chạy từ thư mục lab_3. Nếu repo đã có môi trường và lockfile, dùng chúng trước. Nếu chưa có, đề xuất Python 3.11, môi trường ảo và hai danh sách phụ thuộc. Các lệnh sau là hướng dẫn cho giai đoạn triển khai khi các file tương ứng đã được tạo.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pip check
python -m ipykernel install --user --name lab3-aep --display-name "Lab 3 · AEP"
```

Trên Windows PowerShell, tạo bằng `py -3.11 -m venv .venv` và kích hoạt bằng `.\.venv\Scripts\Activate.ps1`. Chọn kernel của môi trường vừa tạo. Xác nhận interpreter trong notebook trùng môi trường dòng lệnh.

- **requirements.txt** gồm pandas, numpy, scikit-learn, xgboost, matplotlib, PyYAML, joblib, pyarrow và scipy cho Parquet và KDE.
- **requirements-dev.txt** gồm jupyterlab, ipykernel, nbformat, nbclient, pytest. Sau khi xác nhận tương thích, khóa phiên bản theo công cụ của dự án và ghi phiên bản thực vào từng lần chạy.
- **config/lab_3.yaml** đề xuất bên dưới. Giải đường dẫn tương đối từ lab_3, không dựa vào thư mục kernel. Ghi bản cấu hình đã giải vào thư mục kết quả. Không ghi khóa truy cập Kaggle.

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

**Kiểm tra cấu hình.** Các lag là số nguyên dương, không trùng. Cửa sổ lớn hơn ddof. Hai tỷ lệ train phải bằng 0,80. Từ chối shuffle=true hoặc freeze_test=false. Không kiểm tra sự tồn tại của raw hoặc test khi nạp cấu hình các stage sau ingest. Đủ lịch sử cho lag lớn nhất, năm fold và ít nhất một đường 24 giờ hợp lệ. Kiểm tra tên cột và quyền đọc/ghi. Gán seed cho random_state của XGBoost và Random Forest, không song song hóa đồng thời vòng tìm kiếm và từng model. Nếu máy hạn chế, hạ n_jobs trước khi thay thiết kế.


### P02 · B01, B04 · Nạp nguồn và chia Bronze một lần

1. Mở liên kết Kaggle ở §02. Chọn đúng AEP_hourly.csv. Nếu tải ZIP, chỉ trích tệp đó vào raw. Không đưa token vào notebook. Kiểm header và định dạng giờ. Ở bước này AEP_MW là nội dung cần bảo toàn, chưa khảo sát giá trị.
2. Gắn source_row và parse bản sao cột thời gian làm khóa. Nếu thời gian không thể sắp đúng, dừng trước khi công bố, sửa cách đọc và ghi nguyên nhân. Không tự xóa dòng, làm tròn giờ hoặc gán UTC. Nếu có offset xác minh được, dùng mốc thời gian thực đồng nhất. Nếu không, dùng nhãn giờ nguồn.
3. Sắp tăng ổn định theo thời gian, dùng source_row để giữ thứ tự trong nhóm cùng giờ. Lấy N dòng gốc. Mục tiêu n₁ = (4 × N) // 5. Lấy n₁ dòng đầu cho train, phần còn lại cho test. Không shuffle, không chia riêng theo giá trị MW, không chia trên lưới đã điền giờ.
4. Nếu cùng một timestamp nằm hai phía, chọn ranh giới giữa hai nhóm thời gian gần n₁ nhất, hòa thì chọn phía có ít dòng train hơn. Ghi số dòng thực và độ lệch tỷ lệ. Nếu không có biên hợp lệ với hai phần khác rỗng, dừng. Không đánh đổi trật tự thời gian để ép đúng tỷ lệ.
5. Kiểm trong bộ nhớ trước khi cam kết ghi. Hợp hai bộ source_row phải khớp nguồn đúng một lần, giao rỗng, max giờ train < min giờ test. Chỉ xuất hai cột gốc theo thứ tự đã sắp. Tạo biên nhận số dòng và biên giờ trong lúc ghi. Xác nhận hoàn tất ghi rồi niêm phong ngay. Lưu biên nhận ngoài test, không chứa các giá trị phụ tải test.
6. Từ đây mọi lệnh sau từ chối đọc cả raw lẫn test. Lần chạy lại bắt đầu từ bronze/train hoặc tầng được phép gần nhất, không tự gọi ingest. Nếu thấy biên nhận đã tồn tại thì chặn ghi đè, không mở thư mục test để xác minh lại.

### P03 · B01 · EDA kỹ thuật và preprocessing trên bronze/train

**Đầu vào duy nhất** là bronze/train. Đây còn chứa giai đoạn sẽ trở thành val nên chỉ áp dụng quy tắc đã định trước. Không ước lượng ngưỡng, phân vị, trung bình để điền thiếu, chọn lag hay xem phân phối để điều chỉnh model ở đây.

| Thao tác | Quy tắc cụ thể | Kiểm tra |
|---|---|---|
| EDA cấu trúc | Đọc tên cột, kiểu, kích thước, phạm vi thời gian, thứ tự, số khóa trùng và khoảng trống. Ghi số lỗi parse, không dùng chúng để tối ưu model | Đối chiếu số dòng với biên nhận train. Nếu lệch, dừng kiểm bộ đọc train |
| Kiểu dữ liệu | Chuyển MW sang số, đánh dấu ô rỗng, không parse được và vô hạn. Giữ nguyên bản gốc Bronze | Chỉ đánh dấu không hợp lệ theo quy tắc đã khóa. Số không dương cần cờ kiểm tra, không tự động xóa |
| Giờ lặp, DST | Giữ thông tin offset đã xác minh. Nhóm cùng giờ chưa giải thích được chuyển thành một ô thiếu có cờ ambiguous. Không tự lấy trung bình | Ghi source_row liên quan và số dòng gom. Không gán cùng giờ cho hai tập |
| Lưới 1 giờ | Dựng từ min đến max của bronze/train, kể cả hai đầu. reindex sau khi mốc giờ duy nhất. Nếu lệch phút/giây chưa lý giải thì dừng | Mỗi bước cách đúng một giờ trên trục đã chọn. Tuyệt đối không kéo lưới tới mốc test |
| Thiếu và dị biệt | Phân biệt missing_hour, missing_value, invalid_numeric, ambiguous_hour. Giữ NaN. Không bfill, nội suy hai phía, winsorize hoặc xóa đỉnh trước khi chia Gold | Đếm theo hợp cờ để tránh tính trùng. Không tạo nhãn thay thế |
| Xuất Silver | Ghi target_time, AEP_MW, cờ chất lượng, observed, tham chiếu nguồn vào silver/train/hourly.parquet | Nạp lại Silver, đối chiếu schema, giờ đầu cuối, số ô, thứ tự và cờ thiếu. Sai thì sửa bước này |

Kết quả Silver có thể nhiều hoặc ít dòng hơn bronze/train do dựng lưới và gom giờ trùng. Tách thống kê dòng thô khỏi thống kê ô giờ. Mọi quyết định học từ phân phối được dời đến P06–P08.

### P04 · B02–B03 và A01 · Tạo bảng học có giám sát

Với mỗi giờ đích t, tạo `lag_k = y.shift(k)` trên lưới đầy đủ. Dùng chính `y[t]` làm nhãn. Tạo rolling từ `past = y.shift(1)`, sau đó gọi `past.rolling(w, min_periods=w).mean()` và `past.rolling(w, min_periods=w).std(ddof=1)`. Tên cột ví dụ `lag_24`, `roll_mean_24`, `roll_std_24`. Thực hiện riêng cho mọi w trong YAML.

**Ví dụ tự kiểm, số liệu giả định.** Tại 08h, 09h, 10h, 11h, 12h, phụ tải lần lượt là 100, 110, 120, 140, 130 MW. Dùng cửa sổ 3 giờ để minh họa, độc lập với các cửa sổ thực nghiệm.

| Gốc T | Đích t | lag_1 | lag_2 | lag_3 | mean_3 | std_3 mẫu | Nhãn |
|---|---|---:|---:|---:|---:|---:|---:|
| 10h | 11h | 120 | 110 | 100 | 110,00 | 10,00 | 140 |
| 11h | 12h | 140 | 120 | 110 | 123,33 | 15,28 | 130 |

Tại 10h chưa được sử dụng 140. Hàng thứ hai chỉ hợp lệ khi đã nhận số thực lúc 11h. Nếu vẫn dự báo từ 10h thì phải thay 140 bằng dự báo giờ 11h. Đây là phép kiểm tra phân biệt hai chế độ của Lab.

1. Giữ bảng đầy đủ với cờ hợp lệ cho từng tập đặc trưng. Đánh dấu phần đầu chưa đủ lịch sử và hàng có nguồn thiếu. Không đưa cờ, giờ gốc, giờ đích, tên vùng hoặc nhãn vào X.
2. Tách X theo danh sách cột có thứ tự cố định và y là vector AEP_MW cùng index. Kiểm tra không trùng cột, cùng chiều dài, cùng giờ, không NaN ở mẫu dùng để fit hoặc chấm, mọi giờ nguồn nhỏ hơn giờ đích.
3. Xuất schema, kích thước, vài dòng mẫu và thống kê loại. Bộ lag cơ bản có 5 cột. Thêm 3 cửa sổ × 2 thống kê tạo 11 cột. Nếu dùng p liên tiếp thì số cột lần lượt là p và p+6.
4. Chỉ tạo trước các phép dịch và cửa sổ nhìn về quá khứ. Các phép học tham số như chuẩn hóa hoặc điền thiếu theo thống kê, nếu bổ sung, phải fit lại trong từng fold train. Quy trình chính không cần các phép này.

**Processing chỉ đọc silver/train.** Ghi gold/train/samples.parquet theo đúng lưới, gồm target_time, nhãn, lag_1…lag_168, các cột rolling, cờ hợp lệ và schema. Tập con 5 lag và các bộ p được chọn theo danh sách tên, không tạo nhiều bản chia. Khi thay cấu hình, tính độ dài lịch sử lớn nhất từ tất cả thiết kế đã khai báo. Giữ cả hàng thiếu và warm-up. Không dùng nhãn hoặc cờ hợp lệ làm X. Kiểm số hàng và toàn bộ index bằng Silver, quyền truy cập và thứ tự cột. Chỉ công bố Gold sau khi kiểm thành công.


### P05 · B04 · Chia Gold lần hai, tạo CV bên trong train con

1. Chỉ bắt đầu sau khi gold/train đã lưu xong. Nạp lại bằng read_allowed. Sắp xếp ổn định theo target_time tăng dần. Xác nhận không NaT, không trùng, mỗi bước cách một giờ. Nếu không đạt thì quay về Silver hoặc Gold để sửa, không chia tạm.
2. Lấy M là số hàng Gold **trước khi lọc thiếu**, n₂ = (4 × M) // 5. Dùng vị trí [0,n₂) cho gold/split/train, [n₂,M) cho gold/split/val. Không cắt lần nữa khi đổi p. Lưu hai tệp độc lập và mốc giờ đầu val trong manifest.
3. Kiểm hai phần không giao nhau, đều khác rỗng, max giờ train con < min giờ val, ghép theo thứ tự khôi phục đúng Gold, kể cả cờ thiếu. Sau khi công bố, đóng quyền đọc val cho toàn bộ bước phát triển. Giữ lịch sử trước biên làm ngữ cảnh, không sao chép nhãn train vào tập chấm val.
4. Chỉ từ gold/split/train, chạy [TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) với n_splits=5, test_size=672, gap=0. Tên test_size trong API là số giờ validation **nội bộ**. Không tham chiếu test Bronze. Gap=0 giả định biết ngay giá trị ở giờ trước và nhãn chỉ dài một bước. Nếu độ trễ công bố thay đổi, thiết kế lại lịch trước khi chạy.
5. Xác định biên fold trên lưới đủ trước, rồi lọc từng khoảng bằng cờ hợp lệ. Tách số mẫu tự nhiên của mỗi cấu hình khỏi giao giờ hợp lệ của cả nhóm. Khi so p dùng lịch sử 1–168 giờ đầy đủ và nhãn thật. Cùng tập fit và giờ chấm giữa các đối thủ. Nếu fold rỗng, báo số mẫu mất, không bỏ fold âm thầm.
6. Phần fit đầu dài n₂ − 5 × 672 giờ lưới. Yêu cầu dài hơn 168 giờ và còn hàng hợp lệ. Kiểm từng fold có fit_end < valid_start và valid_end < giờ đầu gold/split/val. Nếu thiếu, sửa cấu hình CV có lý do trên train con trước khi xem val, giữ nguyên hai mốc chia 80/20.

**Ví dụ kiểm tay.** 10.000 giờ đều, không lặp hay thiếu → Bronze 8.000 / 2.000 → Silver và Gold 8.000 → Gold con 6.400 / 1.600. CV đầu có 3.040 giờ fit, còn 2.872 hàng sau warm-up 168. Khi M khác số dòng Bronze train, các tỷ lệ 64% / 16% / 20% chỉ là minh họa. Luôn báo riêng số dòng thô, số giờ lưới và số mẫu dùng thật.

<table>
<tr><th>Trong gold/split/train</th><th>Lịch sử</th><th>Khối 1</th><th>Khối 2</th><th>Khối 3</th><th>Khối 4</th><th>Khối 5</th></tr>
<tr><td>Fold 1</td><td>Fit</td><td>Val nội bộ</td><td>—</td><td>—</td><td>—</td><td>—</td></tr>
<tr><td>Fold 2</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td><td>—</td><td>—</td><td>—</td></tr>
<tr><td>Fold 3</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td><td>—</td><td>—</td></tr>
<tr><td>Fold 4</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td><td>—</td></tr>
<tr><td>Fold 5</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Fit</td><td>Val nội bộ</td></tr>
</table>

### P06 · B05, B06, B07 · EDA chuyên sâu và mốc đối chứng

**Chỉ dùng gold/split/train.** Với quyết định có thể thay đổi tập biến, dùng phần fit đầu làm khảo sát ban đầu rồi xác minh trên các fold tiếp theo. Báo cáo tổng quan toàn train con chỉ dùng mô tả. Nếu quy tắc có tham số học được, ước lượng lại trên fit của từng fold, dùng transform cho validation nội bộ. Tại lần fit khóa, chỉ học từ train con. Không ghi đè giá trị trong Silver hoặc Gold.

| Góc nhìn | Phân tích cần làm | Bằng chứng và cách xử lý |
|---|---|---|
| Cấu trúc và nhãn | shape, dtype, giờ đầu cuối, đếm NaN theo cột, số giờ mất do lag, số chuỗi thiếu liên tiếp | Kiểm cờ hợp lệ, chứng minh không đưa nhãn, ID hoặc timestamp vào X |
| Đơn biến | Min, Q1, median, Q3, max, IQR, p01, p95, p99, mean, std, skewness, kurtosis. Histogram, KDE nếu đủ biến thiên và boxplot | Phân biệt lệch, đa đỉnh, đuôi dài. IQR chỉ đánh dấu nghi vấn. Kiểm giờ gần kề và cùng giờ tuần trước trước khi kết luận |
| Thời gian | Đường theo giờ, phóng to 168 giờ, trung vị ngày, heatmap thứ × giờ có số mẫu, khoảng thiếu theo tháng | Ghi biến động đỉnh, đáy và thay đổi mức. Không tự động thêm đặc trưng lịch hoặc sai phân vì thấy xu hướng |
| Quan hệ | Scatter y với lag 1/24/168, heatmap tương quan các lag và rolling, ACF trên đoạn đều liên tục đủ dài và phương sai dương | Ghi chiều dài đoạn, cỡ mẫu, sự trùng tín hiệu. Không chọn p bằng PACF lớn nhất hay bỏ biến chỉ vì tương quan thấp |
| Vùng hiếm | Xác định đỉnh bằng p95 của phần fit, giữ ngưỡng cho phần chấm tương ứng | So MAE đỉnh, số giờ, độ phủ và bias. Không có mẫu thì ghi không xác định, không điền 0 |

**Thực thi từng fold.** Tạo E00 bằng lag_1 trên các giờ đích chung. E01 dùng XGBRegressor theo YAML, X gồm đúng năm lag, y cùng timestamp. Tạo model mới cho mỗi fold. Fit trên các hàng hợp lệ của phần fit, dự báo trên phần validation nội bộ. Lưu MAE train, MAE/RMSE/bias ngoài fold, thời gian, số cột, số giờ, hash cấu hình và gain. Không chia ngẫu nhiên hoặc dùng lại model giữa fold.

### P07 · A01, A03, A04 · Thiết kế thực nghiệm có đối chứng

| ID | Biến thể | Giữ cố định | Câu hỏi |
|---|---|---|---|
| E00 | Persistence duy nhất | Giờ đích | Mô hình học máy có thêm giá trị gì? |
| E01 | XGB gốc với 1, 2, 3, 24, 168 | Cấu hình gốc | Bài cơ bản đạt chất lượng nào? |
| E02 | XGB với mọi lag từ 1 đến p | Tham số XGB gốc, không rolling, cùng mẫu | Tăng lượng lịch sử liên tiếp có ích không? |
| E03 | Lần lượt dùng {1,2,3}, thêm 24, sau đó thêm 168 | Như E02 | Lag ngày, tuần có ích khi thêm riêng không? |
| E04 | E01 cộng mean và std ở 6, 24, 168 giờ | Giữ nguyên model, mẫu và 5 lag | Rolling có giúp không? |
| E05 | XGB tuning trên bộ đặc trưng đã chọn | Cố định fold và bộ X | Tinh chỉnh có cải thiện so với tham số gốc trên cùng X? |
| E06 | Linear Regression và Random Forest | Cùng X đã chọn, cùng fold, cùng giờ như E05 | Hai đối thủ khác XGB về sai số và chi phí ra sao? |
| E07 | XGB đệ quy 24h và Persistence | Cùng gốc, cùng 24 nhãn | Sai số tăng hay giảm theo chân trời? |

**Quy trình lựa chọn.** Chạy E00–E04 theo thứ tự. Loại cấu hình trùng khỏi số lần fit, giữ liên kết ID để truy vết. Tính trung bình MAE không trọng số giữa 5 fold, báo cả độ lệch chuẩn giữa fold. Chọn bộ X của XGB có MAE thấp nhất trong E01–E04. Nếu hòa, dùng RMSE trung bình rồi ưu tiên ít cột hơn. Không dùng val cố định trong lựa chọn.

**Tuning.** Trên X đã chọn, E05 thử tích Descartes của 2 số cây × 2 độ sâu × 2 learning rate, tương ứng 8 cấu hình × 5 fold = 40 lượt fit nếu đủ dữ liệu. So với cấu hình gốc đã chạy trên cùng X. Mỗi ứng viên dùng model mới cho từng fold, giữ các tham số khác cố định. Không dùng val cố định làm eval_set, không dùng early stopping trên fold đang chấm. Ghi lỗi thay vì bỏ qua. Chỉ xét ứng viên có đủ điểm hữu hạn ở tất cả fold. Chọn theo MAE, sau đó RMSE, độ sâu thấp hơn rồi số cây ít hơn nếu hòa. Nếu cấu hình gốc tốt hơn, giữ cấu hình gốc.

**Đối thủ.** Fit LinearRegression có intercept và RandomForestRegressor theo YAML trên cùng X của E05. Báo riêng XGB cấu hình gốc và XGB sau chọn tham số. X đã được lựa chọn theo XGB, ngân sách tuning khác nhau nên bảng này chỉ kết luận cho các cấu hình đã thử. Bổ sung đối chứng cả ba model cùng bộ 5 lag E01 để giảm thiên lệch chọn biến. Không gộp hai bộ đặc trưng vào một hàng.

**Đánh giá thiết kế.** Tất cả chọn lựa ở trên dùng CV trong train con. Ghi dự báo ngoài fold riêng theo model, candidate và timestamp. Với E04 có thể tách E04a chỉ mean, E04b chỉ std, E04c cả hai để xác định phần đóng góp. Khi so sánh rolling, giữ cố định lag, fold, tham số, seed, ngân sách và tập giờ. Theo dõi khoảng cách MAE fit so với MAE ngoài fold. Cả hai cao so với Persistence gợi ý thiếu tín hiệu, fit thấp nhưng ngoài fold cao có thể do quá khớp hoặc đổi phân phối. Kiểm tra từng giai đoạn trước khi kết luận.

### P08 · A02 · Multi-step, refit và khóa lựa chọn

**Thử trong CV trước.** Dùng model XGB một bước đã chọn. Mỗi fold fit lại trên đúng phần fit. Gọi hàm đệ quy chỉ với chuỗi lịch sử chấm dứt ở T, cấu hình và model. Không truyền bảng X dựng sẵn của những giờ tương lai vào hàm này.

1. Trong từng khối chấm, gốc đầu là giờ ngay trước khối. Dịch gốc 24 giờ mỗi lần. Chỉ dùng các đường có đủ 24 giờ đích nằm trong khối. Yêu cầu lịch sử liên tiếp đủ cho lag và cửa sổ lớn nhất của model. Ghi riêng số gốc thiếu lịch sử hoặc thiếu nhãn thật. Hai bên so trên cùng gốc.
2. Với h=1…24, tạo đặc trưng từ buffer đến T+h−1. Dự đoán rồi nối **dự báo** vào buffer. Cập nhật rolling từ buffer, giữ nguyên thứ tự cột và ddof. Từ gốc mới được thay bằng lịch sử thực đã công bố đến gốc mới.
3. E00 phát hành cùng giá trị y(T) cho 24 bước. Chỉ sau khi sinh đường mới ghép actual theo khóa giờ. Báo MAE/RMSE/bias từng h, riêng h=1/6/12/24 và gộp mọi cặp gốc–h. Không trung bình RMSE thành RMSE gộp.
4. Kiểm h=1 trùng kết quả một bước cùng model, cùng lịch sử. Đổi số thật sau T trong fixture không được làm đổi đường 24 giờ từ T. Ở chế độ một bước, sau khi đã biết số thật T+1 thì X tại T+2 được thay đổi.
5. Khóa feature_spec, tham số, seed, schema, mặt nạ, phiên bản mã, mốc chia, giao thức và danh sách so sánh vào selection.json. Fit lại các model đã định trên toàn bộ hàng fit hợp lệ của gold/split/train. Không cộng val vào train. Lưu mô hình và so dự báo trước/sau nạp lại trên 5 hàng train với rtol và atol 1e−6. Nếu khác, sửa schema, dtype hoặc phiên bản trước khi mở val.

### P09 · Đánh giá trên gold/split/val và giải thích kết quả

**Đầu vào** gồm selection và model đã khóa, lịch sử cuối train con cùng gold/split/val. Không dùng train cha để lấy ngữ cảnh. Chạy một đợt đối chiếu với các model đã định. Trước mỗi phép chấm kiểm model_id, giờ đích, độ phủ và giao khóa. Không xáo trộn, fit bổ sung, early stopping hay tune trên val.

- **Một bước cập nhật mỗi giờ.** Ở t đầu val, lag_1 dùng số thực cuối train con nếu hợp lệ. Các t sau có thể dùng số thực val đã công bố trước t. Không cập nhật trọng số. So dự báo theo lô với từng giờ trên một đoạn để phát hiện lệch nhãn. Chấm E00, E01, XGB gốc trên X chọn, XGB đã chọn và E06 theo cùng mặt nạ. Ánh xạ alias cho cấu hình trùng.
- **Nhiều bước.** Áp dụng P08 riêng cho val. Mỗi gốc chỉ đọc lịch sử thực đến T. Cô lập hàm tạo nhãn khỏi hàm dự báo. Nếu thiếu dự báo do lỗi model, báo lỗi thay vì loại gốc khó. Không gộp hai giao thức vào cùng một điểm.

**Cách tính.** Đặt e = actual − prediction. Sai số dương nghĩa là dự báo thấp. Với n cặp hợp lệ, MAE = tổng |e| / n và RMSE = căn bậc hai của (tổng e² / n). Cả hai đều tính bằng MW. Báo bias = trung bình e, số mẫu và tỷ lệ giờ chấm được. Không chấm trên nhãn được điền. Mức giảm MAE so với đối chứng = 100 × (MAE đối chứng − MAE model) / MAE đối chứng. Nếu mẫu số bằng 0 thì chỉ báo chênh lệch MW.

**Đọc biểu đồ.** Vẽ toàn kỳ validation ở độ phân giải phù hợp, phóng to 168 giờ đầu, vẽ phần dư theo giờ và đường MAE theo h. Phân tích ít nhất một thời điểm dự báo thiếu và một thời điểm dự báo thừa nếu có. Không gán nguyên nhân thời tiết, lễ hoặc sự kiện khi dữ liệu chưa chứng minh.

**B07 · Lag quan trọng nhất.** Trích [gain của XGBoost](https://xgboost.readthedocs.io/en/stable/python/python_api.html) qua `get_booster().get_score(importance_type="gain")`. Gain là mức cải thiện trung bình của các lần chia dùng biến. Ghép lại toàn bộ cột theo tên, bổ sung 0 cho cột không được dùng, không nhầm thứ tự f0, f1 với số lag. Xếp giảm dần và báo đồng hạng. Nếu mọi gain đều bằng 0, thông báo model không phân biệt được lag.

- Bảng thứ nhất xếp riêng lag của E01. Bảng thứ hai xếp toàn bộ đặc trưng model cuối, kèm thứ hạng riêng trong nhóm lag. So sánh top lag qua các fold và lần fit cuối.
- Nếu cần kiểm tra độ bền, bỏ lag đứng đầu rồi fit lại trên **các fold train** để so MAE validation trên cùng mẫu. Nếu cột rolling chứa cùng tín hiệu, nêu khả năng thay thế thông tin.
- Gain không có dấu tác động và không chứng minh nhân quả. PACF đo tương quan riêng phần tuyến tính. Hai thứ hạng có thể khác nhau mà không mâu thuẫn.

**R · Độ ổn định và ý nghĩa thực tiễn.** Với so sánh chính một bước, tính d(t) = |e_Persistence(t)| − |e_XGB(t)| trên các giờ chung. Trung bình d dương cho biết XGB giảm MAE bao nhiêu MW. Báo thay đổi theo phần trăm và chi phí. Đề xuất khoảng tin cậy 95% bằng bootstrap khối liên tiếp cho chuỗi d trên val nếu đủ dữ liệu và phụ thuộc thời gian phù hợp. Chọn trước khối 168 giờ, kiểm độ nhạy 24 giờ, 2.000 lần, seed 42. Chỉ lấy khối trong đoạn liên tục, không ghép qua giờ thiếu. Không làm xáo trộn dữ liệu fit hoặc thay thứ tự chia. Nếu quá ít khối, độ phủ thấp hoặc có thay đổi chế độ mạnh, chỉ báo thống kê mô tả và giới hạn. Không áp t-test độc lập lên từng giờ hoặc xem 5 fold chồng lịch sử là 5 mẫu độc lập.

**S · Phân tích lỗi.** Ghi 5W của mỗi con số gồm metric, tập, phiên bản/thời điểm, lý do so với mốc và nhóm giờ. Chọn trường hợp thiếu và thừa lớn, so cùng giờ có dự báo tốt. Tách sai nhãn, lỗi timestamp, mất lịch sử, tín hiệu thiếu, đỉnh hiếm và dịch chuyển phân phối. Với mỗi nhóm, báo số ca, MAE và tổng |e|, xếp ưu tiên theo tần suất × MAE. Tránh cộng trùng các nhóm chồng lấn.

**T · Giải thích cục bộ.** Chọn một dự báo sai lớn và một dự báo gần đúng. Hiển thị lag, rolling, giá trị thật, Persistence và XGB. Nếu dùng SHAP, lưu phiên bản, chỉ dùng mẫu nền từ train con và kiểm tổng đóng góp cộng giá trị nền khớp dự báo trên cùng thang đo. Không hoán vị ngẫu nhiên các giờ của chuỗi gốc. Nếu không chạy SHAP, ghi đây là phân tích trường hợp, không gán đóng góp định lượng.

### P10 · Notebook, trả lời đề và vòng lặp cải tiến

Notebook trình bày theo mạch **5W1H → biên nhận Bronze → EDA kỹ thuật → Silver → Gold → hai tập con → EDA phân tích → CV → so sánh → validation → lỗi và gain → trả lời đề**. Chỉ đọc kết quả được phép của từng stage. Không tự chạy lại ingest hoặc mở raw khi Restart & Run All.

| Câu hỏi | Nội dung cần giải thích | Bằng chứng phải dẫn |
|---|---|---|
| Q01 · XGBoost so với Linear Regression | Hồi quy tuyến tính kết hợp các lag theo trọng số cố định. Cây tăng cường có thể học ngưỡng và tương tác. Nêu đánh đổi về độ phức tạp, chi phí, khả năng giải thích và sai số tại đỉnh | Điểm cùng giờ với cả bộ E01 và bộ đã chọn, chênh lệch MAE/RMSE, thời gian fit. Không mặc định XGB thắng |
| Q02 · Khi tăng p | Mở rộng lịch sử có thể bắt được chu kỳ, đồng thời tăng số cột, trùng tín hiệu, thiếu mẫu và nguy cơ quá khớp. p là số lag liên tiếp trong E02, không phải chỉ số lớn nhất của bộ lag thưa | Bảng p, số mẫu tự nhiên và mẫu chung, điểm train/validation, độ phân tán qua fold, chi phí. Đối chiếu E03 tại 24 và 168 |
| Q03 · Khi nào XGBoost phù hợp hơn ARIMA? | Ưu tiên thử XGB khi có đủ mẫu, quan hệ phi tuyến, ngưỡng hoặc tương tác giữa lag. Ưu tiên thử ARIMA khi cấu trúc tuyến tính sau biến đổi hợp lý, dữ liệu hạn chế hoặc cần khoảng dự báo dựa trên mô hình. Nếu mùa vụ mạnh, xét SARIMA | Liên hệ kết quả rolling, p, sai số và giả định. Đề hỏi điều kiện lựa chọn. Nếu chưa fit ARIMA thì không tuyên bố XGB thắng ARIMA trên AEP |

**U · Vòng lặp.** Trước khi mở val, dùng lỗi ngoài fold để đặt giả thuyết, đổi một yếu tố, chạy lại trên đúng các fold và lưu cả kết quả bất lợi. Nếu dùng nhận xét từ val để sửa mô hình thì đánh dấu val đã tham gia phát triển, không tuyên bố đây là kiểm chứng độc lập nữa. Cần dữ liệu tương lai mới cho kết luận độc lập. Không tự động chuyển sang Bronze test.

## 07　📦 Đầu ra và cách gọi dự kiến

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

## 08　✅ Kiểm tra, xử lý lỗi và nghiệm thu

| Mã | Phép kiểm tra khi triển khai | Điều kiện đạt |
|---|---|---|
| T01 | CSV sai cột, sai thứ tự, dòng trùng và giờ bị khuyết | Dừng đúng lúc hoặc ghi cờ, không làm các giờ cách nhau hai tiếng thành lag 1 |
| T02 | Dùng bảng năm giá trị ở P04 | Khớp hai dòng X/y, rolling và std theo ddof đã khai báo |
| T03 | Thay nhãn hiện tại và toàn bộ tương lai | X của giờ đích đang xét giữ nguyên. Dòng thiếu lịch sử không được dùng |
| T04 | Kiểm cả hai lần chia với chuỗi bị đảo và nhóm giờ trùng ngay biên | Tăng dần, không giao khóa, đúng số lượng hoặc có lý do sai lệch. Kiểm Bronze chỉ tại lần ghi và trên dữ liệu giả |
| T05 | Chạy model trên chuỗi giả nhỏ, kiểm metric với actual [10,20], dự báo [8,21] | MAE = 1,5 MW, RMSE = √2,5 MW, bias = 0,5 MW. Không có dự báo vô hạn |
| T06 | Đảo thứ tự cột khi nạp lại model, kiểm feature không được chia | Bắt lỗi hoặc phục hồi đúng schema. Gain của cột không dùng là 0 |
| T07 | Đổi nhãn tương lai, kiểm h=1 và số bước | Đường cố định gốc không đổi. Đủ 24 bước duy nhất mỗi gốc. h=1 khớp one-step cùng đầu vào |
| T08 | Kiểm nhật ký tìm kiếm và lựa chọn | 8 tổ hợp, 5 fold mỗi tổ hợp hoặc có lỗi giải thích. Không chọn theo test |
| T09 | Chạy notebook từ kernel sạch trên dữ liệu thử có cấu hình nhỏ | Không phụ thuộc trạng thái cũ. Báo cáo câu hỏi, đường dẫn và đơn vị đầy đủ |
| T10 | Đối chiếu file validation với dự báo | Tính lại được metric từ CSV, không trùng khóa, đủ B01–B07, A01–A04 và Q01–Q03 |
| T11 | Dùng bộ theo dõi thao tác tệp giả lập, chặn cả stat, glob, symlink và đọc raw sau ingest | Không có lần truy cập test sau khi niêm phong. Nếu có, dừng ngay, ghi sự cố và không công nhận run sạch |
| T12 | Thay giá trị val trong fixture, giữ nguyên thời gian và train | EDA phân tích, bộ X train, các fold, tham số và model khóa không thay đổi. Điểm val có thể đổi |
| T13 | So E00 một bước và đệ quy với lịch sử tăng đều | Một bước bằng giá trị gần nhất, cả đường cố định gốc bằng y(T). Không có baseline thứ hai |
| T14 | Đếm các tầng được tạo trong fixture, cắt Gold trước lọc, so biên khi đổi p | Không có test dưới Silver hoặc Gold. Giờ đầu val cố định, chỉ số hàng hợp lệ được đổi |
| T15 | Thử cho val vào fit hoặc dùng val làm eval_set trong tuning | Bị chặn bởi kiểm tra nguồn và giờ. Nhật ký CV chỉ có chỉ số trong gold/split/train |

**Cách sửa khi kiểm tra thất bại.** Giữ bằng chứng lỗi và run_id. Tạo fixture tối thiểu, sửa tại hàm sinh lỗi, chạy lại test vừa hỏng, nhóm liên quan rồi toàn bộ suite. Tạo lại đầu ra phụ thuộc từ tầng sạch gần nhất. Không sửa file test hoặc dùng lại raw. Sai mốc giờ Bronze phát hiện sau khi khóa thì dừng và báo biên nhận không hợp lệ, không tự chia lại. Sai thống kê Silver thì tạo lại từ bronze/train. Sai lag thì tạo lại từ Silver và vô hiệu hóa kết quả CV cũ. Sai trình bày thì tái tạo báo cáo từ bảng đã kiểm. XGBoost thua Persistence là kết quả khoa học hợp lệ.

### Danh sách kiểm cuối cho người làm Lab

- [ ] Đọc đúng tệp AEP, lưu bản gốc và nhật ký giờ bất thường.
- [ ] Trình bày đủ bảy bước trong notebook với bằng chứng ở từng bước.
- [ ] Tách rõ kết quả XGB chỉ lag, rolling, tuning, các đối thủ và nhiều bước.
- [ ] Giải thích top lag, so sánh Linear Regression, khảo sát p và thảo luận ARIMA.
- [ ] Kiểm tra mọi thư mục mã có README.md và `__tests__/README.md`. Chạy lại test và notebook.
- [ ] Xác nhận bảng, hình, đơn vị và mã lần chạy khớp nhau. Ghi điều chưa kiểm chứng thay vì suy đoán.

> 📌 **Điểm kết thúc của bản kế hoạch.** Đủ phạm vi để chuyển sang triển khai và kiểm thử. Các ô trên chỉ được đánh dấu khi có kết quả chạy thật. Không đặt điều kiện XGBoost phải thắng và không bịa ngưỡng chất lượng mà đề chưa cho.
