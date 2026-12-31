<!-- README for decomposition/summary -->
<h1 align="center">📝 decomposition / summary</h1>
<p align="center"><em>Tổng hợp kết quả phân rã thành báo cáo có cấu trúc (JSON-serializable).</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Package con này chịu trách nhiệm <strong>diễn giải</strong> kết quả phân rã: đo độ mạnh thành phần,
mô tả động thái trend, hồ sơ mùa vụ, chẩn đoán phần dư và gom tất cả thành một
<code>summary</code> dict hoàn chỉnh cho artifact <code>summary.json</code>.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>📈 Mô tả động thái trend: điểm đầu/cuối, net change, ratio, tỉ lệ bước tăng.</li>
  <li>🗓️ Hồ sơ mùa vụ: tháng đỉnh/đáy, trung bình theo tháng, biên độ, tăng trưởng biên độ.</li>
  <li>🔬 Tóm tắt từng phương pháp: strengths + trend + seasonal + residual diagnostics.</li>
  <li>📦 Báo cáo tổng hợp đa phương pháp (STL raw, STL log, Classical) + bảng residual.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
summary/
├── __init__.py   # facade: 4 hàm summary builder
├── trend.py      # _summarize_trend_dynamics
├── seasonal.py   # _summarize_seasonal_profile
├── method.py     # _summarize_single_method
├── report.py     # summarize_decomposition
└── __tests__/    # unit tests
</pre>

<h2>📄 Nhiệm vụ từng file</h2>
<table border="1" cellpadding="6" cellspacing="0">
  <thead>
    <tr><th>File</th><th>Chứa gì</th><th>Nhiệm vụ</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>📦 <code>__init__.py</code></td>
      <td>4 tên summary builder</td>
      <td>Facade nội bộ; <code>decomposition/__init__.py</code> chỉ cần lấy <code>summarize_decomposition</code>.</td>
    </tr>
    <tr>
      <td>📈 <code>trend.py</code></td>
      <td><code>_summarize_trend_dynamics(trend)</code></td>
      <td>Bỏ <code>NaN</code>, yêu cầu ≥ 2 điểm; trả start/end date &amp; value, net change, ratio, số bước tăng và tỉ lệ tăng.</td>
    </tr>
    <tr>
      <td>🗓️ <code>seasonal.py</code></td>
      <td><code>_summarize_seasonal_profile(seasonal, model)</code></td>
      <td>Group theo tháng lấy mean; xác định peak/trough; với multiplicative thêm % so baseline và peak/trough ratio, với additive thêm spread và tăng trưởng biên độ theo năm.</td>
    </tr>
    <tr>
      <td>🔬 <code>method.py</code></td>
      <td><code>_summarize_single_method(result, model, acf_config, ljung_box_lags)</code></td>
      <td>Kết hợp <code>compute_component_strengths</code>, trend, seasonal và <code>evaluate_residual_white_noise</code>; nếu multiplicative thì chạy thêm chẩn đoán trên log residual. Trả <code>(payload, resid_table, bound)</code>.</td>
    </tr>
    <tr>
      <td>📦 <code>report.py</code></td>
      <td><code>summarize_decomposition(...)</code></td>
      <td>Chạy từng phương pháp (STL raw/log, Classical), gom <code>methods</code> + <code>residual_tables</code>, bổ sung metadata (dataset, period, config, observed yearly growth).</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_summary.py</code></td>
      <td>Kiểm tra key của summary, tính nhất quán giữa các method và hành vi với chuỗi lỗi.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Luồng gọi</h2>
<pre>
summarize_decomposition (report.py)
   └── _summarize_single_method (method.py)
          ├── compute_component_strengths   (../strengths.py)
          ├── _summarize_trend_dynamics      (trend.py)
          ├── _summarize_seasonal_profile   (seasonal.py)
          └── evaluate_residual_white_noise (../residuals.py)
</pre>
