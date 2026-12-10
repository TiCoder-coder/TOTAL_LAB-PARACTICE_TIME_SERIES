# Lab 1 — Kiểm thử tích hợp & Bàn giao (`__tests__/`)

- **Motivation/Background**: Thư mục `__tests__/` ở cấp gốc Lab 1 kiểm chứng tính toàn vẹn cấp hệ thống của kho dữ liệu dùng chung và toàn bộ artifact đầu ra trong `results/`.
- **Purpose**: Đảm bảo các file kết quả xuất ra từ notebook khớp số liệu tính toán độc lập, không nhân bản dữ liệu thô trong `results/` và sẵn sàng cho bước tổng hợp báo cáo Bài tập 6.
- **Overview Pipeline**: [`test_lab1_deliverables.py`](test_lab1_deliverables.py) kiểm tra `data/raw/`, `data/processed/` và đối chiếu toàn bộ artifact trong `../results/exercise_1_acf_pacf/`.
- **Detailed Plan**: Chạy `pytest src/lab/lab_1 -q` từ thư mục gốc repository để thực thi đồng thời cả 4 tầng kiểm thử.
- **References**: [`test_lab1_deliverables.py`](test_lab1_deliverables.py), [`../docs/AUDIT_REPORT.md`](../docs/AUDIT_REPORT.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T01:35:24+07:00

`[STATUS: ACTIVE]`

---
