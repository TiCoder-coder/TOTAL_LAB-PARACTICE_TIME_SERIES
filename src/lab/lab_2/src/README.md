# `src/lab/lab_2/src/` — Module dùng chung Lab 2

| Package | Thành phần | Vai trò |
|---|---|---|
| `config/` | `loader.py` | Nạp và kiểm tra `config/config.yaml`, resolve đường dẫn chuẩn Lab 2 |
| `data/` | `acquisition.py`, `cleaning.py` | Tải cache-first dataset 1, đọc dataset 2, chuẩn hóa `DatetimeIndex` tần suất `MS` |
| `stationarity/` | `adf.py`, `differencing.py`, `assessment.py`, `validation.py` | Kiểm định ADF, sai phân thường/mùa vụ, kiểm tra KPSS/ACF1/overdifferencing |
| `diagnostics/` | `autocorrelation.py`, `residuals.py` | Bảng ACF/PACF, lag cắt cụt, tóm tắt lag mùa vụ, chẩn đoán phần dư Ljung-Box |
| `metrics/` | `__init__.py` | Tính `mae`, `rmse`, `mape` |
| `models/` | `common.py`, `split.py`, `arima.py`, `sarima.py` | Chia train/test theo thời gian, fit/forecast ARIMA & SARIMA, so sánh mô hình |
| `visualization/` | `theme.py`, `tables.py`, `eda_plots.py`, `model_plots.py` | Style bảng và biểu đồ EDA, ACF/PACF, residual, forecast, STL, so sánh mô hình |
| `artifact_io/` | `__init__.py` | Lưu PNG, CSV, `summary.json` vào `results/exercise_*/` |
| `__tests__/` | `test_*.py` | Toàn bộ unit test cho các module trong `src/` |
