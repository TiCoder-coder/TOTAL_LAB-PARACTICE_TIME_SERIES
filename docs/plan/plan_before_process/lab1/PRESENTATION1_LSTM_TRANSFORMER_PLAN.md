# PRESENTATION1 — Kế hoạch code demo: LSTM vs Transformer và trình bày lại Lab 1

- **Motivation/Background**: Nhóm chọn topic "Deep Learning cho dự báo chuỗi thời gian: LSTM và Transformer". Người phụ trách code demo cần hai notebook trên dữ liệu AirPassengers: một cho topic, một trình bày lại Lab 1 đã xong ở nhánh `lab1.v6`.
- **Purpose**: Chốt phạm vi, cấu trúc, tham số và cách kiểm chứng trước khi viết code. Không viết code trước khi người phụ trách duyệt plan này.
- **Overview Pipeline**: Đọc cấu hình và module của `lab_1` trên `lab1.v6`, đối chiếu rule PyTorch và rule logging/checkpoint, rồi lập kế hoạch này. Mỗi phần theo quy trình: define problem → 5W1H → demo code → sản phẩm.
- **Detailed Plan**: §1 Phạm vi đã chốt; §2 Dùng lại; §3 Viết mới; §4 Thiết kế demo Phần 1; §5 Phần 2; §6 Kiểm chứng; §7 Điểm cần người phụ trách quyết định; §8 Giả định và rủi ro; §9 Duyệt và nhật ký.
- **References**: [LAB1-PLAN.MD](../../plan_overview/lab1/LAB1-PLAN.MD), [config.yaml](../../../../src/lab/lab_1/config/config.yaml), [LOGGING_CHECKPOINT_RULES.md](../../../../.agents/rules/LOGGING_CHECKPOINT_RULES.md), [PYTORCH_FRAMEWORK_RULES.md](../../../../.agents/rules/PYTORCH_FRAMEWORK_RULES.md), [NOTEBOOK_HEADER_CONVENTION.md](../../../../.agents/rules/NOTEBOOK_HEADER_CONVENTION.md), [RESULTS_REPORTING.md](../../../../.agents/rules/RESULTS_REPORTING.md), [rule_code.md](<../../../rule_for_human&AI/rule_code/rule_code.md>), [LAB1-REPORT.MD](../../../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD).
- **Created**: 2026-12-12T22:50:00+07:00
- **Last Updated**: 2026-12-14T23:45:00+07:00

[STATUS: ĐÃ TRIỂN KHAI — CHỜ PHIÊN GITHUB TẠO NHÁNH presentation1.v1]

> Trước khi triển khai, hãy làm rõ với tôi những điểm mà bạn chưa rõ ràng, bạn còn đang cho là giả định nếu như tôi không cung cấp đủ ngữ cảnh.

---

## 1. Phạm vi đã chốt (người phụ trách trả lời trực tiếp, 2026-12-12)

| Mục | Nội dung |
|---|---|
| Nhánh | `presentation1.v1`, tạo local từ `origin/lab1.v6`. Mọi thao tác git/GitHub do phiên GitHub làm, không phải phiên code. |
| Dữ liệu | AirPassengers, 144 tháng, 1 biến. |
| Thời lượng | Khoảng 20 phút. |
| Sản phẩm | Notebook + sơ đồ so sánh LSTM và Transformer. Không có slide. |
| Quy trình | Define problem → 5W1H giới thiệu chủ đề → demo code → sản phẩm, lặp lại cho từng phần. |
| Phần 1 | LSTM biểu diễn thông tin quá khứ; attention; dự báo đơn biến/đa biến và nhiều bước; yêu cầu dữ liệu, chi phí tính toán, giới hạn. Cơ chế là chính, train thật cả hai và so sánh. |
| Phần 2 | Trình bày lại Lab 1 đã xong, không viết phân tích mới. |
| Thư viện DL | PyTorch. `torch` ghi vào requirements riêng của `presentation_1`. |
| Tham số Phần 1 | Cửa sổ 24 tháng, dự báo 12 tháng, 12 tháng cuối làm test, chuẩn hóa theo train, baseline seasonal naive, MAE/RMSE, seed cố định, đặc trưng đa biến: month sin/cos, năm, rolling mean 12. |

