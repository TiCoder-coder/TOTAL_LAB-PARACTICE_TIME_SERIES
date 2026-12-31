<!-- README for autocorrelation -->
<h1 align="center">〽️ autocorrelation</h1>
<p align="center"><em>ACF/PACF, kiểm chứng đỉnh mùa vụ và summary chẩn đoán.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Phục vụ <code>01_acf_pacf.ipynb</code>: tính ACF/PACF tới <code>max_lags</code> kèm ngưỡng tin cậy
95%, kiểm chứng các bội số mùa vụ có phải đỉnh cục bộ thật hay không, và tổng hợp thành
dict JSON-serializable.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>📐 Tính bảng ACF/PACF + bound <code>1.96/sqrt(n)</code>, chặn dữ liệu không hữu hạn và PACF ngoài [-1, 1].</li>
  <li>🎯 Lọc các lag tiêu biểu và kiểm chứng đỉnh mùa vụ <code>12, 24, 36…</code>.</li>
  <li>🧾 Tóm tắt: top-5 |ACF|/|PACF|, số lag vượt ngưỡng, ACF tại lag 1/12/24/36.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
autocorrelation/
├── __init__.py   # facade 4 hàm
├── table.py      # compute_acf_pacf_table
├── seasonal.py   # extract_highlight_lags, verify_seasonal_local_peaks
├── summary.py    # summarize_acf_pacf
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
      <td>4 hàm public</td>
      <td>Facade giữ API cũ của <code>autocorrelation.py</code>.</td>
    </tr>
    <tr>
      <td>📐 <code>table.py</code></td>
      <td><code>compute_acf_pacf_table</code></td>
      <td>Yêu cầu <code>n &gt; max_lags</code>; trả <code>(table, bound)</code> với cột lag, ACF, PACF và cờ significant 95%.</td>
    </tr>
    <tr>
      <td>🎯 <code>seasonal.py</code></td>
      <td><code>extract_highlight_lags</code>, <code>verify_seasonal_local_peaks</code></td>
      <td>Lọc lag quan tâm; so sánh <code>acf[k]</code> với <code>k-1</code>/<code>k+1</code> để kết luận local peak.</td>
    </tr>
    <tr>
      <td>🧾 <code>summary.py</code></td>
      <td><code>summarize_acf_pacf</code></td>
      <td>Gom thống kê mô tả ACF/PACF, danh sách lag PACF significant và đỉnh mùa vụ.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_autocorrelation_modules.py</code></td>
      <td>Kiểm tra shape bảng, bound và cấu trúc summary trên dữ liệu AirPassengers.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Phụ thuộc</h2>
<pre>
autocorrelation ──► statsmodels.tsa.stattools (acf, pacf)
</pre>
