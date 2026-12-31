# Lab 1 — Kiểm thử tích hợp & Bàn giao (`__tests__/`)

- **Motivation/Background**: Các artifact do notebook sinh ra phải được kiểm chứng độc lập ở cấp hệ thống, nếu không một notebook "chạy được" vẫn có thể xuất số liệu sai hoặc thiếu file.
- **Purpose**: Bảo đảm artifact trong `results/` khớp số liệu tính toán lại, không nhân bản dữ liệu thô và sẵn sàng cho báo cáo tổng hợp Bài 6.
- **Overview Pipeline**: Mỗi file test nạp dữ liệu đã xử lý, đọc artifact tương ứng và đối chiếu giá trị kỳ vọng.
- **Detailed Plan**: Xem bảng test; chạy `pytest src/lab/lab_1 -q` từ gốc repository để thực thi cả 4 tầng.
- **References**: [`CODE_BASE_AUDIT.md`](../../../../docs/description&report/labs/lab1/CODE_BASE_AUDIT.md), [`../README.md`](../README.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T21:50:30+07:00

---

## 1. TRÁCH NHIỆM

Tầng 4 (bàn giao tích hợp): kiểm chứng toàn vẹn kho dữ liệu dùng chung và toàn bộ artifact đầu ra của Lab 1. Test chỉ đọc, không ghi vào `results/`.

## 2. DANH MỤC TEST

| File | Phạm vi | Số test |
|---|---|---:|
| [`test_lab1_deliverables.py`](test_lab1_deliverables.py) | `data/raw/`, `data/processed/` và artifact Bài 1 | 2 |
| [`test_exercise_2_deliverables.py`](test_exercise_2_deliverables.py) | Artifact Bài 2 (`exercise_2_white_noise/`) | 2 |
| [`test_exercise_3_deliverables.py`](test_exercise_3_deliverables.py) | Artifact Bài 3 (`exercise_3_decomposition/`) | 2 |
| [`test_exercise_4_deliverables.py`](test_exercise_4_deliverables.py) | Artifact Bài 4 (`exercise_4_data_quality/`): file đầy đủ, CSV/JSON nhất quán, detector phát hiện anomaly, treatment giảm lỗi | 12 |
| [`test_exercise_5_deliverables.py`](test_exercise_5_deliverables.py) | Artifact Bài 5 (`exercise_5_visualization/`): file đầy đủ, summary khớp dữ liệu thô, rolling/pivot CSV nhất quán, z-score candidate đúng luật | 11 |

## 3. CHẠY

```bash
pytest src/lab/lab_1/__tests__ -q
```

Test Bài 1–3 cần dữ liệu trong `data/processed/`; trên máy mới cần tải dữ liệu hoặc đặt sẵn file cache trước.
