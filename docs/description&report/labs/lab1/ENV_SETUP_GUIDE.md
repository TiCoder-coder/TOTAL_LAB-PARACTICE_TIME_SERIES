# ENV_SETUP_GUIDE — HƯỚNG DẪN CẤU HÌNH KAGGLE API VÀ `.env` (LAB 1)

- **Motivation/Background**: Khi chạy Lab 1 trên máy mới chưa có sẵn `data/raw/AirPassengers.csv`, tầng hạ tầng [`../../../../src/lab/lab_1/src/data_loader/__init__.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py) cần thông tin xác thực Kaggle API để tự động tải dữ liệu gốc về máy.
- **Purpose**: Hướng dẫn cấu hình file `.env` cục bộ tại `src/lab/lab_1/.env` an toàn, không lộ thông tin xác thực lên Git.
- **Overview Pipeline**: Khởi tạo API Token trên Kaggle → sao chép [`.env.example`](../../../../src/lab/lab_1/.env.example) thành `.env` tại `src/lab/lab_1/.env` → [`../../../../src/lab/lab_1/src/config_loader/__init__.py`](../../../../src/lab/lab_1/src/config_loader/__init__.py) nạp biến môi trường tự động khi cần tải dữ liệu.
- **Detailed Plan**: §1 Lấy API Token trên Kaggle; §2 Tạo file `.env` cục bộ; §3 Cơ chế Cache-First & Kiểm tra; §4 Xử lý sự cố thường gặp.
- **References**: [Kaggle Account Settings](https://www.kaggle.com/settings), [`../../../../src/lab/lab_1/.env.example`](../../../../src/lab/lab_1/.env.example), [`../../../../src/lab/lab_1/src/config_loader/__init__.py`](../../../../src/lab/lab_1/src/config_loader/__init__.py), [`../../../../src/lab/lab_1/src/data_loader/__init__.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-11T01:35:24+07:00

`[STATUS: ACTIVE]`

---

## 1. LẤY API TOKEN TRÊN KAGGLE

1. Đăng nhập vào [kaggle.com](https://www.kaggle.com) và truy cập trang **Settings** tại [kaggle.com/settings](https://www.kaggle.com/settings).
2. Cuộn xuống mục **API** và chọn **Create New Token**.
3. Sao chép chuỗi API Token dạng `KGAT_...` (hoặc thông tin `username` và `key` trong file `kaggle.json` đối với định dạng token cũ).

## 2. TẠO FILE `.env` CỤC BỘ CHO LAB 1

Sao chép file mẫu [`../../../../src/lab/lab_1/.env.example`](../../../../src/lab/lab_1/.env.example) thành `src/lab/lab_1/.env`:

```bash
cp src/lab/lab_1/.env.example src/lab/lab_1/.env
```

Cập nhật giá trị thực tế vào `src/lab/lab_1/.env`:

```ini
KAGGLE_API_TOKEN="KGAT_<token_cua_ban>"
```

Hoặc sử dụng cặp biến môi trường truyền thống của Kaggle:

```ini
KAGGLE_USERNAME="<ten_tai_khoan_kaggle>"
KAGGLE_KEY="<khoa_api_kaggle>"
```

> Lưu ý bảo mật: File `.env` đã được khai báo trong `.gitignore` ở gốc repository. Tuyệt đối không commit token thực tế lên Git. Nếu token bị lộ, hãy thu hồi ngay trên trang Kaggle Settings và cấp lại token mới.

## 3. CƠ CHẾ CACHE-FIRST & CÁCH KIỂM TRA

Module [`../../../../src/lab/lab_1/src/data_loader/__init__.py`](../../../../src/lab/lab_1/src/data_loader/__init__.py) hoạt động theo cơ chế **cache-first**:
- Nếu `src/lab/lab_1/data/raw/AirPassengers.csv` đã tồn tại và khác rỗng, hệ thống đọc trực tiếp từ đĩa cứng mà không cần gọi mạng hay Kaggle API.
- Nếu file chưa tồn tại (hoặc truyền `force_download=True`), hệ thống tự nạp `src/lab/lab_1/.env` và tải dataset `chirag19/air-passengers` về `data/raw/AirPassengers.csv`.

Kiểm tra nhanh từ thư mục gốc repository:

```bash
python -c "import sys; sys.path.insert(0, 'src/lab/lab_1/src'); from config_loader import load_config; from data_loader import load_or_prepare_dataset; raw_df, clean_df = load_or_prepare_dataset(load_config()); print(len(clean_df), clean_df.index.min(), clean_df.index.max())"
```

## 4. XỬ LÝ SỰ CỐ THƯỜNG GẶP

| Triệu chứng lỗi | Nguyên nhân phổ biến | Cách khắc phục |
|---|---|---|
| `Tải dữ liệu từ Kaggle API thất bại` | Token sai, hết hạn, hoặc đặt `.env` sai thư mục | Đặt đúng file tại `src/lab/lab_1/.env` và kiểm tra lại giá trị `KAGGLE_API_TOKEN` |
| `Chưa cài kagglehub` | Thiếu thư viện trong môi trường ảo hiện hành | Chạy `pip install -r src/lab/lab_1/requirements.txt` |
| Muốn chạy offline không có mạng | Chưa có bản cache trong `data/raw/` | Đặt sẵn file gốc `AirPassengers.csv` vào `src/lab/lab_1/data/raw/AirPassengers.csv` |
