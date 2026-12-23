<!-- README for visualization -->
<h1 align="center">🎨 visualization</h1>
<p align="center"><em>Bộ primitive Matplotlib cho mọi biểu đồ của Lab 1.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Tất cả figure builder của Lab 1 nằm ở đây, chia theo chủ đề thay vì một file 675 dòng.
Mỗi hàm nhận dữ liệu đã tính toán (Series/DataFrame) và trả về <code>matplotlib.figure.Figure</code>
để notebook hiển thị hoặc <code>artifact_io.save_figure</code> lưu PNG.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>🖼️ <strong>style.py</strong>: ép backend <code>Agg</code> khi không chạy trong ipykernel (import đầu tiên).</li>
  <li>📊 Distribution, line/rolling, ACF/PACF, white noise.</li>
  <li>🔍 Decomposition components &amp; residual diagnostics.</li>
  <li>🧼 Missing/imputation/rolling/outlier figures.</li>
  <li>🗓️ Seasonal plot &amp; seasonality heatmap.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
visualization/
├── __init__.py      # facade 18 hàm, import style đầu tiên
├── style.py         # backend guard
├── distribution.py  # plot_univariate_distribution
├── timeseries.py    # plot_timeseries, plot_full_timeseries_line, plot_rolling_mean_std
├── acf.py           # plot_acf_pacf_panel, _draw_acf_with_bound, plot_acf_with_bound, plot_acf_comparison
├── white_noise.py   # plot_white_noise_series
├── decomposition.py # plot_decomposition_components, plot_residual_diagnostics
├── data_quality.py  # 6 figure builder cho missing/imputation/rolling/outlier
├── seasonality.py   # plot_seasonal_by_month, plot_seasonality_heatmap
└── __tests__/       # smoke tests cho mọi builder
</pre>

<h2>📄 Nhiệm vụ từng file</h2>
<table border="1" cellpadding="6" cellspacing="0">
  <thead>
    <tr><th>File</th><th>Chứa gì</th><th>Nhiệm vụ</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>📦 <code>__init__.py</code></td>
      <td>18 hàm public</td>
      <td>Facade giữ API cũ; import <code>style</code> trước mọi thứ để đảm bảo backend được set.</td>
    </tr>
    <tr>
      <td>🖼️ <code>style.py</code></td>
      <td>side-effect import</td>
      <td>Nếu không có <code>ipykernel</code> trong <code>sys.modules</code> thì gọi <code>matplotlib.use("Agg")</code>.</td>
    </tr>
    <tr>
      <td>📊 <code>distribution.py</code></td>
      <td><code>plot_univariate_distribution</code></td>
      <td>2 panel: histogram chuẩn hóa + KDE + mean/median và boxplot ngang.</td>
    </tr>
    <tr>
      <td>📈 <code>timeseries.py</code></td>
      <td>3 hàm</td>
      <td>Vẽ chuỗi theo tháng, toàn chuỗi và rolling mean/std.</td>
    </tr>
    <tr>
      <td>〽️ <code>acf.py</code></td>
      <td>4 hàm (1 private)</td>
      <td>Panel ACF/PACF 2 tầng với dải tin cậy 95%, helper vẽ ACF có ngưỡng và bản so sánh nhiều panel.</td>
    </tr>
    <tr>
      <td>🔊 <code>white_noise.py</code></td>
      <td><code>plot_white_noise_series</code></td>
      <td>Chuỗi noise + histogram phân bố giá trị.</td>
    </tr>
    <tr>
      <td>🔍 <code>decomposition.py</code></td>
      <td>2 hàm</td>
      <td>4 tầng components (observed/trend/seasonal/resid) và ma trận residual diagnostics (TS + ACF).</td>
    </tr>
    <tr>
      <td>🧼 <code>data_quality.py</code></td>
      <td>6 hàm</td>
      <td>Missing positions, imputation comparison/errors, rolling statistics, outlier detection, before/after treatment.</td>
    </tr>
    <tr>
      <td>🗓️ <code>seasonality.py</code></td>
      <td>2 hàm</td>
      <td>Seasonal plot theo năm và heatmap month × year.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_visualization_modules.py</code></td>
      <td>Mỗi builder trả Figure có đúng số axes và đóng figure sau khi kiểm tra.</td>
    </tr>
  </tbody>
</table>

<h2>🔗 Quy ước</h2>
<ul>
  <li>Không tính toán thống kê nặng trong module vẽ (chỉ vẽ dữ liệu được truyền vào).</li>
  <li>Luôn trả <code>Figure</code>, không gọi <code>plt.show()</code>.</li>
  <li>Test phải <code>plt.close(fig)</code> để tránh warning quá nhiều figure.</li>
</ul>
