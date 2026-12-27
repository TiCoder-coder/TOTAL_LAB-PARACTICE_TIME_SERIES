# config_loader

Module chịu trách nhiệm nạp `config.yaml`, kiểm tra schema cấu hình và phân giải các đường dẫn chuẩn của Lab 2.

## Test scope

- Nạp cấu hình hợp lệ từ đường dẫn mặc định và đường dẫn tường minh.
- Báo lỗi khi thiếu section hoặc key bắt buộc.
- Kiểm tra dataset 1 dùng URL và dataset 2 dùng path nội bộ.
- Phân giải đúng thư mục dữ liệu, kết quả và thư mục Lab 2.
