# notebook — Hai notebook trình bày

- **Motivation/Background**: Mỗi phần của buổi trình bày là một notebook mỏng, theo quy trình define problem → 5W1H → demo code → sản phẩm.
- **Purpose**: Mô tả hai notebook và cách chúng liên hệ với script và kết quả.
- **Overview Pipeline**: Notebook import module từ [../src/](../src/README.md), đọc kết quả trong [../results/](../results/), hiển thị bảng và hình.
- **Detailed Plan**: §1 Danh sách notebook.
- **References**: [config.yaml](../config/config.yaml), [LOGGING_CHECKPOINT_RULES.md](../../../../.agents/rules/LOGGING_CHECKPOINT_RULES.md).
- **Created**: 2026-12-12T23:14:00+07:00
- **Last Updated**: 2026-12-12T23:14:00+07:00

---

## 1. Danh sách notebook

| Notebook | Nội dung |
|---|---|
| [01_lstm_transformer_forecasting.ipynb](01_lstm_transformer_forecasting.ipynb) | Phần 1: LSTM biểu diễn quá khứ, attention, đơn/đa biến nhiều bước, dữ liệu, chi phí, giới hạn, so sánh với seasonal naive |
| [02_lab1_recap.ipynb](02_lab1_recap.ipynb) | Phần 2: trình bày lại Lab 1 bằng cách gọi module Lab 1 và đọc kết quả đã lưu |

Notebook không chứa vòng huấn luyện; việc train chạy bằng [train.py](../src/train.py). Kernel: `python3` mặc định.
