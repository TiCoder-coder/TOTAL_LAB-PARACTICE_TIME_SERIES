<!-- README for data_loader -->
<h1 align="center">📥 data_loader</h1>
<p align="center"><em>Tải dữ liệu (cache-first), làm sạch chuỗi tháng và thống kê mô tả.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Package này chịu trách nhiệm đưa dữ liệu <code>AirPassengers</code> từ nguồn Kaggle về máy,
chuẩn hóa về chuỗi thời gian tần suất tháng (<code>MS</code>), lưu bản processed và cung cấp
các bảng thống kê mô tả phục vụ notebook <code>01</code>–<code>05</code>.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>🌐 Tải dataset qua <code>kagglehub</code> bằng credential trong <code>.env</code>.</li>
  <li>⚡ <strong>Cache-first</strong>: có file local hợp lệ thì không gọi mạng.</li>
  <li>🧹 Làm sạch: parse ngày, ép số, dedupe index, <code>asfreq("MS")</code>.</li>
  <li>📊 Thống kê mô tả đơn biến (mean/median/std/CV/IQR/skew/kurtosis).</li>
  <li>🆚 Bảng so sánh raw vs preprocessed (index, tần suất, missing, thống kê).</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
data_loader/
├── __init__.py      # facade + re-export _download_from_kaggle (cho monkeypatch)
├── acquisition.py   # _download_from_kaggle, ensure_raw_dataset
├── cleaning.py      # clean_air_passengers, load_or_prepare_dataset, load_preprocessed_dataset
├── profiling.py     # summarize_univariate_distribution, compare_raw_vs_preprocessed
└── __tests__/       # tests theo từng tầng
</pre>

<h2>📄 Nhiệm vụ từng file</h2>
<table border="1" cellpadding="6" cellspacing="0">
  <thead>
    <tr><th>File</th><th>Chứa gì</th><th>Nhiệm vụ</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>📦 <code>__init__.py</code></td>
      <td>6 hàm public + <code>_download_from_kaggle</code></td>
      <td>Facade tương thích; tên private được re-export để test có thể monkeypatch ở package level.</td>
    </tr>
    <tr>
      <td>🌐 <code>acquisition.py</code></td>
      <td><code>_download_from_kaggle</code>, <code>ensure_raw_dataset</code></td>
      <td>Nạp <code>.env</code>, gọi <code>kagglehub.dataset_download</code> với thông báo lỗi tiếng Việt; trả CSV raw trong cache nếu đã tồn tại (trừ khi <code>force_download</code>).</td>
    </tr>
    <tr>
      <td>🧹 <code>cleaning.py</code></td>
      <td><code>clean_air_passengers</code>, <code>load_or_prepare_dataset</code>, <code>load_preprocessed_dataset</code></td>
      <td>Chuẩn hóa cột ngày/giá trị, index <code>Month Start</code>, ghi <code>data/processed/</code>; đọc lại bản processed nếu có.</td>
    </tr>
    <tr>
      <td>📊 <code>profiling.py</code></td>
      <td><code>summarize_univariate_distribution</code>, <code>compare_raw_vs_preprocessed</code></td>
      <td>Trả DataFrame 10 dòng thống kê và 6 dòng đối chiếu raw/clean để hiển thị trong notebook.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_data_loader_modules.py</code></td>
      <td>Kiểm tra cache-first không gọi Kaggle, invariant của chuỗi sạch và cấu trúc bảng thống kê.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Phụ thuộc</h2>
<pre>
data_loader ──► config_loader (get_lab_dir, load_env, resolve_lab_paths)
     └────────► kagglehub (tùy chọn, chỉ khi cần tải)
</pre>
