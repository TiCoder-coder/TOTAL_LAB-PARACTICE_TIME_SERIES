# src — Module của presentation_1

- **Motivation/Background**: Logic của demo nằm trong module đơn nhiệm, notebook chỉ gọi và hiển thị.
- **Purpose**: Liệt kê module và hai script dòng lệnh.
- **Overview Pipeline**: `settings_loader` → `window_dataset` → `models` → `train` (ghi kết quả) → `figures` / `diagram`; `mechanism_tools` và `cost_benchmark` được `train` gọi.
- **Detailed Plan**: §1 Module; §2 Script dòng lệnh.
- **References**: [config.yaml](../config/config.yaml), [PRESENTATION1_LSTM_TRANSFORMER_PLAN.md](../../../../docs/plan/plan_before_process/lab1/PRESENTATION1_LSTM_TRANSFORMER_PLAN.md).
- **Created**: 2026-12-12T23:14:00+07:00
- **Last Updated**: 2026-12-12T23:14:00+07:00

---

## 1. Module

| Module | Việc |
|---|---|
| [settings_loader.py](settings_loader.py) | Đọc cấu hình, đường dẫn, nạp AirPassengers qua loader Lab 1 |
| [window_dataset.py](window_dataset.py) | Cửa sổ trượt, chia train/test theo thời gian, chuẩn hóa chỉ từ train, đặc trưng đa biến |
| [models.py](models.py) | `LSTMForecaster`, `TransformerForecaster` (encoder tự viết để lấy trọng số attention), `set_seed`, chọn device |
| [train.py](train.py) | Huấn luyện, checkpoint đủ trạng thái (nạp bằng `weights_only=True`), ghi bảng kết quả |
| [evaluation.py](evaluation.py) | MAE, RMSE, seasonal naive, bảng tổng hợp theo seed |
| [mechanism_tools.py](mechanism_tools.py) | Tính tay cổng LSTM, lấy trọng số attention, hồ sơ attention theo độ trễ |
| [cost_benchmark.py](cost_benchmark.py) | Số tham số và thời gian forward/train theo độ dài cửa sổ |
| [figure_style.py](figure_style.py) | Style hình theo repo figures4papers: palette, rcParams (font Helvetica/Arial, trục đậm, không lưới), decorator `styled` |
| [figures.py](figures.py) | Các hình kết quả (dpi 300) |
| [diagram.py](diagram.py) | Sơ đồ LSTM vs Transformer trên cùng một cửa sổ |
| [reporting.py](reporting.py) | Khối 5W1H và câu so sánh với baseline sinh từ số đo |
| [lab1_recap.py](lab1_recap.py) | Gom số liệu Lab 1 cho Phần 2, đối chiếu ACF tính lại |

## 2. Script dòng lệnh

- `python train.py --help`: chọn mô hình, biến thể, seed, số epoch, thư mục ra; `--skip-benchmark`, `--skip-mechanism`, `--skip-figures`.
- `python lab1_recap.py`: ghi `results/part_2_lab1_recap/`.
