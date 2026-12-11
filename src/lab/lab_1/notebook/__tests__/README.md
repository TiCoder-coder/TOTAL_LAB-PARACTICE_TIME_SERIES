# Lab 1 — Kiểm thử lớp Notebook (`notebook/__tests__/`)

- **Motivation/Background**: Notebook nộp bài phải tuân thủ header quy ước, không có lỗi thực thi, hiển thị đầy đủ hình ảnh inline và dùng đúng module hạ tầng.
- **Purpose**: Mô tả các smoke test cho notebook trong [`../`](../README.md).
- **Overview Pipeline**: Mỗi test mở notebook dưới dạng JSON, kiểm tra cấu trúc cell, header, `execution_count`, cell lỗi và ảnh `image/png` inline.
- **Detailed Plan**: Xem bảng test; chạy `pytest src/lab/lab_1/notebook/__tests__ -q`.
- **References**: [`../README.md`](../README.md), [`../../README.md`](../../README.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T20:00:00+07:00

---

## 1. TRÁCH NHIỆM

Tầng 3 (notebook): bảo đảm notebook đã thực thi hợp lệ và đúng quy ước trình bày mà không cần chạy lại notebook trong CI nhanh.

## 2. DANH MỤC TEST

| File | Notebook kiểm chứng | Số test |
|---|---|---:|
| [`test_notebooks_smoke.py`](test_notebooks_smoke.py) | [`../01_acf_pacf.ipynb`](../01_acf_pacf.ipynb) | 2 |
| [`test_02_white_noise_smoke.py`](test_02_white_noise_smoke.py) | [`../02_white_noise.ipynb`](../02_white_noise.ipynb) | 2 |
| [`test_03_decomposition_smoke.py`](test_03_decomposition_smoke.py) | [`../03_decomposition.ipynb`](../03_decomposition.ipynb) | 2 |
| [`test_04_data_quality_smoke.py`](test_04_data_quality_smoke.py) | [`../04_data_quality.ipynb`](../04_data_quality.ipynb) | 5 |

## 3. CHẠY

```bash
pytest src/lab/lab_1/notebook/__tests__ -q
```
