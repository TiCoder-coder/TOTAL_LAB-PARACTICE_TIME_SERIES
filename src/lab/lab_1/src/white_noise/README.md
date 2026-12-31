<!-- README for white_noise -->
<h1 align="center">🔊 white_noise</h1>
<p align="center"><em>Sinh white noise, chẩn đoán Ljung-Box và so sánh ACF.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Phục vụ <code>02_white_noise.ipynb</code> và phần chẩn đoán phần dư của decomposition:
tạo noise Gaussian tái lập được, tính ACF, kiểm định Ljung-Box và dựng bảng đối chiếu ACF
giữa noise với chuỗi thật.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>🎲 Sinh noise theo <code>default_rng(seed)</code>.</li>
  <li>📐 Tính ACF/PACF qua <code>autocorrelation.compute_acf_pacf_table</code>.</li>
  <li>🧪 Chẩn đoán: lag vượt ngưỡng, số lag kỳ vọng do ngẫu nhiên, p-value Ljung-Box.</li>
  <li>🆚 Bảng so sánh ACF noise vs AirPassengers kèm bound và cờ ngoài ngưỡng.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
white_noise/
├── __init__.py      # facade 4 hàm
├── simulation.py    # generate_white_noise
├── diagnostics.py   # compute_series_acf, summarize_white_noise_check
├── comparison.py    # build_acf_comparison
└── __tests__/       # unit tests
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
      <td>Facade giữ API cũ của <code>white_noise.py</code>.</td>
    </tr>
    <tr>
      <td>🎲 <code>simulation.py</code></td>
      <td><code>generate_white_noise</code></td>
      <td>Trả <code>Series</code> tên <code>white_noise</code> từ phân phối chuẩn.</td>
    </tr>
    <tr>
      <td>🧪 <code>diagnostics.py</code></td>
      <td><code>compute_series_acf</code>, <code>summarize_white_noise_check</code></td>
      <td>Đọc cấu hình ACF; đếm lag ngoài ngưỡng; chạy <code>acorr_ljungbox</code> và trả dict đầy đủ.</td>
    </tr>
    <tr>
      <td>🆚 <code>comparison.py</code></td>
      <td><code>build_acf_comparison</code></td>
      <td>Ghép cột lag + acf/bound/outside cho từng chuỗi thành một DataFrame.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_white_noise_modules.py</code></td>
      <td>Kiểm tra tính tái lập seed, noise không bị reject và cấu trúc bảng so sánh.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Phụ thuộc</h2>
<pre>
white_noise ──► autocorrelation (compute_acf_pacf_table)
      └──────► statsmodels.stats.diagnostic (acorr_ljungbox)
</pre>
