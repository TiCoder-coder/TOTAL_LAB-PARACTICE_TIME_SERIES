<!-- README for artifact_io -->
<h1 align="center">💾 artifact_io</h1>
<p align="center"><em>Chuẩn hóa việc lưu artifact: thư mục, PNG, CSV, JSON.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Mỗi exercise ghi kết quả vào <code>results/exercise_N_.../</code>. Package này đảm bảo mọi
notebook dùng cùng một quy ước: tạo thư mục trước, lưu hình với DPI cố định, ghi bảng CSV UTF-8
và JSON có indent dễ đọc.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>📁 Tạo thư mục output của exercise.</li>
  <li>🖼️ Lưu <code>Figure</code> ra PNG (dpi, bbox tight, tùy chọn đóng figure).</li>
  <li>📊 Lưu <code>DataFrame</code> ra CSV UTF-8.</li>
  <li>🧾 Lưu summary dict ra JSON (<code>indent=2</code>, giữ Unicode tiếng Việt).</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
artifact_io/
├── __init__.py    # facade 4 hàm
├── directories.py # ensure_exercise_output_dir
├── figures.py     # save_figure
├── tables.py      # save_dataframe_csv, save_summary_json
└── __tests__/     # round-trip IO tests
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
      <td>Facade giữ API cũ của <code>artifact_io.py</code>.</td>
    </tr>
    <tr>
      <td>📁 <code>directories.py</code></td>
      <td><code>ensure_exercise_output_dir</code></td>
      <td><code>mkdir(parents=True, exist_ok=True)</code> cho <code>results/&lt;exercise&gt;/</code> và trả về <code>Path</code>.</td>
    </tr>
    <tr>
      <td>🖼️ <code>figures.py</code></td>
      <td><code>save_figure</code></td>
      <td>Tạo thư mục cha nếu cần, <code>fig.savefig(dpi, bbox_inches="tight")</code>, tùy chọn <code>plt.close</code>.</td>
    </tr>
    <tr>
      <td>📊 <code>tables.py</code></td>
      <td><code>save_dataframe_csv</code>, <code>save_summary_json</code></td>
      <td>Ghi CSV (tùy chọn index) và JSON an toàn Unicode, luôn kết thúc bằng newline.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_artifact_io_modules.py</code></td>
      <td>Kiểm tra file được tạo đúng nội dung sau khi lưu và đọc lại.</td>
    </tr>
  </tbody>
</table>