---

## 2. Dùng lại, không sửa (trên `lab1.v6`)

| Cần gì | Dùng |
|---|---|
| Nạp dữ liệu sạch | `load_preprocessed_dataset` trong [data_loader.py](../../../../src/lab/lab_1/src/data_loader/__init__.py) |
| Đọc cấu hình kiểu YAML | Cùng cách làm của [config_loader.py](../../../../src/lab/lab_1/src/config_loader/__init__.py) |
| Lưu hình, CSV, JSON | `save_figure`, `save_dataframe_csv`, `save_summary_json` trong [artifact_io.py](../../../../src/lab/lab_1/src/artifact_io/__init__.py) |
| Phần 2 | Các module và `results/exercise_1..6` của [lab_1](../../../../src/lab/lab_1/README.md) |
| Cách import | Thêm thư mục `src` vào `sys.path` rồi `from <module> import ...`, như các notebook Lab 1 |

Không sửa bất cứ file nào của `lab_1`, `.agents/`, `LAB1-PLAN.MD`.

---

## 3. Viết mới

Thư mục gốc: `src/presentation/presentation_1/`.

```text
src/presentation/presentation_1/
├── README.md
├── requirements.txt
├── config/
│   ├── README.md
│   ├── config.yaml
│   └── __tests__/test_p1_config.py
├── src/
│   ├── README.md
│   ├── settings_loader.py
│   ├── window_dataset.py
│   ├── models.py
│   ├── train.py
│   ├── evaluation.py
│   ├── mechanism_tools.py
│   ├── cost_benchmark.py
│   ├── diagram.py
│   └── __tests__/ (một file test cho mỗi module)
├── notebook/
│   ├── README.md
│   ├── 01_lstm_transformer_forecasting.ipynb
│   ├── 02_lab1_recap.ipynb
│   └── __tests__/ (smoke test cho hai notebook)
├── results/
│   ├── part_1_lstm_transformer/
│   └── part_2_lab1_recap/
└── __tests__/test_presentation1_deliverables.py
```

Tên module không trùng tên module của `lab_1` (`config_loader`, `data_loader`, `visualization`, `artifact_io`), vì cả hai thư mục cùng nằm trên `sys.path` khi chạy Phần 2.

| Module | Việc đơn nhiệm |
|---|---|
| `settings_loader.py` | Đọc `config.yaml` của presentation_1, trả về đường dẫn. |
| `window_dataset.py` | Cắt cửa sổ trượt 24 → 12, chia train/test theo thời gian, chuẩn hóa chỉ bằng thống kê của train, sinh đặc trưng đa biến (month sin/cos, năm, rolling mean 12 chỉ dùng quá khứ). |
| `models.py` | `LSTMForecaster` và `TransformerForecaster` (encoder nhỏ, đầu ra 12 giá trị một lần), `set_seed`, chọn device động. |
| `train.py` | Vòng huấn luyện và điểm vào dòng lệnh; lưu checkpoint, lịch sử loss, dự báo. |
| `evaluation.py` | Seasonal naive, MAE, RMSE, bảng so sánh 4 cấu hình + baseline. |
| `mechanism_tools.py` | Tính tay các cổng LSTM (input/forget/output) theo từng bước thời gian từ trọng số đã train; lấy trọng số attention của Transformer. |
| `cost_benchmark.py` | Đếm tham số, đo thời gian một lượt forward theo độ dài cửa sổ để minh họa chi phí tính toán. |
| `diagram.py` | Vẽ sơ đồ so sánh LSTM và Transformer xử lý cùng một cửa sổ (PNG và SVG). |

---

## 4. Thiết kế demo Phần 1 (notebook `01`)

