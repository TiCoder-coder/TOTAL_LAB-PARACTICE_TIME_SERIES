<!-- README for src (lab_1 root package) -->
<h1 align="center">🧱 src/ — Lab 1 source package</h1>
<p align="center"><em>Clean Architecture cho Lab 1 Time Series: 8 domain package + facade <code>__init__.py</code>.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Toàn bộ code tái sử dụng của Lab 1 nằm ở đây, tách theo domain thay vì file đơn khối.
Mỗi domain là một package có <code>__init__.py</code> re-export public API cũ, nhờ vậy
notebook (<code>01</code>–<code>05</code>) và test suite không phải đổi import.
</p>

<h2>🧭 Chức năng theo tầng</h2>
<ul>
  <li>⚙️ <strong>Hạ tầng</strong>: <code>config_loader</code> (đường dẫn, env, YAML), <code>artifact_io</code> (PNG/CSV/JSON).</li>
  <li>📥 <strong>Dữ liệu</strong>: <code>data_loader</code> (tải, làm sạch, profiling), <code>data_quality</code> (missing, imputation, outliers).</li>
  <li>📈 <strong>Phân tích</strong>: <code>autocorrelation</code>, <code>white_noise</code>, <code>decomposition</code>.</li>
  <li>🎨 <strong>Trình bày</strong>: <code>visualization</code>.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
src/
├── __init__.py          # facade cấp cao nhất (gộp toàn bộ API public)
├── config_loader/       # ⚙️ paths, environment, loader, __tests__/
├── artifact_io/         # 💾 directories, figures, tables, __tests__/
├── data_loader/         # 📥 acquisition, cleaning, profiling, __tests__/
├── data_quality/        # 🧼 validation, missing, imputation, rolling, detection, treatment, __tests__/
├── autocorrelation/     # 〽️ table, seasonal, summary, __tests__/
├── white_noise/         # 🔊 simulation, diagnostics, comparison, __tests__/
├── decomposition/       # 🔍 validation, strengths, residuals, components,
│                        #    methods/{stl, classical}, summary/{trend, seasonal, method, report}, __tests__/
├── visualization/       # 🎨 style, distribution, timeseries, acf, white_noise,
│                        #    decomposition, data_quality, seasonality, __tests__
└── __tests__/           # 🧪 test tích hợp cho từng domain package (test_*.py)
</pre>

<h2>📄 Nhiệm vụ từng file</h2>
<table border="1" cellpadding="6" cellspacing="0">
  <thead>
    <tr><th>File</th><th>Chứa gì</th><th>Nhiệm vụ</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>📦 <code>__init__.py</code></td>
      <td>22 hàm public</td>
      <td>Facade cấp package; gộp API của các domain để notebook có thể <code>from src import ...</code> nếu cần.</td>
    </tr>
    <tr>
      <td>⚙️ <code>config_loader/</code></td>
      <td>4 hàm</td>
      <td>Định vị lab dir, nạp env, đọc/validate config, resolve paths.</td>
    </tr>
    <tr>
      <td>💾 <code>artifact_io/</code></td>
      <td>4 hàm</td>
      <td>Lưu thư mục, figure PNG, DataFrame CSV và summary JSON.</td>
    </tr>
    <tr>
      <td>📥 <code>data_loader/</code></td>
      <td>6 hàm</td>
      <td>Tải cache-first, làm sạch về <code>MS</code>, đọc processed, thống kê mô tả.</td>
    </tr>
    <tr>
      <td>🧼 <code>data_quality/</code></td>
      <td>12 hàm</td>
      <td>Mô phỏng/điền khuyết, thống kê trượt, 3 detector ngoại lệ, xử lý ngoại lệ.</td>
    </tr>
    <tr>
      <td>〽️ <code>autocorrelation/</code></td>
      <td>4 hàm</td>
      <td>Bảng ACF/PACF, đỉnh mùa vụ, summary chẩn đoán.</td>
    </tr>
    <tr>
      <td>🔊 <code>white_noise/</code></td>
      <td>4 hàm</td>
      <td>Sinh noise, Ljung-Box, bảng đối chiếu ACF.</td>
    </tr>
    <tr>
      <td>🔍 <code>decomposition/</code></td>
      <td>6 hàm public</td>
      <td>STL/Classical, strengths, residual diagnostics, components table, summary report.</td>
    </tr>
    <tr>
      <td>🎨 <code>visualization/</code></td>
      <td>18 hàm</td>
      <td>Toàn bộ figure builder Matplotlib chia theo chủ đề.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_*.py</code></td>
      <td>Test tích hợp từng domain + smoke test notebook; kèm README mô tả.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Nguyên tắc kiến trúc</h2>
<ol>
  <li><strong>Backward compatible</strong>: package <code>__init__</code> tái xuất đúng API cũ.</li>
  <li><strong>Một file một nhiệm vụ</strong>: không trộn tải dữ liệu với vẽ hình, không trộn estimator với summary.</li>
  <li><strong>Phụ thuộc một chiều</strong>: <code>config_loader</code> → domain → <code>visualization</code>/<code>artifact_io</code>.</li>
  <li><strong>Test cạnh code</strong>: mỗi package có <code>__tests__/</code> riêng ngoài suite tích hợp.</li>
</ol>

<h2>▶️ Chạy test</h2>
<pre>python3 -m pytest src/lab/lab_1 -q</pre>
