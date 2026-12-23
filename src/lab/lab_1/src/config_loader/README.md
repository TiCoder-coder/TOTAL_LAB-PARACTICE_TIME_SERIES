<!-- README for config_loader -->
<h1 align="center">⚙️ config_loader</h1>
<p align="center"><em>Định vị Lab 1, nạp <code>.env</code>, đọc &amp; validate YAML, resolve đường dẫn.</em></p>

<hr/>

<h2>🎯 Overview</h2>
<p>
Mọi module khác đều phụ thuộc package này để biết "Lab 1 nằm ở đâu" và "cấu hình là gì".
Nó là lớp hạ tầng duy nhất đọc filesystem config, giúp các module phân tích không cần biết
đường dẫn tuyệt đối.
</p>

<h2>🧭 Chức năng</h2>
<ul>
  <li>📍 <code>get_lab_dir()</code>: root <code>src/lab/lab_1/</code>.</li>
  <li>🔐 <code>load_env()</code>: nạp <code>.env</code> nếu có <code>python-dotenv</code> (không log secret).</li>
  <li>📄 <code>load_config()</code>: đọc YAML và bắt buộc các section <code>dataset</code>, <code>paths</code>, <code>acf_pacf</code>, <code>visualization</code>.</li>
  <li>🗂️ <code>resolve_lab_paths()</code>: trả dict đường dẫn raw/processed/results và file CSV cụ thể.</li>
</ul>

<h2>🌳 File tree</h2>
<pre>
config_loader/
├── __init__.py      # facade 4 hàm + REQUIRED_CONFIG_SECTIONS
├── paths.py         # get_lab_dir, resolve_lab_paths
├── environment.py   # load_env
├── loader.py        # load_config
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
      <td><code>get_lab_dir</code>, <code>load_env</code>, <code>load_config</code>, <code>resolve_lab_paths</code></td>
      <td>Facade giữ nguyên API cũ.</td>
    </tr>
    <tr>
      <td>📍 <code>paths.py</code></td>
      <td><code>get_lab_dir</code>, <code>resolve_lab_paths</code></td>
      <td>Tính root bằng <code>parents[2]</code> (vì file nằm sâu 2 cấp trong package) và ánh xạ config → <code>Path</code>.</td>
    </tr>
    <tr>
      <td>🔐 <code>environment.py</code></td>
      <td><code>load_env</code></td>
      <td>Import <code>dotenv</code> trễ; nếu thiếu package thì bỏ qua im lặng; trả <code>Path</code> của <code>.env</code>.</td>
    </tr>
    <tr>
      <td>📄 <code>loader.py</code></td>
      <td><code>REQUIRED_CONFIG_SECTIONS</code>, <code>load_config</code></td>
      <td>Báo <code>FileNotFoundError</code> nếu thiếu file, <code>ValueError</code> nếu YAML không phải mapping, <code>KeyError</code> nếu thiếu section.</td>
    </tr>
    <tr>
      <td>🧪 <code>__tests__/</code></td>
      <td><code>test_config_loader_modules.py</code></td>
      <td>Kiểm tra root path, lỗi config thiếu file/section và cấu trúc dict paths.</td>
    </tr>
  </tbody>
</table>
