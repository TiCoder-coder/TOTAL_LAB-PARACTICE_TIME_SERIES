# Lab 1 — Kiểm thử cấu hình (`config/__tests__/`)

- **Motivation/Background**: Cấu hình YAML là nguồn tham số duy nhất cho `src/` và notebook, nên một khóa thiếu hoặc giá trị sai sẽ phá toàn bộ Lab 1; cần phát hiện sớm bằng kiểm thử tự động.
- **Purpose**: Mô tả bộ kiểm thử cấu hình tại [`test_config.py`](test_config.py).
- **Overview Pipeline**: [`test_config.py`](test_config.py) nạp [`../config.yaml`](../config.yaml) qua [`../../src/config_loader/__init__.py`](../../src/config_loader/__init__.py) và xác thực schema cùng miền giá trị.
- **Detailed Plan**: Xem bảng kiểm chứng; chạy `pytest src/lab/lab_1/config/__tests__ -q`.
- **References**: [`../README.md`](../README.md), [`../config.yaml`](../config.yaml), [`../../src/config_loader/__init__.py`](../../src/config_loader/__init__.py).
- **Created**: 2026-12-10T22:31:00+07:00
- **Last Updated**: 2026-12-11T20:00:00+07:00

---

## 1. TRÁCH NHIỆM

Tầng 1 (cấu hình): xác nhận `config.yaml` đúng schema và các giá trị quan trọng có miền hợp lệ trước khi bất kỳ module nào chạy.

## 2. KIỂM CHỨNG CHÍNH

| Kiểm chứng | Kỳ vọng |
|---|---|
| Đủ 7 nhóm khóa | `dataset`, `paths`, `acf_pacf`, `white_noise`, `decomposition`, `data_quality`, `visualization` |
| `acf_pacf.pacf_method` | `ldb` |
| `dataset.freq` khớp `date_format` | `MS` ↔ `%Y-%m` |
| Ngưỡng | `alpha = 0.05`, `z_critical_95 = 1.96`, `max_lags = 40` |
| `data_quality` | `missing_ratio = 0.08`, `rolling_window = 12`, `zscore_threshold = 2.5`, `iqr_multiplier = 1.5` |

Tổng cộng 3 test.

## 3. CHẠY

```bash
pytest src/lab/lab_1/config/__tests__ -q
```
