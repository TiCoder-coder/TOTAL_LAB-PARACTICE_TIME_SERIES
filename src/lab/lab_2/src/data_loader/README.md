# data_loader

Module nạp dữ liệu tháng, chuyển ngày thành `DatetimeIndex` tần suất `MS` và kiểm tra tính toàn vẹn của chuỗi.

## Test scope

- Đọc dataset 1 từ cache hoặc tải lại khi cache chưa tồn tại.
- Đọc dataset 2 từ file AirPassengers của Lab 1.
- Kiểm tra cột ngày, cột giá trị, khoảng thời gian, số quan sát và tháng bị thiếu.
- Không tạo cache cho dataset 2.
