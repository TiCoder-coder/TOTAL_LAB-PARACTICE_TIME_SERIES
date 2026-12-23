<!-- README for decomposition/methods -->
<h1 align="center">🧩 decomposition / methods</h1>
<p align="center"><em>Hai thuật toán phân rã chuỗi thời gian: STL và Classical.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Package con này chứa <strong>các estimator phân rã</strong> (decomposition estimators) của Lab 1.
Mỗi thuật toán nằm trong một file riêng theo nguyên tắc <em>single responsibility</em>:
một file = một phương pháp = một lý do để thay đổi.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>📉 Phân rã STL (Seasonal-Trend using Loess) có hỗ trợ <code>robust</code> và biến đổi log.</li>
  <li>📈 Phân rã Classical (additive / multiplicative) bằng moving average.</li>
  <li>🛡️ Kiểm tra đầu vào dùng chung (<code>_validate_positive_series</code>) trước khi ước lượng.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
methods/
├── __init__.py     # facade: re-export decompose_stl, decompose_classical
├── stl.py          # STL decomposition
├── classical.py    # Classical decomposition
└── __tests__/      # unit tests cho từng estimator
</pre>

<h2>📄 Nhiệm vụ từng file</h2>
<table border="1" cellpadding="6" cellspacing="0">
  <thead>
    <tr><th>File</th><th>Chứa gì</th><th>Nhiệm vụ</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>📦 <code>__init__.py</code></td>
      <td><code>__all__ = ["decompose_classical", "decompose_stl"]</code></td>
      <td>Facade công khai của package con; giữ import path <code>from decomposition.methods import ...</code> ổn định.</td>
    </tr>
    <tr>
      <td>🧮 <code>stl.py</code></td>
      <td><code>decompose_stl(series, period, robust=True, log_transform=False)</code></td>
      <td>Validate <code>period &gt;= 2</code>; nếu <code>log_transform</code> thì kiểm tra chuỗi dương và lấy <code>log</code>; trả về <code>statsmodels.tsa.seasonal.STL(...).fit()</code>.</td>
    </tr>
    <tr>
      <td>📊 <code>classical.py</code></td>
      <td><code>decompose_classical(series, period, model="multiplicative")</code></td>
      <td>Validate <code>period</code> và <code>model ∈ {additive, multiplicative}</code>; với multiplicative yêu cầu chuỗi dương; gọi <code>seasonal_decompose(..., extrapolate_trend=0)</code>.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_methods.py</code></td>
      <td>Kiểm tra khả năng tái tạo chuỗi (observed = trend + seasonal + resid), xử lý log-transform và các lỗi validate.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Quan hệ phụ thuộc</h2>
<pre>
methods/stl.py ───────► decomposition/validation.py
methods/classical.py ─► decomposition/validation.py
        ▲
        │ re-export
decomposition/__init__.py
</pre>

<h2>✅ Ghi chú kiểm thử</h2>
<ul>
  <li>STL additive tái tạo chính xác chuỗi gốc (sai số <code>1e-8</code>).</li>
  <li>STL log: <code>exp(trend + seasonal + resid)</code> ≈ chuỗi gốc.</li>
  <li>Classical multiplicative: 12 điểm đầu/cuối chứa <code>NaN</code> do moving average.</li>
</ul>
