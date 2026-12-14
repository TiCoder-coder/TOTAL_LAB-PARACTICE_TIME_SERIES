# config — Cấu hình presentation_1

- **Motivation/Background**: Tham số của demo không được viết cứng trong code hay notebook.
- **Purpose**: Mô tả các mục của [config.yaml](config.yaml).
- **Overview Pipeline**: `settings_loader.load_settings` đọc file này; mọi module nhận `settings` làm tham số.
- **Detailed Plan**: §1 Các mục cấu hình.
- **References**: [settings_loader.py](../src/settings_loader.py), [test_p1_config.py](__tests__/test_p1_config.py).
- **Created**: 2026-12-12T23:14:00+07:00
- **Last Updated**: 2026-12-12T23:14:00+07:00

---

## 1. Các mục cấu hình

| Mục | Nội dung |
|---|---|
| `lab1` | Đường dẫn tới `lab_1` (dùng lại loader và kết quả) |
| `paths` | Thư mục kết quả và checkpoint |
| `data` | Cửa sổ vào 24, horizon 12, test 12 tháng, chu kỳ 12, rolling 12 |
| `features` | Danh sách đặc trưng của biến thể đơn biến và đa biến |
| `training` | Seed (42 đến 46), seed tiêu đề 42, epoch, batch, learning rate, clip gradient |
| `models` | Kích thước LSTM và Transformer |
| `benchmark` | Các độ dài cửa sổ và số lần đo của benchmark chi phí |
| `visualization` | DPI, kích thước hình, màu theo mô hình |
| `part2` | Các bài Lab 1, đường dẫn số liệu và hình dùng cho Phần 2 |
