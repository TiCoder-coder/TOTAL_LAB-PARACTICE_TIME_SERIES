<!-- README for data_quality -->
<h1 align="center">🧼 data_quality</h1>
<p align="center"><em>Kỹ thuật chất lượng dữ liệu chuỗi thời gian: missing values, imputation, rolling stats, outliers.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Package phục vụ <code>04_data_quality.ipynb</code>: mô phỏng khuyết dữ liệu theo cơ chế MCAR,
điền khuyết, đánh giá chất lượng điền khuyết, tính thống kê trượt, phát hiện ngoại lệ bằng
3 phương pháp và xử lý ngoại lệ. Mọi hàm đều validate đầu vào và giữ nguyên index thời gian.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>🕳️ <strong>Missing</strong>: mô phỏng MCAR tái lập được, thống kê vị trí khuyết.</li>
  <li>🔧 <strong>Imputation</strong>: forward-fill, interpolation (<code>time</code>/<code>linear</code>), đánh giá MAE/RMSE/coverage.</li>
  <li>📏 <strong>Rolling</strong>: mean / variance / std theo cửa sổ.</li>
  <li>🚨 <strong>Detection</strong>: rolling z-score, global z-score, IQR + bảng so sánh precision/recall.</li>
  <li>🩹 <strong>Treatment</strong>: mô phỏng anomaly có ground truth, thay thế bằng interpolation.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
data_quality/
├── __init__.py     # facade 12 hàm + InterpolationMethod
├── validation.py   # 4 validator private + InterpolationMethod
├── missing.py      # simulate_missing_values, summarize_missing_values
├── imputation.py   # impute_forward_fill, impute_interpolation, evaluate_imputation
├── rolling.py      # compute_rolling_statistics
├── detection.py    # 3 detector + compare_outlier_detections
├── treatment.py    # simulate_outliers, treat_outliers
└── __tests__/      # unit tests theo tầng
</pre>

<h2>📄 Nhiệm vụ từng file</h2>
<table border="1" cellpadding="6" cellspacing="0">
  <thead>
    <tr><th>File</th><th>Chứa gì</th><th>Nhiệm vụ</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>📦 <code>__init__.py</code></td>
      <td>12 hàm public</td>
      <td>Giữ nguyên API của <code>data_quality.py</code> cũ cho notebook và test.</td>
    </tr>
    <tr>
      <td>🛡️ <code>validation.py</code></td>
      <td><code>_validate_positive_int</code>, <code>_validate_ratio</code>, <code>_validate_threshold</code>, <code>_validate_series</code></td>
      <td>Chuẩn hóa &amp; kiểm tra kiểu, miền giá trị, yêu cầu <code>DatetimeIndex</code> không rỗng.</td>
    </tr>
    <tr>
      <td>🕳️ <code>missing.py</code></td>
      <td><code>simulate_missing_values</code>, <code>summarize_missing_values</code></td>
      <td>Chọn ngẫu nhiên không lặp vị trí quan sát (có thể giữ biên), trả mask + chuỗi lỗi; thống kê số khuyết, tỉ lệ, timestamp.</td>
    </tr>
    <tr>
      <td>🔧 <code>imputation.py</code></td>
      <td><code>impute_forward_fill</code>, <code>impute_interpolation</code>, <code>evaluate_imputation</code></td>
      <td>Điền khuyết và đo mức phục hồi so với ground truth trên đúng mask.</td>
    </tr>
    <tr>
      <td>📏 <code>rolling.py</code></td>
      <td><code>compute_rolling_statistics</code></td>
      <td>Validate window/min_periods/ddof rồi trả mean, variance, std.</td>
    </tr>
    <tr>
      <td>🚨 <code>detection.py</code></td>
      <td><code>detect_rolling_outliers</code>, <code>detect_zscore_outliers</code>, <code>detect_iqr_outliers</code>, <code>compare_outlier_detections</code></td>
      <td>Mỗi detector trả DataFrame gồm observed, score, flag, evaluable; bảng so sánh tổng hợp cờ và precision/recall.</td>
    </tr>
    <tr>
      <td>🩹 <code>treatment.py</code></td>
      <td><code>simulate_outliers</code>, <code>treat_outliers</code></td>
      <td>Chèn anomaly có seed + ground truth; xử lý bằng cách đặt <code>NaN</code> rồi interpolate inside, kèm log thay đổi.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_data_quality_modules.py</code></td>
      <td>Tái lập seed, kiểm tra giá trị biên và các trường hợp lỗi.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Phụ thuộc nội bộ</h2>
<pre>
missing.py ─┐
imputation.py ─┼──► validation.py
rolling.py ─┤
detection.py ─┘ ──► rolling.py
treatment.py ────► validation.py
</pre>
