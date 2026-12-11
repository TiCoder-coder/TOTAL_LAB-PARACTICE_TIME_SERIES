# Lab 1 — Thư viện hạ tầng tái sử dụng (`src/`)

- **Motivation/Background**: Thư mục `src/` đóng vai trò tầng hạ tầng/thư viện nghiệp vụ dùng chung (*infrastructure-as-code / domain library*) cho các bài tập của Lab 1 thay vì viết script đơn khối cho từng bài.
- **Purpose**: Cung cấp các module đơn nhiệm phục vụ nạp cấu hình, tải/làm sạch dữ liệu cache-first, phân tích tự tương quan ACF/PACF, trực quan hóa và lưu trữ artifact chuẩn hóa.
- **Overview Pipeline**: Các notebook trong [`../notebook/`](../notebook/README.md) import hàm từ [`config_loader.py`](config_loader.py), [`data_loader.py`](data_loader.py), [`autocorrelation.py`](autocorrelation.py), [`visualization.py`](visualization.py) và [`artifact_io.py`](artifact_io.py) để thực thi bài tập và xuất kết quả sang `../results/`. Bài 2 dùng thêm [`white_noise.py`](white_noise.py); Bài 3 dùng thêm [`decomposition.py`](decomposition.py).
- **Detailed Plan**: Duy trì hạ tầng dùng chung cho Bài 1–3 và mở rộng thêm module chuyên biệt cho Bài 4 theo [`LAB1-PLAN.MD`](../../../../docs/plan/plan_overview/LAB1-PLAN.MD); unit test đặt tại [`__tests__/`](__tests__/README.md).
- **References**: [`config_loader.py`](config_loader.py), [`data_loader.py`](data_loader.py), [`autocorrelation.py`](autocorrelation.py), [`visualization.py`](visualization.py), [`artifact_io.py`](artifact_io.py), [`white_noise.py`](white_noise.py), [`decomposition.py`](decomposition.py).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T18:15:00+07:00

`[STATUS: ACTIVE]`

---
