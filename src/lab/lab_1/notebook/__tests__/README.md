# Lab 1 — Kiểm thử lớp Notebook (`notebook/__tests__/`)

- **Motivation/Background**: Notebook nộp bài phải đảm bảo tuân thủ chuẩn header đầu trang, không chứa lỗi thực thi, hiển thị đầy đủ hình ảnh inline và sử dụng đúng các module hạ tầng trong `src/`.
- **Purpose**: Mô tả bài kiểm thử smoke cho các notebook trong [`../`](../README.md).
- **Overview Pipeline**: [`test_notebooks_smoke.py`](test_notebooks_smoke.py) kiểm tra cấu trúc JSON, header quy ước, trạng thái `execution_count`, không có cell lỗi và có ảnh `image/png` inline trên [`../01_acf_pacf.ipynb`](../01_acf_pacf.ipynb).
- **Detailed Plan**: Chạy `pytest src/lab/lab_1/notebook/__tests__/test_notebooks_smoke.py -q` từ thư mục gốc repository.
- **References**: [`test_notebooks_smoke.py`](test_notebooks_smoke.py), [`../01_acf_pacf.ipynb`](../01_acf_pacf.ipynb).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T01:35:24+07:00

`[STATUS: ACTIVE]`

---
