# Lab 1 — Hướng dẫn cấp Kaggle API và tạo `.env`

- **Motivation/Background**: Script tải dataset Air Passengers bằng Kaggle API cần thông tin đăng nhập, dùng riêng cho Lab 1.
- **Purpose**: Hướng dẫn tạo file `.env` tại `src/lab/lab_1/.env` để script chạy được mà không commit token lên Git.
- **Overview Pipeline**: Lấy API Token trên Kaggle → tạo `.env` chứa `KAGGLE_API_TOKEN` → script tự đọc khi khởi động.
- **Detailed Plan**: §1 Lấy token · §2 Tạo `.env` · §3 Kiểm tra · §4 Xử lý sự cố.
- **References**: [Kaggle Settings](https://www.kaggle.com/settings), [`../src/exercise_1_acf_pacf.py`](../src/exercise_1_acf_pacf.py).
- **Created**: 2026-12-10T22:08:00+07:00
- **Last Updated**: 2026-12-10T22:08:00+07:00

[STATUS: ACTIVE]

---

## 1. Lấy API Token trên Kaggle

1. Đăng nhập [kaggle.com](https://www.kaggle.com), vào **Settings** (avatar → Settings, hoặc mở trực tiếp [kaggle.com/settings](https://www.kaggle.com/settings)).
2. Cuộn xuống mục **API** → bấm **Create New Token**.
3. Kaggle hiển thị token dạng `KGAT_...` (chỉ xem được một lần) và tải file `kaggle.json`.

## 2. Tạo file `.env`

Tạo file tên `.env` tại **`src/lab/lab_1/.env`** (dùng riêng cho Lab 1, không đặt ở gốc repo) với nội dung:

```ini
KAGGLE_API_TOKEN=KGAT_<token_cua_ban>
```

Cách cũ (username/key trong `kaggle.json`) cũng được: `KAGGLE_USERNAME=` và `KAGGLE_KEY=`.

> ⚠️ File `.env` đã được `.gitignore` bỏ qua — tuyệt đối không commit token lên Git. Nếu token bị lộ, tạo token mới trên Kaggle và thay vào `.env`.

## 3. Kiểm tra

Từ thư mục gốc repo:

```powershell
pip install -r src/lab/lab_1/requirements.txt
python src/lab/lab_1/src/exercise_1_acf_pacf.py
```

Thấy dòng `[OK] Da tai dataset 'chirag19/air-passengers'` là thành công. Script chỉ đọc `.env` tại `src/lab/lab_1/.env`.

## 4. Xử lý sự cố

| Lỗi | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| `Tai du lieu tu Kaggle that bai` | Token sai/hết hạn, hoặc `.env` không nằm đúng chỗ | Kiểm tra lại token mới, đảm bảo file ở `src/lab/lab_1/.env` |
| `ModuleNotFoundError: kagglehub` | Chưa cài thư viện | `pip install -r src/lab/lab_1/requirements.txt` |
| Token đọc được nhưng vẫn lỗi | Token mới chưa có quyền hoặc đã bị thu hồi | Tạo lại token trên Kaggle → cập nhật `.env` |