1. **Define problem**: dự báo 12 tháng kế tiếp từ 24 tháng gần nhất, câu hỏi nghiệp vụ lấy từ báo cáo Lab 1.
2. **5W1H** giới thiệu LSTM, attention, bài toán dự báo.
3. **Cơ chế**:
   - LSTM: hình các cổng input/forget/output và cell state theo từng tháng của một cửa sổ thật.
   - Transformer: ma trận attention 24×24 và trọng số attention trung bình theo độ trễ, kiểm xem có đỉnh ở lag 12 hay không.
   - Sơ đồ so sánh hai kiến trúc trên cùng cửa sổ (sản phẩm riêng).
4. **Bốn cấu hình**: LSTM và Transformer × đơn biến và đa biến, đều dự báo trực tiếp 12 bước (không đệ quy).
5. **Kết quả**: bảng MAE/RMSE trên 12 tháng test, so với seasonal naive; hình dự báo chồng thực tế.
6. **Chi phí và giới hạn**: số tham số, thời gian train, benchmark thời gian theo độ dài cửa sổ (24, 48, 96, 192, 384), số mẫu train thực tế (khoảng 100) và vì sao đây là giới hạn.
7. **Sản phẩm**: hình và bảng đã lưu ở `results/part_1_lstm_transformer/`, kèm khối 5W1H cho mỗi bảng số liệu theo `RESULTS_REPORTING.md`.

Mọi tham số (độ dài cửa sổ, horizon, kích thước mô hình, số epoch, learning rate, seed, danh sách độ dài benchmark) nằm trong `config.yaml`, không viết cứng trong code hay notebook.

---

## 5. Phần 2 (notebook `02`)

- Đọc `summary.json` và hình đã có trong `lab_1/results/exercise_1..5` và báo cáo ở `exercise_6_final_report`.
- Chạy trực tiếp một số lời gọi nhẹ vào module `lab_1` (nạp dữ liệu, tính ACF/PACF, phân rã) để có "demo code" thật; không viết phân tích mới.
- Theo quy trình: define problem (câu hỏi nghiệp vụ của báo cáo Lab 1) → 5W1H giới thiệu Lab 1 → demo → kết luận của báo cáo.
- Phần nối với Phần 1 (vì sao chọn cửa sổ 24, chu kỳ 12, cách chia train/test) chỉ trích lại số của Lab 1, không thêm phân tích.

---

## 6. Kiểm chứng

1. Chạy toàn bộ test của `lab_1` trước khi code để có mốc, và sau khi code để chắc không phá gì.
2. Test của `presentation_1`: dựng cửa sổ đúng hình dạng và không rò rỉ (chuẩn hóa chỉ từ train, rolling mean chỉ dùng quá khứ), seasonal naive tính đúng trên ví dụ nhỏ, cổng LSTM tính tay khớp với `nn.LSTM`, trọng số attention mỗi hàng cộng bằng 1, cùng seed cho cùng kết quả.
3. Notebook chạy từ đầu và lưu output; smoke test kiểm tiêu đề đầu notebook, các heading bắt buộc, không có comment trong cell code, không có output lỗi, đủ hình, theo mẫu test của Lab 1.
4. Số liệu trong notebook và `summary.json` phải trùng nhau; kết quả báo đúng như đo được, kể cả khi mô hình DL không thắng baseline.

---

## 7. Điểm cần người phụ trách quyết định trước khi code

