# Lab 1 — Kiểm thử tầng hạ tầng mã nguồn (`src/__tests__/`)

- **Motivation/Background**: Mỗi module tái sử dụng trong [`../`](../README.md) cần được kiểm thử độc lập ở mức đơn vị (*unit test*) trước khi notebook import.
- **Purpose**: Chỉ mục các unit test kiểm chứng cấu hình, nạp dữ liệu cache-first, ACF/PACF, white noise, phân rã, trực quan hóa và artifact I/O.
- **Overview Pipeline**: Mỗi file test import trực tiếp một module trong `../` và kiểm tra hành vi với dữ liệu nhỏ tổng hợp.
- **Detailed Plan**: Xem bảng test; chạy `pytest src/lab/lab_1/src/__tests__ -q`.
- **References**: [`../README.md`](../README.md), [`../../README.md`](../../README.md).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T20:00:00+07:00

---

## 1. TRÁCH NHIỆM

Tầng 2 (module): xác nhận từng hàm hạ tầng đúng hợp đồng (kiểu trả về, shape, giá trị biên, xử lý lỗi) mà không phụ thuộc notebook hay artifact.

## 2. DANH MỤC TEST

| File | Module kiểm chứng | Số test |
|---|---|---:|
| [`test_config_loader.py`](test_config_loader.py) | `config_loader.py` | 4 |
| [`test_data_loader.py`](test_data_loader.py) | `data_loader.py` | 2 |
| [`test_autocorrelation.py`](test_autocorrelation.py) | `autocorrelation.py` | 1 |
| [`test_white_noise.py`](test_white_noise.py) | `white_noise.py` | 5 |
| [`test_decomposition.py`](test_decomposition.py) | `decomposition.py` | 4 |
| [`test_visualization.py`](test_visualization.py) | `visualization.py` | 1 |
| [`test_artifact_io.py`](test_artifact_io.py) | `artifact_io.py` | 1 |
| [`test_data_quality.py`](test_data_quality.py) | `data_quality.py` (missing simulation, imputation, metrics, rolling, detectors, treatment) | 28 |

## 3. CHẠY

```bash
pytest src/lab/lab_1/src/__tests__ -q
```
