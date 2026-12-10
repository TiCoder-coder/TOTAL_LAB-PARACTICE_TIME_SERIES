# Lab 1 — Kiểm thử tầng hạ tầng mã nguồn (`src/__tests__/`)

- **Motivation/Background**: Mỗi module tái sử dụng trong [`../`](../README.md) cần được kiểm thử độc lập ở mức đơn vị (*unit test*) trước khi được import vào các notebook bài tập.
- **Purpose**: Chỉ mục các file unit test kiểm chứng cấu hình, nạp dữ liệu cache-first, thống kê EDA, tính toán ACF/PACF, trực quan hóa và lưu trữ artifact.
- **Overview Pipeline**: Kiểm thử từng module qua [`test_config_loader.py`](test_config_loader.py), [`test_data_loader.py`](test_data_loader.py), [`test_autocorrelation.py`](test_autocorrelation.py), [`test_visualization.py`](test_visualization.py) và [`test_artifact_io.py`](test_artifact_io.py).
- **Detailed Plan**: Chạy `pytest src/lab/lab_1/src/__tests__ -q` từ thư mục gốc repository.
- **References**: [`test_config_loader.py`](test_config_loader.py), [`test_data_loader.py`](test_data_loader.py), [`test_autocorrelation.py`](test_autocorrelation.py), [`test_visualization.py`](test_visualization.py), [`test_artifact_io.py`](test_artifact_io.py).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T01:35:24+07:00

`[STATUS: ACTIVE]`

---