| # | Vấn đề | Đề xuất của phiên code |
|---:|---|---|
| 1 | `LOGGING_CHECKPOINT_RULES.md` ghi "Notebooks never train": vòng huấn luyện không được nằm trong notebook, mọi output do script ghi tự động. Việc này mâu thuẫn với "demo code" chạy trực tiếp. | Train bằng `src/train.py` chạy từ dòng lệnh, ghi checkpoint và kết quả vào `results/`. Notebook chỉ nạp kết quả; nếu muốn demo trực tiếp, cell gọi lệnh `train.py` (rule cho phép "invoke a documented script command"). |
| 2 | Rule checkpoint đòi lưu đủ trạng thái (optimizer, RNG, history) và `weights_only=True`, đồng thời đặt run ở `experiments/`. Repo hiện không có thư mục `experiments/`. | Lưu checkpoint đủ khóa theo rule vào `results/part_1_lstm_transformer/runs/`, nạp bằng `weights_only=True`; ghi rõ chỗ khác với cây `experiments/` trong rule. |
| 3 | Rule PyTorch yêu cầu tập validation và best checkpoint; với ~100 mẫu train, tách validation làm mẫu train còn ít hơn. | Không tách validation, train số epoch cố định trong config, chỉ lưu checkpoint cuối; ghi vào notebook là điểm khác rule. |
| 4 | Một seed cho kết quả không chắc chắn với dữ liệu nhỏ. | **Đã duyệt (sửa so với đề xuất):** chạy 5 seed (`42..46`) và báo trung bình ± độ lệch, đồng thời báo riêng kết quả seed 42 (seed 42 là một trong năm seed). Cả hai bảng đều lưu và hiển thị; bảng tiêu đề là trung bình ± độ lệch của 5 seed. Không chọn bên "tốt hơn" theo MAE trên tập test (12 điểm), vì như vậy là chọn trên chính tập test. |
| 5 | Notebook cần chạy để lưu output, nhưng máy có thể thiếu `pytest`, `ipykernel`, `nbclient` trong môi trường dùng chung. | Bước 0: kiểm môi trường (kết quả kiểm lần đầu không chắc vì chạy với cờ `-I`); thiếu gói nào thì hỏi bạn trước khi cài. |
| 6 | Định dạng sơ đồ. | PNG và SVG vẽ bằng matplotlib trong `diagram.py`, lưu vào `results/part_1_lstm_transformer/`. |

---

## 8. Giả định và rủi ro

| # | Nội dung |
|---:|---|
| 1 | Chỉ 144 điểm: mô hình DL nhiều khả năng không thắng seasonal naive. Đây là suy luận, chưa đo. Notebook trình bày đúng kết quả đo được. |
| 2 | Rolling mean 12 cho 11 tháng đầu chưa đủ dữ liệu. Giả định dùng `min_periods=1` (chỉ dùng quá khứ); đổi thì nói với tôi. |
| 3 | Transformer là encoder nhỏ có positional encoding, đầu ra 12 giá trị một lần. Kích thước mô hình đặt trong config; chưa chạy thử nên chưa biết có hội tụ ổn định không. |
| 4 | Code mới không có comment và không có docstring (Rule 034–036 của `rule_code.md`), dù code `lab_1` có docstring. |
| 5 | Chạy trên CPU là đủ vì mô hình nhỏ; không hardcode `cuda`. |
| 6 | Dữ liệu `data/raw/AirPassengers.csv` bị `.gitignore`; máy mới cần token Kaggle theo `ENV_SETUP_GUIDE.md`. |
| 7 | Không đụng file chung của `lab_1`, nên không có xung đột khi các nhánh khác merge. |

---

## 9. Duyệt và nhật ký

