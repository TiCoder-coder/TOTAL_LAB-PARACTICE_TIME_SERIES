# Lab 1 — Thư mục cấu hình (`config/`)

- **Motivation/Background**: Thư mục `config/` lưu trữ tập trung toàn bộ tham số nghiệp vụ và đường dẫn tương đối của Lab 1 nhằm loại bỏ tình trạng hardcode trong mã nguồn và notebook.
- **Purpose**: Quản lý file cấu hình chính [`config.yaml`](config.yaml) và liên kết tới tài liệu thiết lập biến môi trường `.env`.
- **Overview Pipeline**: [`config.yaml`](config.yaml) được đọc và kiểm tra hợp lệ bởi [`../src/config_loader.py`](../src/config_loader.py); thông tin xác thực Kaggle API đặt riêng tại `src/lab/lab_1/.env` theo [`../docs/ENV_SETUP_GUIDE.md`](../docs/ENV_SETUP_GUIDE.md).
- **Detailed Plan**: Khai báo các nhóm cấu hình `dataset`, `paths`, `acf_pacf`, `white_noise`, `decomposition`, `data_quality`, và `visualization` trong [`config.yaml`](config.yaml); kiểm thử tự động đặt tại [`__tests__/test_config.py`](__tests__/test_config.py).
- **References**: [`config.yaml`](config.yaml), [`../src/config_loader.py`](../src/config_loader.py), [`../docs/ENV_SETUP_GUIDE.md`](../docs/ENV_SETUP_GUIDE.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T01:35:24+07:00

`[STATUS: ACTIVE]`

---
