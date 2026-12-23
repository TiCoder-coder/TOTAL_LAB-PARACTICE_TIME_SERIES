# presentation_1 — Demo LSTM vs Transformer và trình bày lại Lab 1

- **Motivation/Background**: Phần code demo cho presentation 1 của nhóm, topic "Deep Learning cho dự báo chuỗi thời gian: LSTM và Transformer", trên dữ liệu AirPassengers.
- **Purpose**: Cung cấp hai notebook trình bày (Phần 1: LSTM và Transformer; Phần 2: Lab 1) cùng module, cấu hình, kết quả và test tái lập được.
- **Overview Pipeline**: `config/config.yaml` → `src/train.py` (huấn luyện, ghi kết quả) → `results/` → notebook đọc kết quả và hiển thị.
- **Detailed Plan**: §1 Cấu trúc; §2 Cách chạy; §3 Ghi chú.
- **References**: [PRESENTATION1_LSTM_TRANSFORMER_PLAN.md](../../../docs/plan/plan_before_process/lab1/PRESENTATION1_LSTM_TRANSFORMER_PLAN.md), [src/README.md](src/README.md), [notebook/README.md](notebook/README.md), [config/README.md](config/README.md), [requirements.txt](requirements.txt).
- **Created**: 2026-12-12T23:14:00+07:00
- **Last Updated**: 2026-12-12T23:14:00+07:00

---

## 1. Cấu trúc

| Thư mục | Vai trò |
|---|---|
| [config/](config/README.md) | `config.yaml`: mọi tham số (cửa sổ, horizon, seed, kích thước mô hình, benchmark, màu) |
| [src/](src/README.md) | Module tái sử dụng và hai script dòng lệnh (`train.py`, `lab1_recap.py`) |
| [notebook/](notebook/README.md) | `01_lstm_transformer_forecasting.ipynb` (Phần 1), `02_lab1_recap.ipynb` (Phần 2) |
| results/ | Kết quả do script ghi: bảng CSV, `summary.json`, hình PNG/SVG (checkpoint `.pt` chỉ ở máy, bị `.gitignore`) |
| `__tests__/` | Test sản phẩm; mỗi thư mục con có test riêng, tên file có tiền tố `test_p1_` |

## 2. Cách chạy

Từ thư mục `src/presentation/presentation_1`:

```text
pip install -r requirements.txt
python src/train.py
python src/lab1_recap.py
```

`train.py` huấn luyện 4 cấu hình × 5 seed, ghi kết quả vào `results/part_1_lstm_transformer/` và vẽ hình. Dữ liệu `AirPassengers` lấy qua loader của Lab 1 (cache `src/lab/lab_1/data/`; máy mới cần cấu hình Kaggle theo [ENV_SETUP_GUIDE.md](../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md)).

Test (từ gốc repo): `pytest src/lab/lab_1 src/presentation`.

## 3. Ghi chú

- Notebook không huấn luyện (rule `LOGGING_CHECKPOINT_RULES.md`); chỉ gọi lệnh script.
- Không có tập validation và không tối ưu siêu tham số; xem mục giới hạn trong notebook 01.
