# Lab 1 — Kiểm thử cấu hình (`config/__tests__/`)

- **Motivation/Background**: Cấu hình YAML là nguồn tham số duy nhất cho các module trong `src/` và các notebook bài tập, nên cần kiểm thử tự động để phát hiện sớm khóa bị thiếu hoặc giá trị không hợp lệ.
- **Purpose**: Mô tả bộ kiểm thử cấu hình tại [`test_config.py`](test_config.py).
- **Overview Pipeline**: [`test_config.py`](test_config.py) nạp [`../config.yaml`](../config.yaml) thông qua [`../../src/config_loader.py`](../../src/config_loader.py) và xác thực toàn bộ schema cùng miền giá trị tham số.
- **Detailed Plan**: Chạy `pytest src/lab/lab_1/config/__tests__/test_config.py -q` từ thư mục gốc repository.
- **References**: [`test_config.py`](test_config.py), [`../config.yaml`](../config.yaml), [`../../src/config_loader.py`](../../src/config_loader.py).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T01:35:24+07:00

`[STATUS: ACTIVE]`

---
