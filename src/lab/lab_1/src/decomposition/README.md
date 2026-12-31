<!-- README for decomposition -->
<h1 align="center">🔍 decomposition</h1>
<p align="center"><em>Phân rã chuỗi thời gian thành trend · seasonal · residual và diễn giải kết quả.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Package này cung cấp hai thuật toán phân rã (<strong>STL</strong>, <strong>Classical</strong>),
các metric đánh giá độ mạnh thành phần, chẩn đoán phần dư (white-noise / Ljung-Box),
bảng component hợp nhất và báo cáo summary. Notebook <code>03_decomposition.ipynb</code>
tiêu thụ toàn bộ API ở đây.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>📉 <strong>Estimators</strong>: STL robust/log, Classical additive/multiplicative.</li>
  <li>💪 <strong>Strengths</strong>: trend &amp; seasonal strength theo phương sai.</li>
  <li>🩺 <strong>Residual diagnostics</strong>: ACF bound 95%, Ljung-Box, đếm lag vượt ngưỡng.</li>
  <li>🧱 <strong>Components</strong>: bảng ghép observed + STL raw/log + Classical.</li>
  <li>📝 <strong>Summary</strong>: trend dynamics, seasonal profile, báo cáo đa phương pháp.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
decomposition/
├── __init__.py      # facade public API
├── validation.py    # _validate_positive_series
├── methods/         # 🧩 estimators
│   ├── stl.py
│   ├── classical.py
│   └── __tests__/
├── strengths.py     # compute_component_strengths
├── residuals.py     # evaluate_residual_white_noise
├── components.py    # build_components_dataframe
├── summary/         # 📝 báo cáo
│   ├── trend.py
│   ├── seasonal.py
│   ├── method.py
│   ├── report.py
│   └── __tests__/
└── __tests__/       # tests cho facade & module con trực tiếp
</pre>

<h2>📄 Nhiệm vụ từng file</h2>
<table border="1" cellpadding="6" cellspacing="0">
  <thead>
    <tr><th>File</th><th>Chứa gì</th><th>Nhiệm vụ</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>📦 <code>__init__.py</code></td>
      <td>6 hàm public</td>
      <td>Facade giữ nguyên API cũ của <code>decomposition.py</code> để notebook/test không đổi import.</td>
    </tr>
    <tr>
      <td>🛡️ <code>validation.py</code></td>
      <td><code>_validate_positive_series</code></td>
      <td>Ép float, chặn chuỗi rỗng hoặc có giá trị ≤ 0 (dùng trước log/multiplicative).</td>
    </tr>
    <tr>
      <td>🧩 <code>methods/</code></td>
      <td><code>decompose_stl</code>, <code>decompose_classical</code></td>
      <td>Ước lượng phân rã, xem README trong <code>methods/</code>.</td>
    </tr>
    <tr>
      <td>💪 <code>strengths.py</code></td>
      <td><code>compute_component_strengths</code></td>
      <td>Drop <code>NaN</code>, với multiplicative lấy log (yêu cầu dương); tính <code>1 - Var(resid)/Var(trend+resid)</code> và <code>1 - Var(resid)/Var(seasonal+resid)</code>.</td>
    </tr>
    <tr>
      <td>🩺 <code>residuals.py</code></td>
      <td><code>evaluate_residual_white_noise</code></td>
      <td>Đếm <code>NaN</code> bị bỏ; nếu <code>log_transform</code> thì validate dương và log; gọi <code>compute_series_acf</code> + <code>summarize_white_noise_check</code>; thêm <code>n_dropped_nan</code> và ACF tại lag 1/12/24/36/40.</td>
    </tr>
    <tr>
      <td>🧱 <code>components.py</code></td>
      <td><code>build_components_dataframe</code></td>
      <td>Ghép các chuỗi thành phần của STL raw/log và Classical vào một DataFrame theo index <code>Month</code>.</td>
    </tr>
    <tr>
      <td>📝 <code>summary/</code></td>
      <td>4 summary builder</td>
      <td>Tổng hợp báo cáo, xem README trong <code>summary/</code>.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_decomposition_structure.py</code></td>
      <td>Kiểm tra facade export đầy đủ và các submodule public truy cập được.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Phụ thuộc</h2>
<pre>
decomposition ──► white_noise (compute_series_acf, summarize_white_noise_check)
      │
      └──► statsmodels (STL, seasonal_decompose)
</pre>