| Thời điểm | Sự kiện |
|---|---|
| 2026-12-12 | Phạm vi §1 được người phụ trách trả lời qua hỏi đáp. Plan viết ở trạng thái DRAFT. |
| 2026-12-12 | Người phụ trách duyệt plan, chọn đề xuất cho cả 6 điểm §7, riêng điểm 4 đổi thành "5 seed trung bình ± độ lệch và 1 seed 42, báo cả hai". |
| 2026-12-12 | Điều chỉnh khi bắt đầu code: `.gitignore` chặn `*.pt`, `*.pth` và `runs/`, nên checkpoint chỉ nằm ở máy (`results/part_1_lstm_transformer/checkpoints/`). Mọi số liệu và hình dùng cho demo (CSV, JSON, PNG, SVG) do `train.py` ghi ra và được commit; notebook và test không phụ thuộc checkpoint. |
| 2026-12-12 | Điều chỉnh tên test: mỗi file test có tiền tố `test_p1_` (thư mục test không có `__init__.py`, trùng tên với `test_config.py` của Lab 1 sẽ làm pytest lỗi khi chạy chung). |
| 2026-12-12 | Môi trường: Python 3.12.0 thiếu `pytest` và `nbclient`. Dùng venv tạm ngoài repo (kế thừa gói hệ thống) để chạy test và notebook; không cài vào môi trường dùng chung. |
| 2026-12-12 | Triển khai xong. Kiểm chứng đã đo: `pytest src/lab/lab_1 src/presentation` (một lần chạy) 180 passed; huấn luyện lại toàn bộ vào thư mục tạm cho kết quả trùng khớp tuyệt đối (sai khác tối đa 0.0); hai notebook chạy 0 lỗi. |
| 2026-12-12 | Kết quả đo (MAE hành khách, 12 tháng test, trung bình ± độ lệch mẫu 5 seed): seasonal naive 47.8; LSTM đơn biến 43.9 ± 6.4; Transformer đơn biến 52.4 ± 6.7; LSTM đa biến 35.2 ± 5.2; Transformer đa biến 35.1 ± 1.0. Dự đoán ở §8 mục 1 chỉ đúng với Transformer đơn biến; LSTM đơn biến nhỉnh hơn naive nhưng chưa vượt độ lệch giữa các seed. Báo cả trung bình 5 seed (số chính) và seed 42 (một trong 5 seed), không chọn theo MAE test. |
| 2026-12-12 | Lệch so với quy tắc chung, đã nói rõ trong notebook: không có tập validation; checkpoint nằm ở `results/` (không phải `experiments/`) và chỉ trên máy; không có resume; không có khóa `commit` trong config; đặc trưng `year` ngoại suy; MSE train còn giảm 12–21% ở 10 epoch cuối nên chưa chắc đã hội tụ. |
| 2026-12-12 | Chưa làm: tạo nhánh `presentation1.v1`, commit, push, thông báo Zalo. Các việc này thuộc phiên GitHub. |
| 2026-12-12 | Vẽ lại 7 hình theo style repo `figures4papers` (palette `blue_main` cho LSTM, `red_strong` cho Transformer, neutral cho seasonal naive; font Helvetica/Arial/DejaVu fallback, trục đậm, không lưới, dpi 300) bằng module mới `src/figure_style.py`; không dùng PyMOL (người phụ trách chọn vậy, vì PyMOL chỉ để render cấu trúc phân tử 3D). Validator palette báo lệch ngưỡng mặc định (xanh `#0F4D92` rất đậm, xám trung tính không có chroma, một cặp CVD 6.5 đến 7.4), bù bằng mã hóa phụ: nét đứt, ký hiệu, hatch cho đa biến, nhãn trực tiếp. Số liệu không đổi; test 180 passed; notebook chạy lại 0 lỗi. |
| 2026-12-14 | Thêm slide HTML theo file mẫu `TIME_SERIES_LSTM_TRANSFORMER_PRESENTATION.html` do nhóm cung cấp: (a) `docs/description&report/` chia `labs/` (lab1..lab4 chuyển vào, nội dung giữ nguyên, sửa 38 tham chiếu đường dẫn và đường dẫn tương đối trong 3 tài liệu Lab 1) và `presentations/`; (b) slide Lab 1 (18 slide, biểu đồ vẽ lại thành SVG từ CSV/JSON, 53 số liệu đối chiếu với báo cáo) tại `docs/description&report/labs/lab1/TIME_SERIES_LAB1_REPORT.html`; (c) bản sao slide Presentation 1 tại `docs/description&report/presentations/presentation1/`, slide 11–12 điền từ `results/part_1_lstm_transformer/`, các slide còn lại không đổi. Khi dựng slide 12, tính lại độ giảm MSE huấn luyện giữa hai khối 10 epoch cuối (trung bình 5 seed): LSTM đơn biến 10%, LSTM đa biến 8%, Transformer đơn biến 5%, Transformer đa biến −4% (tăng); chưa tái hiện được con số "12–21%" ở dòng nhật ký trên nên slide dùng số tính lại, dòng trên giữ nguyên chờ người phụ trách quyết định. |
