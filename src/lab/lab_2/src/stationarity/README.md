# stationarity

Module thực hiện kiểm định Augmented Dickey-Fuller trên chuỗi thời gian.

## Test scope

- Xác nhận chuỗi random walk được nhận diện là không dừng.
- Xác nhận nhiễu trắng được nhận diện là dừng.
- Kiểm tra tham số `alpha`, `regression`, `autolag` và `maxlag` được truyền đúng.
- Từ chối chuỗi quá ngắn, hằng, có NaN hoặc tham số không hợp lệ.
