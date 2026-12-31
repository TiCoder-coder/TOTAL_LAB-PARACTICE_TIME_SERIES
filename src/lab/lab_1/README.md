<div align="center">

<h1>LAB 1</h1>

<h2>KHÁM PHÁ CẤU TRÚC &amp; CHẨN ĐOÁN TIỀN MÔ HÌNH HÓA CHUỖI THỜI GIAN</h2>

<p><strong>Time Series Exploration &amp; Pre-modeling Diagnostics</strong></p>

<p><em>Autocorrelation · White Noise · Decomposition · Statistical Diagnostics</em></p>

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" height="28" alt="Python" title="Python" /></a>
  <a href="https://jupyter.org/"><img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" height="28" alt="Jupyter Notebook" title="Jupyter Notebook" /></a>
  <a href="https://numpy.org/"><img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" height="28" alt="NumPy" title="NumPy" /></a>
  <a href="https://pandas.pydata.org/"><img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" height="28" alt="Pandas" title="Pandas" /></a>
  <a href="https://matplotlib.org/"><img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white" height="28" alt="Matplotlib" title="Matplotlib" /></a>
  <a href="https://www.statsmodels.org/"><img src="https://img.shields.io/badge/statsmodels-3E5C76?style=for-the-badge&logo=python&logoColor=white" height="28" alt="Statsmodels" title="Statsmodels" /></a>
  <a href="https://pypi.org/project/kagglehub/"><img src="https://img.shields.io/badge/kagglehub-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" height="28" alt="KaggleHub" title="KaggleHub" /></a>
  <a href="https://pypi.org/project/python-dotenv/"><img src="https://img.shields.io/badge/python--dotenv-ECD53F?style=for-the-badge&logo=dotenv&logoColor=black" height="28" alt="python-dotenv" title="python-dotenv" /></a>
  <a href="https://yaml.org/"><img src="https://img.shields.io/badge/PyYAML-CB171E?style=for-the-badge&logo=yaml&logoColor=white" height="28" alt="PyYAML" title="PyYAML" /></a>
  <a href="https://docs.pytest.org/"><img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" height="28" alt="pytest" title="pytest" /></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Lab-01-1F6FEB?style=flat-square" alt="Lab 01" />
  <img src="https://img.shields.io/badge/Domain-Time%20Series-0A66C2?style=flat-square" alt="Domain: Time Series" />
  <img src="https://img.shields.io/badge/Dataset-AirPassengers-6E7681?style=flat-square" alt="Dataset: AirPassengers" />
  <img src="https://img.shields.io/badge/Observations-144-6E7681?style=flat-square" alt="144 observations" />
  <img src="https://img.shields.io/badge/Frequency-Monthly%20(MS)-6E7681?style=flat-square" alt="Frequency: monthly" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Exercises-6%20of%206-2EA043?style=flat-square" alt="Exercises 6 of 6" />
  <img src="https://img.shields.io/badge/Testing-4%20Layers-8957E5?style=flat-square" alt="Testing: 4 layers" />
</p>

<p>
  <img src="https://img.shields.io/badge/ACF%2FPACF-0891B2?style=flat-square" alt="ACF/PACF" />
  <img src="https://img.shields.io/badge/White%20Noise-7C3AED?style=flat-square" alt="White Noise" />
  <img src="https://img.shields.io/badge/Ljung--Box-7C3AED?style=flat-square" alt="Ljung-Box" />
  <img src="https://img.shields.io/badge/STL-2EA043?style=flat-square" alt="STL" />
  <img src="https://img.shields.io/badge/Decomposition-2EA043?style=flat-square" alt="Decomposition" />
</p>

</div>

---

<div align="center">

<table>
  <thead>
    <tr>
      <th align="center">Dataset</th>
      <th align="center">Observations</th>
      <th align="center">Time Range</th>
      <th align="center">Frequency</th>
      <th align="center">Exercises</th>
      <th align="center">Completed Deliverables</th>
      <th align="center">Testing Layers</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><strong>AirPassengers</strong></td>
      <td align="center"><strong>144</strong></td>
      <td align="center"><strong>1949 &ndash; 1960</strong></td>
      <td align="center"><strong>Monthly</strong> (<code>MS</code>)</td>
      <td align="center"><strong>06</strong></td>
      <td align="center"><strong>06</strong></td>
      <td align="center"><strong>04</strong></td>
    </tr>
  </tbody>
</table>

</div>

### Quick Links

<div align="center">

[Lab Plan](../../../docs/plan/plan_overview/lab1/LAB1-PLAN.MD) &nbsp;·&nbsp;
[Data Description](../../../docs/description&report/labs/lab1/DATA_DESCRIPTION.md) &nbsp;·&nbsp;
[Environment Setup](../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md) &nbsp;·&nbsp;
[Audit Report](../../../docs/description&report/labs/lab1/CODE_BASE_AUDIT.md) &nbsp;·&nbsp;
[Source Modules](src/README.md) &nbsp;·&nbsp;
[Notebooks](notebook/README.md) &nbsp;·&nbsp;
[Results](results/exercise_1_acf_pacf/REPORT.md) &nbsp;·&nbsp;
[Final Report](results/exercise_6_final_report/LAB1-REPORT.MD) &nbsp;·&nbsp;
[Tests](__tests__/README.md)

</div>

### Document Metadata

| Metadata | Value |
|---|---|
| **Motivation/Background** | Trước khi huấn luyện bất kỳ mô hình dự báo chuỗi thời gian nào, người làm mô hình cần xác định dữ liệu có mang cấu trúc tín hiệu dự báo được hay chỉ là nhiễu trắng ngẫu nhiên, đồng thời nhận diện tính dừng, xu hướng, chu kỳ mùa vụ, sự thay đổi phương sai và chất lượng dữ liệu. |
| **Purpose** | Tài liệu tổng quan duy nhất của Lab 1: mô tả bài toán, kiến trúc phân tầng, cấu trúc thư mục, cách cài đặt/chạy/kiểm thử, ví dụ vào–ra, kết quả đã đo, giới hạn và hướng cải tiến. |
| **Overview Pipeline** | [`config/config.yaml`](config/config.yaml) → hạ tầng tái sử dụng [`src/`](src/README.md) → notebook trình bày [`notebook/`](notebook/README.md) → artifact chuẩn hóa `results/` → kiểm thử 4 tầng. |
| **Detailed Plan** | §1 Project overview · §2 Problem statement · §3 Main features · §4 System architecture · §5 Folder structure · §6 Installation/Run/Test · §7 Example in–out · §8 Results · §9 Limitation · §10 Feature improvements. |
| **References** | [`LAB1-PLAN.MD`](../../../docs/plan/plan_overview/lab1/LAB1-PLAN.MD), [`DATA_DESCRIPTION.md`](../../../docs/description&report/labs/lab1/DATA_DESCRIPTION.md), [`ENV_SETUP_GUIDE.md`](../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md), [`CODE_BASE_AUDIT.md`](../../../docs/description&report/labs/lab1/CODE_BASE_AUDIT.md). |
| **Created** | 2026-12-10T21:50:00+07:00 |
| **Last Updated** | 2026-12-12T23:35:00+07:00 |
| **Status** | `[STATUS: COMPLETED]` |

---

## Table of Contents

<table>
  <tbody>
    <tr>
      <td align="left">01 &mdash; <a href="#1-project-overview">Project Overview</a></td>
      <td align="left">06 &mdash; <a href="#6-installation--run--test">Installation / Run / Test</a></td>
    </tr>
    <tr>
      <td align="left">02 &mdash; <a href="#2-problem-statement">Problem Statement</a></td>
      <td align="left">07 &mdash; <a href="#7-example-inout">Example In&ndash;Out</a></td>
    </tr>
    <tr>
      <td align="left">03 &mdash; <a href="#3-main-features">Main Features</a></td>
      <td align="left">08 &mdash; <a href="#8-results">Results</a></td>
    </tr>
    <tr>
      <td align="left">04 &mdash; <a href="#4-system-architecture">System Architecture</a></td>
      <td align="left">09 &mdash; <a href="#9-limitation">Limitation</a></td>
    </tr>
    <tr>
      <td align="left">05 &mdash; <a href="#5-folder-structure">Folder Structure</a></td>
      <td align="left">10 &mdash; <a href="#10-feature-improvements">Feature Improvements</a></td>
    </tr>
  </tbody>
</table>

---

## 1. PROJECT OVERVIEW

**Lab 1** là bài thực hành khám phá và chẩn đoán chuỗi thời gian đơn biến trước khi mô hình hóa (*exploratory & pre-modeling diagnostics*) trên bộ dữ liệu kinh điển **`AirPassengers`** (144 quan sát tháng, 1949-01 → 1960-12).

<table>
  <thead>
    <tr>
      <th align="left">Attribute</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong>Lab</strong></td>
      <td align="left">Lab 1</td>
    </tr>
    <tr>
      <td align="left"><strong>Domain</strong></td>
      <td align="left">Time Series Analysis &mdash; exploratory and pre-modeling diagnostics</td>
    </tr>
    <tr>
      <td align="left"><strong>Dataset</strong></td>
      <td align="left"><code>AirPassengers</code> (Kaggle <code>chirag19/air-passengers</code>)</td>
    </tr>
    <tr>
      <td align="left"><strong>Task</strong></td>
      <td align="left">Structure exploration, statistical diagnostics, decomposition</td>
    </tr>
    <tr>
      <td align="left"><strong>Observations</strong></td>
      <td align="left">144</td>
    </tr>
    <tr>
      <td align="left"><strong>Temporal Coverage</strong></td>
      <td align="left">1949-01 &rarr; 1960-12</td>
    </tr>
    <tr>
      <td align="left"><strong>Frequency</strong></td>
      <td align="left">Monthly start (<code>MS</code>) after cleaning</td>
    </tr>
    <tr>
      <td align="left"><strong>Language</strong></td>
      <td align="left">Python 3.10+</td>
    </tr>
    <tr>
      <td align="left"><strong>Architecture</strong></td>
      <td align="left"><code>config/</code> &rarr; <code>src/</code> &rarr; <code>notebook/</code> &rarr; <code>results/</code>, verified by <code>__tests__/</code></td>
    </tr>
    <tr>
      <td align="left"><strong>Exercise Progress</strong></td>
      <td align="left">6 of 6 completed (Exercises 01&ndash;06)</td>
    </tr>
  </tbody>
</table>

- **Ngôn ngữ**: Python 3.10+ (`pandas`, `numpy`, `matplotlib`, `statsmodels`, `kagglehub`, `python-dotenv`, `pyyaml`).
- **Tầng**: hạ tầng tái sử dụng `src/` + lớp trình bày `notebook/` + artifact `results/` + kiểm thử 4 tầng.
- **Bài tập**: Hoàn thành `6 / 6` bài (Bài 1–5 có notebook + artifact + test; Bài 6 tổng hợp tại [`LAB1-REPORT.MD`](results/exercise_6_final_report/LAB1-REPORT.MD), theo lộ trình [`LAB1-PLAN.MD`](../../../docs/plan/plan_overview/lab1/LAB1-PLAN.MD)).

### 1.1 Technology Stack

<table>
  <thead>
    <tr>
      <th align="left">Technology</th>
      <th align="left">Role in Lab 1</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left"><code>pandas</code></td><td align="left">Time series manipulation and tabular artifacts</td></tr>
    <tr><td align="left"><code>numpy</code></td><td align="left">Numerical computation and synthetic white noise</td></tr>
    <tr><td align="left"><code>matplotlib</code></td><td align="left">Standardized scientific visualization</td></tr>
    <tr><td align="left"><code>statsmodels</code></td><td align="left">ACF/PACF, Ljung&ndash;Box, STL and Classical decomposition</td></tr>
    <tr><td align="left"><code>kagglehub</code></td><td align="left">Dataset acquisition (cache-first)</td></tr>
    <tr><td align="left"><code>python-dotenv</code></td><td align="left">Loading Kaggle credentials from <code>.env</code></td></tr>
    <tr><td align="left"><code>pyyaml</code></td><td align="left">Reading <code>config/config.yaml</code></td></tr>
    <tr><td align="left"><code>pytest</code></td><td align="left">Four-tier automated test suite</td></tr>
  </tbody>
</table>

---

## 2. PROBLEM STATEMENT

Cho chuỗi $Y_t$ (lượt khách hàng không quốc tế theo tháng), cần trả lời bằng định lượng:

1. **$Y_t$ có tự tương quan không?** Cấu trúc phụ thuộc nằm ở lag nào (ngắn hạn, mùa vụ 12/24/36)?
2. **$Y_t$ có khác biệt bản chất với nhiễu trắng không?** So sánh ACF và Ljung-Box với quá trình ngẫu nhiên thuần túy.
3. **$Y_t$ được cấu thành từ đâu?** Tách Trend / Seasonal / Residual (STL và Classical), đo sức mạnh từng thành phần, kiểm tra phần dư.
4. **$Y_t$ có dự báo được không, và dự báo bằng cách nào?** Tổng hợp bằng chứng để chọn hướng mô hình hóa.

| # | Research Question | Diagnostic Method | Expected Evidence | Status |
|---|---|---|---|---|
| 1 | Có tự tương quan không, ở lag nào? | ACF/PACF 40 lags, ngưỡng 95% CI, kiểm chứng đỉnh mùa vụ | Hệ số vượt ngưỡng $\pm 1.96/\sqrt{n}$ tại các lag quan trọng | Verified (Bài 1) |
| 2 | Khác biệt với nhiễu trắng thế nào? | White noise đối chứng + Ljung-Box | Khác biệt rõ về ACF và $p$-value | Verified (Bài 2) |
| 3 | Cấu thành từ đâu? | STL, Classical decomposition, FPP3 strengths, chẩn đoán phần dư | $F_T$, $F_S$, ACF phần dư | Verified (Bài 3) |
| 4 | Có dự báo được không? | Tổng hợp bằng chứng Bài 1–5 | Cấu trúc dự báo được xác nhận | Verified (Bài 6 — `LAB1-REPORT.MD`) |

Ràng buộc: mọi tham số từ `config/config.yaml`; dữ liệu thô bất biến; kết quả phải tái lập được bằng artifact.

> **Phạm vi diễn giải**: việc phát hiện tự tương quan là bằng chứng có *cấu trúc dự báo được*, không phải bằng chứng rằng một mô hình đã dự báo chính xác trên tập test. Lab 1 chưa huấn luyện hay đánh giá mô hình dự báo nào.

---

## 3. MAIN FEATURES

<table>
  <thead>
    <tr>
      <th align="left">Feature</th>
      <th align="left">Capability</th>
      <th align="left">Implementation</th>
      <th align="center">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong>Configuration</strong></td>
      <td align="left">Một nguồn tham số duy nhất (<code>config.yaml</code>) + nạp <code>.env</code> cho Kaggle API</td>
      <td align="left"><a href="config/config.yaml"><code>config/config.yaml</code></a>, <a href="src/config_loader/__init__.py"><code>src/config_loader/__init__.py</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left"><strong>Data Acquisition</strong></td>
      <td align="left">Tải Kaggle <strong>cache-first</strong>, làm sạch về chuỗi tần suất <code>MS</code>, không khuyết</td>
      <td align="left"><a href="src/data_loader/__init__.py"><code>src/data_loader/__init__.py</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left"><strong>Autocorrelation</strong></td>
      <td align="left">ACF/PACF 40 lags, PACF <code>method="ldb"</code>, ngưỡng 95% CI, kiểm chứng đỉnh mùa vụ 12/24/36</td>
      <td align="left"><a href="src/autocorrelation/__init__.py"><code>src/autocorrelation/__init__.py</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left"><strong>White Noise</strong></td>
      <td align="left">Sinh white noise theo seed, Ljung-Box (10/20/40), đối chiếu ACF với AirPassengers</td>
      <td align="left"><a href="src/white_noise/__init__.py"><code>src/white_noise/__init__.py</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left"><strong>Decomposition</strong></td>
      <td align="left">STL (gốc và <code>log</code>) + Classical multiplicative, sức mạnh <em>F<sub>T</sub></em>/<em>F<sub>S</sub></em> theo FPP3, chẩn đoán phần dư</td>
      <td align="left"><a href="src/decomposition/__init__.py"><code>src/decomposition/__init__.py</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left"><strong>Data Quality</strong></td>
      <td align="left">Mô phỏng khuyết có seed (<code>missing_ratio</code>, <code>preserve_boundaries</code>), so sánh <code>forward-fill</code> vs <code>interpolation</code> trên cùng input, MAE/RMSE tại vị trí mask, rolling mean/variance/std, phát hiện dị biệt rolling + z-score + IQR, anomaly experiment có kiểm soát và treatment</td>
      <td align="left"><a href="src/data_quality/__init__.py"><code>src/data_quality/__init__.py</code></a>, <a href="notebook/04_data_quality.ipynb"><code>notebook/04_data_quality.ipynb</code></a>, <a href="results/exercise_4_data_quality/REPORT.md"><code>results/exercise_4_data_quality/</code></a></td>
      <td align="center">Completed</td>
    </tr>
    <tr>
      <td align="left"><strong>Visualization</strong></td>
      <td align="left">18 hàm vẽ công khai (chuỗi, ACF/PACF panel, ACF + bound, so sánh, phân rã, chẩn đoán phần dư, missing/imputation/rolling/outlier, 4 hàm Bài 5) + 1 helper nội bộ `_draw_acf_with_bound`</td>
      <td align="left"><a href="src/visualization/__init__.py"><code>src/visualization/__init__.py</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left"><strong>Artifact I/O</strong></td>
      <td align="left">Xuất PNG/CSV/JSON đồng nhất vào <code>results/exercise_N_*/</code></td>
      <td align="left"><a href="src/artifact_io/__init__.py"><code>src/artifact_io/__init__.py</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left"><strong>Testing</strong></td>
      <td align="left">4 tầng: cấu hình, module, notebook smoke, bàn giao tích hợp</td>
      <td align="left"><a href="__tests__/README.md"><code>__tests__/</code></a>, <a href="src/__tests__/README.md"><code>src/__tests__/</code></a>, <a href="notebook/__tests__/README.md"><code>notebook/__tests__/</code></a>, <a href="config/__tests__/README.md"><code>config/__tests__/</code></a></td>
      <td align="center">Implemented</td>
    </tr>
  </tbody>
</table>

### 3.1 Exercise Progress Matrix

<table>
  <thead>
    <tr>
      <th align="left">Exercise</th>
      <th align="left">Topic</th>
      <th align="center">Notebook</th>
      <th align="center">Artifacts</th>
      <th align="left">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong>01</strong></td>
      <td align="left">ACF/PACF Analysis</td>
      <td align="center"><a href="notebook/01_acf_pacf.ipynb">01_acf_pacf.ipynb</a></td>
      <td align="center"><a href="results/exercise_1_acf_pacf/REPORT.md">REPORT</a> + CSV + JSON + 3 PNG</td>
      <td align="left">Completed</td>
    </tr>
    <tr>
      <td align="left"><strong>02</strong></td>
      <td align="left">White Noise Diagnostics</td>
      <td align="center"><a href="notebook/02_white_noise.ipynb">02_white_noise.ipynb</a></td>
      <td align="center"><a href="results/exercise_2_white_noise/REPORT.md">REPORT</a> + CSV + JSON + 3 PNG</td>
      <td align="left">Completed</td>
    </tr>
    <tr>
      <td align="left"><strong>03</strong></td>
      <td align="left">Time Series Decomposition</td>
      <td align="center"><a href="notebook/03_decomposition.ipynb">03_decomposition.ipynb</a></td>
      <td align="center"><a href="results/exercise_3_decomposition/REPORT.md">REPORT</a> + CSV + JSON + 3 PNG</td>
      <td align="left">Completed</td>
    </tr>
    <tr>
      <td align="left"><strong>04</strong></td>
      <td align="left">Data Quality</td>
      <td align="center"><a href="notebook/04_data_quality.ipynb">04_data_quality.ipynb</a></td>
      <td align="center"><a href="results/exercise_4_data_quality/REPORT.md">REPORT</a> + 7 PNG + 5 CSV + JSON</td>
      <td align="left">Completed</td>
    </tr>
    <tr>
      <td align="left"><strong>05</strong></td>
      <td align="left">Time Series Visualization</td>
      <td align="center"><a href="notebook/05_time_series_data_visualization.ipynb">05_time_series_data_visualization.ipynb</a></td>
      <td align="center"><a href="results/exercise_5_visualization/REPORT.md">REPORT</a> + 2 CSV + JSON + 4 PNG</td>
      <td align="left">Completed</td>
    </tr>
    <tr>
      <td align="left"><strong>06</strong></td>
      <td align="left">Final Report</td>
      <td align="center">&mdash;</td>
      <td align="center"><a href="results/exercise_6_final_report/LAB1-REPORT.MD">LAB1-REPORT.MD</a> (7 sections)</td>
      <td align="left">Completed</td>
    </tr>
  </tbody>
</table>

> Trạng thái được phân định theo 4 mức riêng biệt: **Infrastructure Implemented**, **Notebook Available**, **Artifact Available**, **Exercise Completed**. Toàn bộ 6 bài tập (Bài 01–05 có module, notebook đã thực thi, artifact và kiểm thử 4 tầng; Bài 06 hoàn tất báo cáo tổng hợp 7 mục tại [`LAB1-REPORT.MD`](results/exercise_6_final_report/LAB1-REPORT.MD)) đều đã hoàn thành. Nguồn trạng thái: [`LAB1-PLAN.MD`](../../../docs/plan/plan_overview/lab1/LAB1-PLAN.MD).

---

## 4. SYSTEM ARCHITECTURE

Hướng phụ thuộc một chiều, không có vòng lặp.

```mermaid
flowchart TD
    CFG["config/<br/>parameters, paths, seeds, thresholds"]
    SRC["src/<br/>reusable single-purpose modules"]
    NB["notebook/<br/>thin orchestration and presentation"]
    ART["results/<br/>PNG, CSV, JSON, REPORT.md"]

    CFG --> SRC
    SRC --> NB
    NB --> ART

    CFG -. "verification" .-> TEST["__tests__/<br/>4 verification tiers"]
    SRC -. "verification" .-> TEST
    NB -. "verification" .-> TEST
    ART -. "verification (read-only)" .-> TEST
```

> Chú giải: mũi tên liền = luồng dữ liệu/tham số thực tế; mũi tên đứt = quan hệ kiểm chứng (test đọc, không ghi ngược vào `results/`).

<table>
  <thead>
    <tr>
      <th align="left">Layer</th>
      <th align="left">Responsibility</th>
      <th align="left">Allowed Dependencies</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><code>config/</code></td>
      <td align="left">Tham số, đường dẫn, seed, ngưỡng</td>
      <td align="left">Chỉ <code>yaml</code></td>
    </tr>
    <tr>
      <td align="left"><code>src/</code></td>
      <td align="left">Module đơn nhiệm tái sử dụng</td>
      <td align="left">Thư viện chuẩn + thư viện ngoài</td>
    </tr>
    <tr>
      <td align="left"><code>notebook/</code></td>
      <td align="left">Điều phối mỏng: đọc config, gọi <code>src/</code>, hiển thị, xuất artifact</td>
      <td align="left"><code>config/</code>, <code>src/</code></td>
    </tr>
    <tr>
      <td align="left"><code>results/</code></td>
      <td align="left">Artifact chuẩn hóa (PNG, CSV, JSON, MD)</td>
      <td align="left">Do code ghi ra</td>
    </tr>
    <tr>
      <td align="left"><code>__tests__/</code></td>
      <td align="left">Kiểm chứng 4 tầng</td>
      <td align="left">Tất cả, chỉ đọc</td>
    </tr>
  </tbody>
</table>

### 4.1 Architectural Invariants

- Không ghi vào `data/raw/`.
- Không hardcode tham số.
- `notebook/` không chứa logic tái sử dụng.
- Mỗi lab tự đóng gói.
- Test không ghi vào `results/`.

### 4.2 Data and Execution Flow

Luồng thực thi thực tế của Lab 1 (chỉ gồm những stage đã tồn tại):

```mermaid
flowchart LR
    ENV[".env<br/>Kaggle token (optional)"]
    DL["data_loader<br/>cache-first acquisition"]
    RAW["data/raw/AirPassengers.csv<br/>read-only cache"]
    CLEAN["clean_air_passengers<br/>MS frequency, no gaps"]
    DIAG["Statistical Diagnostics<br/>autocorrelation · white_noise · decomposition"]
    VIS["visualization<br/>figure builders"]
    IO["artifact_io<br/>PNG · CSV · JSON"]
    RES["results/exercise_N_*/"]

    ENV -.-> DL
    DL --> RAW
    DL --> CLEAN
    CLEAN --> DIAG
    DIAG --> VIS
    VIS --> IO
    IO --> RES
```

---

## 5. FOLDER STRUCTURE

### 5.1 Overview Structure

```text
src/lab/lab_1/
├── config/        parameters + schema tests
├── data/          dataset cache (gitignored)
├── src/           reusable infrastructure + unit tests
├── notebook/      presentation notebooks + smoke tests
├── results/       standardized artifacts per exercise
├── __tests__/     integrated deliverable tests
├── requirements.txt
├── .env.example
└── README.md
```

### 5.2 Detailed Folder Structure

```text
src/lab/lab_1/
├── README.md                       # Tài liệu này
├── requirements.txt                # 7 thư viện phụ thuộc
├── .env.example                    # Mẫu biến môi trường Kaggle (.env bị gitignore)
├── config/
│   ├── README.md
│   ├── config.yaml                 # Nguồn tham số duy nhất
│   └── __tests__/
│       ├── README.md
│       └── test_config.py          # Kiểm thử schema + miền giá trị
├── data/                           # Gitignored (chỉ raw/ hiện diện trên máy)
│   ├── raw/                        # AirPassengers.csv (cache-first, read-only)
│   └── processed/                  # AirPassengers_clean.csv (MS) - sinh khi chạy
├── src/                            # Hạ tầng tái sử dụng
│   ├── README.md
│   ├── __init__.py
│   ├── config_loader.py
│   ├── data_loader.py
│   ├── autocorrelation.py
│   ├── white_noise.py
│   ├── decomposition.py
│   ├── data_quality.py
│   ├── visualization.py
│   ├── artifact_io.py
│   └── __tests__/                  # 8 file unit test + README
├── notebook/                       # Lớp trình bày
│   ├── README.md
│   ├── 01_acf_pacf.ipynb
│   ├── 02_white_noise.ipynb
│   ├── 03_decomposition.ipynb
│   ├── 04_data_quality.ipynb
│   ├── 05_time_series_data_visualization.ipynb
│   └── __tests__/                  # 5 smoke test + README
├── results/                        # 6 thư mục exercise_*
│   ├── exercise_1_acf_pacf/
│   ├── exercise_2_white_noise/
│   ├── exercise_3_decomposition/
│   ├── exercise_4_data_quality/
│   ├── exercise_5_visualization/
│   └── exercise_6_final_report/    # LAB1-REPORT.MD (báo cáo tổng hợp 7 mục)
└── __tests__/
    ├── README.md
    ├── test_lab1_deliverables.py
    ├── test_exercise_2_deliverables.py
    ├── test_exercise_3_deliverables.py
    ├── test_exercise_4_deliverables.py
    └── test_exercise_5_deliverables.py
```

> Tài liệu đặc tả dữ liệu, hướng dẫn `.env` và báo cáo kiểm định nằm ở `docs/description&report/labs/lab1/` (cấp repository).

### 5.3 Directory Responsibilities

<table>
  <thead>
    <tr>
      <th align="left">Directory</th>
      <th align="left">Purpose</th>
      <th align="left">Documentation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><code>config/</code></td>
      <td align="left">Nguồn tham số duy nhất cho toàn bộ Lab 1</td>
      <td align="left"><a href="config/README.md">config/README.md</a></td>
    </tr>
    <tr>
      <td align="left"><code>src/</code></td>
      <td align="left">Hạ tầng tái sử dụng (8 module)</td>
      <td align="left"><a href="src/README.md">src/README.md</a></td>
    </tr>
    <tr>
      <td align="left"><code>notebook/</code></td>
      <td align="left">Lớp trình bày bài tập</td>
      <td align="left"><a href="notebook/README.md">notebook/README.md</a></td>
    </tr>
    <tr>
      <td align="left"><code>results/</code></td>
      <td align="left">Artifact chuẩn hóa theo bài tập</td>
      <td align="left"><a href="results/exercise_1_acf_pacf/REPORT.md">Exercise 1</a>, <a href="results/exercise_2_white_noise/REPORT.md">Exercise 2</a>, <a href="results/exercise_3_decomposition/REPORT.md">Exercise 3</a>, <a href="results/exercise_4_data_quality/REPORT.md">Exercise 4</a>, <a href="results/exercise_5_visualization/REPORT.md">Exercise 5</a>, <a href="results/exercise_6_final_report/LAB1-REPORT.MD">Exercise 6</a></td>
    </tr>
    <tr>
      <td align="left"><code>__tests__/</code></td>
      <td align="left">Kiểm thử bàn giao tích hợp</td>
      <td align="left"><a href="__tests__/README.md">__tests__/README.md</a></td>
    </tr>
    <tr>
      <td align="left"><code>data/</code></td>
      <td align="left">Cache dữ liệu cục bộ, <strong>bị gitignore</strong> &mdash; không hiển thị trên GitHub</td>
      <td align="left">&mdash;</td>
    </tr>
  </tbody>
</table>

> **Lưu ý dữ liệu**: `data/` không được track nên link tới file dữ liệu cục bộ sẽ không mở được trên GitHub. Khi clone mới, cần tải dataset hoặc đặt sẵn `data/raw/AirPassengers.csv`.

---

## 6. INSTALLATION / RUN / TEST

### 6.1 Installation Workflow

<table>
  <thead>
    <tr>
      <th align="left">Step</th>
      <th align="left">Action</th>
      <th align="left">Evidence</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left">01</td><td align="left">Create virtual environment</td><td align="left"><code>python -m venv venv</code></td></tr>
    <tr><td align="left">02</td><td align="left">Activate environment</td><td align="left"><code>source venv/bin/activate</code></td></tr>
    <tr><td align="left">03</td><td align="left">Install dependencies</td><td align="left"><a href="requirements.txt">requirements.txt</a> (7 packages)</td></tr>
    <tr><td align="left">04</td><td align="left">Prepare dataset access (optional)</td><td align="left"><code>.env.example</code> + <a href="../../../docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md">ENV_SETUP_GUIDE.md</a></td></tr>
    <tr><td align="left">05</td><td align="left">Run notebooks</td><td align="left"><a href="notebook/README.md">notebook/</a></td></tr>
    <tr><td align="left">06</td><td align="left">Run tests</td><td align="left"><code>pytest src/lab/lab_1 -q</code></td></tr>
  </tbody>
</table>

### 6.2 Cài đặt

```bash
# Từ thư mục gốc repository
python -m venv venv && source venv/bin/activate
pip install -r src/lab/lab_1/requirements.txt
```

> `jupyter` và `pytest` là công cụ chạy notebook/kiểm thử; cài thêm nếu môi trường chưa có:
> `pip install jupyter pytest`.

### 6.3 Chuẩn bị dữ liệu (tùy chọn khi máy chưa có file cache)

```bash
cp src/lab/lab_1/.env.example src/lab/lab_1/.env
# Điền KAGGLE_API_TOKEN theo docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md
```

Nếu `src/lab/lab_1/data/raw/AirPassengers.csv` đã có sẵn, hệ thống đọc trực tiếp, không gọi mạng.

### 6.4 Chạy notebook

| Exercise | Notebook | Execution |
|---|---|---|
| 01 | [`01_acf_pacf.ipynb`](notebook/01_acf_pacf.ipynb) | `jupyter notebook src/lab/lab_1/notebook/01_acf_pacf.ipynb` |
| 02 | [`02_white_noise.ipynb`](notebook/02_white_noise.ipynb) | `jupyter notebook src/lab/lab_1/notebook/02_white_noise.ipynb` |
| 03 | [`03_decomposition.ipynb`](notebook/03_decomposition.ipynb) | `jupyter notebook src/lab/lab_1/notebook/03_decomposition.ipynb` |
| 04 | [`04_data_quality.ipynb`](notebook/04_data_quality.ipynb) | `jupyter notebook src/lab/lab_1/notebook/04_data_quality.ipynb` |
| 05 | [`05_time_series_data_visualization.ipynb`](notebook/05_time_series_data_visualization.ipynb) | `jupyter notebook src/lab/lab_1/notebook/05_time_series_data_visualization.ipynb` |

### 6.5 Kiểm thử (4 tầng)

```mermaid
flowchart TD
    T1["Tier 1: config/__tests__<br/>schema and value ranges"]
    T2["Tier 2: src/__tests__<br/>module unit tests"]
    T3["Tier 3: notebook/__tests__<br/>notebook smoke tests"]
    T4["Tier 4: __tests__<br/>integrated deliverables"]

    T1 --> T2 --> T3 --> T4
```

```bash
pytest src/lab/lab_1 -q
```

Chạy riêng từng tầng:

```bash
pytest src/lab/lab_1/config/__tests__ -q
pytest src/lab/lab_1/src/__tests__ -q
pytest src/lab/lab_1/notebook/__tests__ -q
pytest src/lab/lab_1/__tests__ -q
```

### 6.6 Command Verification Status

<table>
  <thead>
    <tr>
      <th align="left">Status</th>
      <th align="left">Meaning</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left">Command documented</td><td align="left">Đã có trong README/plan</td></tr>
    <tr><td align="left">Path verified</td><td align="left">Đường dẫn tồn tại trên filesystem</td></tr>
    <tr><td align="left">Dependency verified</td><td align="left">Thư viện cần thiết có trong requirements hoặc môi trường</td></tr>
    <tr><td align="left">Command execution verified</td><td align="left">Đã chạy thành công <code>pytest src/lab/lab_1 -q</code> (<strong>96 passed</strong>) và thực thi sạch cả 5 notebook (<code>01</code>&ndash;<code>05</code>)</td></tr>
  </tbody>
</table>

---

## 7. EXAMPLE IN–OUT

```text
AirPassengers CSV  →  Statistical Diagnostics  →  CSV / JSON / PNG artifacts
```

### 7.1 Input — `data/raw/AirPassengers.csv` (trích)

```csv
Month,#Passengers
1949-01,112
1949-02,118
1949-03,132
...
1960-12,432
```

### 7.2 Output Bài 1 — `results/exercise_1_acf_pacf/acf_pacf_40lags.csv` (trích)

```csv
lag,ACF,PACF,ACF_significant_95pct,PACF_significant_95pct
0,1.0000,1.0000,True,True
1,0.9480,0.9480,True,True
12,0.7604,-0.1354,True,False
24,0.5322,0.0480,True,False
```

### 7.3 Output Bài 1 — [`summary.json`](results/exercise_1_acf_pacf/summary.json) (trích)

```json
{
  "n_observations": 144,
  "confidence_bound_95pct": 0.1633,
  "acf_lag12": 0.7604,
  "n_significant_acf_of_40": 40,
  "n_significant_pacf_of_40": 6,
  "seasonal_local_peaks": [{"lag": 12, "is_local_peak": true}, {"lag": 24, "is_local_peak": true}, {"lag": 36, "is_local_peak": true}]
}
```

### 7.4 Output Bài 2 — đối chiếu white noise vs AirPassengers

| Chỉ số | White noise (seed 42) | AirPassengers |
|---|---:|---:|
| Lags ngoài 95% CI (trên 40) | ~1 (kỳ vọng ngẫu nhiên 2) | 40 |
| Max \|ACF\| | ~0.09 | 0.948 |
| Ljung-Box p (lag 10 / 20 / 40) | 0.33 / 0.14 / 0.56 | 1.1e-177 / 5.3e-292 / 0.0 |

### 7.5 Output Bài 3 — [`summary.json`](results/exercise_3_decomposition/summary.json) (trích)

```json
{
  "observed_yearly_growth": {
    "first_year_mean": 126.67, "last_year_mean": 476.17, "mean_growth_ratio": 3.76,
    "first_year_amplitude": 44.0, "last_year_amplitude": 232.0, "amplitude_growth_ratio": 5.27
  }
}
```

> Mọi giá trị ví dụ được trích từ artifact thực tế trong `results/`; đường dẫn artifact tương ứng nằm ngay trong tiêu đề mục.

### 7.6 Output Bài 4 — [`summary.json`](results/exercise_4_data_quality/summary.json) (trích)

| Chỉ số | Giá trị |
|---|---:|
| Khuyết giả lập | 12 (8.33%) |
| Forward-fill MAE / RMSE | 19.50 / 27.32 |
| Interpolation MAE / RMSE | 16.56 / 21.09 |
| Recovery coverage | 1.0 |
| Rolling variance (đầu → cuối) | 188.24 → 6043.06 |
| Candidates rolling / Z-score / IQR | 6 / 2 / 0 |
| MAE trước → sau treatment | 12.50 → 0.82 |


---

## 8. RESULTS

### 8.1 Bài 1 — ACF/PACF (144 quan sát, bound 95% = ±0.1633)

| Chỉ số | Giá trị | Ý nghĩa |
|---|---:|---|
| ACF(1) | 0.9480 | Quán tính rất mạnh |
| ACF(12) | 0.7604 | Mùa vụ 12 rõ rệt |
| ACF(24) | 0.5322 | Mùa vụ bậc 2 còn mạnh |
| ACF(36) | 0.3370 | Vẫn trên ngưỡng |
| ACF ngoài CI | 40/40 | Chuỗi không dừng, có trend |
| PACF ngoài CI | 6/40 | Số hệ số AR đáng kể |

Kết luận: chuỗi không dừng, có xu hướng tăng mạnh và mùa vụ 12 tháng; lag quan trọng nhất là lag 1 (`ACF(1) = PACF(1) = 0.9480`) và lag 13 (`PACF(13) = -0.5397`, `ACF(13) = 0.7127`), cùng các đỉnh mùa vụ tại bội của 12 (`12, 24, 36`).

> Phạm vi bằng chứng: 40/40 lag ACF ngoài ngưỡng là dấu hiệu của chuỗi có xu hướng phi dừng (không phải một kiểm định nghiệm đơn vị độc lập). 6 lag PACF có ý nghĩa là số hệ số đáng kể, không khẳng định bậc AR chính xác bằng 6.

<p align="center">
  <img src="results/exercise_1_acf_pacf/01_airpassengers_timeseries.png" alt="AirPassengers monthly time series 1949-1960" width="850" />
</p>

<p align="center">
  <img src="results/exercise_1_acf_pacf/02_acf_pacf_40lags.png" alt="ACF and PACF of AirPassengers to 40 lags with 95% confidence bounds" width="850" />
</p>

### 8.2 Bài 2 — White noise đối chứng

White noise (seed 42, n=1000): mean ≈ -0.029, std ≈ 0.989, gần như toàn bộ ACF nằm trong ngưỡng và Ljung-Box không bác bỏ $H_0$. AirPassengers: 40/40 lag ngoài ngưỡng, Ljung-Box bác bỏ cực mạnh → chuỗi thực nghiệm khác hẳn nhiễu trắng, có cấu trúc dự báo được.

<div align="center">

<table>
  <thead>
    <tr>
      <th align="left">Diagnostic Metric</th>
      <th align="right">White Noise (seed 42)</th>
      <th align="right">AirPassengers</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left">Mean</td><td align="right">&asymp; -0.029</td><td align="right">280.30</td></tr>
    <tr><td align="left">Standard deviation</td><td align="right">&asymp; 0.989</td><td align="right">119.97</td></tr>
    <tr><td align="left">95% confidence bound</td><td align="right">&plusmn;1.96/&radic;n</td><td align="right">0.1633</td></tr>
    <tr><td align="left">Significant ACF lags</td><td align="right">&asymp; 1 / 40</td><td align="right">40 / 40</td></tr>
    <tr><td align="left">Max |ACF|</td><td align="right">&asymp; 0.09</td><td align="right">0.948</td></tr>
    <tr><td align="left">Ljung&ndash;Box p (10 / 20 / 40)</td><td align="right">0.33 / 0.14 / 0.56</td><td align="right">1.1e-177 / 5.3e-292 / 0.0</td></tr>
  </tbody>
</table>

</div>

> Giá trị `0.0` là kết quả của giới hạn độ chính xác số học khi lưu artifact, không có nghĩa xác suất toán học chính xác bằng 0. Ljung-Box rejection chứng minh còn tự tương quan, không đo độ chính xác dự báo.

<p align="center">
  <img src="results/exercise_2_white_noise/01_white_noise_series.png" alt="Simulated white noise series, seed 42" width="420" />
  <img src="results/exercise_2_white_noise/02_white_noise_acf_95ci.png" alt="White noise ACF with 95% confidence bounds" width="420" />
</p>

<p align="center">
  <img src="results/exercise_2_white_noise/03_acf_comparison_wn_vs_airpassengers.png" alt="ACF comparison between white noise and AirPassengers" width="850" />
</p>

### 8.3 Bài 3 — Decomposition

| Phương pháp | $F_T$ | $F_S$ | Lags dư ngoài CI | Max \|ACF\| dư | Ljung-Box p (10/20/40) |
|---|---:|---:|---:|---:|---|
| STL (chuỗi gốc) | 0.9962 | 0.9753 | 4/40 | 0.2483 | 0.0030 / 0.0015 / 0.0339 |
| STL (`log`) | 0.9961 | 0.9593 | 4/40 | 0.3747 | 0.0003 / 0.0005 / 0.0017 |
| Classical (multiplicative) | 0.9927 | 0.9337 | 15/40 | 0.4034 | 8.6e-12 / 2.0e-18 / 3.7e-19 |

Kết luận: cả trend và mùa vụ đều chiếm ưu thế tuyệt đối. STL sạch hơn Classical rất nhiều, nhưng phần dư chưa là white noise (còn AR ngắn hạn) → cần kết hợp `log` + AR/MA (ví dụ SARIMA).

> Không xếp hạng tuyệt đối một phương pháp chỉ theo một metric: STL có $F_S$ cao hơn nhưng residual vẫn còn tự tương quan, và STL trên chuỗi gốc cho max |ACF| thấp hơn STL `log` trong khi phương sai của nó không ổn định.

<p align="center">
  <img src="results/exercise_3_decomposition/01_stl_decomposition.png" alt="STL decomposition: observed, trend, seasonal and residual" width="420" />
  <img src="results/exercise_3_decomposition/02_classical_decomposition.png" alt="Classical multiplicative decomposition" width="420" />
</p>

<p align="center">
  <img src="results/exercise_3_decomposition/03_residual_diagnostics.png" alt="Residual diagnostics for decomposition" width="850" />
</p>

### 8.4 Bài 4 — Data Quality

| Chỉ số | Giá trị | Ý nghĩa |
|---|---:|---|
| Khuyết giả lập | 12 (8.33%) | Mask ngẫu nhiên, seed 42, giữ biên |
| Forward-fill MAE / RMSE | 19.50 / 27.32 | Causal, tạo đoạn hằng số |
| Interpolation MAE / RMSE | 16.56 / 21.09 | Mượt hơn, dùng thông tin hai phía |
| Rolling variance (đầu → cuối) | 188.24 → 6043.06 | Phương sai tăng mạnh theo thời gian |
| Candidates rolling / Z-score / IQR | 6 / 2 / 0 | Candidate thống kê, chưa phải lỗi dữ liệu |
| Anomaly inject phát hiện | 3/3 mỗi detector | Thí nghiệm có kiểm soát |

Kết luận: interpolation khôi phục tốt hơn forward-fill trên mask hiện tại (MAE 16.56 so với 19.50) nhưng dùng thông tin hai phía nên có rủi ro temporal leakage; forward-fill causal nhưng tạo đoạn hằng số. Cả ba detector đều phát hiện đủ 3 anomaly inject có kiểm soát. Kết quả chỉ đúng trong phạm vi một chuỗi, một mask, một seed.

> Phạm vi bằng chứng: 6 candidate rolling và 2 candidate Z-score là cờ thống kê, không phải lỗi dữ liệu đã xác minh; đỉnh mùa vụ có thể vượt ngưỡng một cách hợp lý.

<p align="center">
  <img src="results/exercise_4_data_quality/01_original_and_missing_series.png" alt="Original series with simulated missing positions" width="850" />
</p>

<p align="center">
  <img src="results/exercise_4_data_quality/02_imputation_comparison.png" alt="Forward-fill versus interpolation at masked positions" width="850" />
</p>

<p align="center">
  <img src="results/exercise_4_data_quality/05_outlier_detection.png" alt="Outlier candidates from rolling, Z-score and IQR detectors" width="850" />
</p>

### 8.5 Bài 5 — Time Series Visualization

| Chỉ số | Giá trị đo được | Kết luận |
|---|---:|---|
| Trung bình năm đầu → cuối | `126.67` → `476.17` | Tăng trưởng dài hạn `3.76` lần |
| Rolling std (`window=12`, đầu → cuối / max) | `13.72` → `77.74` / `84.62` | Phương sai phình to theo mức nền |
| Đỉnh / Đáy mùa vụ trung bình | Tháng 7 (`351.33`) / Tháng 11 (`232.83`) | Biên độ mùa vụ `1.51` lần |
| Z-score toàn cục (`> 2.5`) | `2` điểm (`1960-07`, `1960-08`) | Do xu hướng tăng, không phải lỗi dữ liệu |

<p align="center">
  <img src="results/exercise_5_visualization/02_rolling_mean_std_w12.png" alt="Rolling mean and rolling std window 12" width="850" />
</p>

### 8.6 Bài 6 — Báo cáo tổng hợp & Có dự báo được không?

**Có — hoàn toàn phù hợp để dự báo 12 tháng tiếp theo** (chi tiết tổng hợp đầy đủ 7 mục tại [`LAB1-REPORT.MD`](results/exercise_6_final_report/LAB1-REPORT.MD)). Bằng chứng: `ACF(1) = PACF(1) = +0.9480` (`40/40` độ trễ ACF vượt ngưỡng 95%), khác biệt hoàn toàn với White Noise, xu hướng tăng bền vững (`0.9962`) và mùa vụ chu kỳ 12 tháng cực mạnh (`0.9753`). Chiến lược triển khai: biến đổi `log` để ổn định phương sai nhân → sai phân bậc 1 & sai phân mùa vụ (`12`) → mô hình SARIMA hoặc Holt–Winters Multiplicative; kiểm chứng phần dư sau cùng đạt White Noise.

> Đây là *hướng mô hình hóa được đề xuất*, chưa được triển khai hay đánh giá trong Lab 1.

---

## 9. LIMITATION

<table>
  <thead>
    <tr>
      <th align="left">Limitation</th>
      <th align="left">Impact</th>
      <th align="left">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong>Chỉ một chuỗi</strong>: kết luận gắn với <code>AirPassengers</code></td>
      <td align="left">Chưa kiểm chứng trên dữ liệu nhiều tần suất hoặc đa biến</td>
      <td align="left">Verified Limitation</td>
    </tr>
    <tr>
      <td align="left"><strong>PACF mặc định suy biến</strong>: Yule&ndash;Walker cho PACF(39) &asymp; 37.1 (ngoài [-1, 1]) trên chuỗi này nên bắt buộc dùng <code>method="ldb"</code></td>
      <td align="left">Cấu hình sai sẽ cho PACF vô nghĩa</td>
      <td align="left">Verified Limitation (numerical behavior on this dataset)</td>
    </tr>
    <tr>
      <td align="left"><strong>Phần dư chưa trắng</strong>: cả STL và Classical còn tự tương quan ngắn hạn</td>
      <td align="left">Chưa thể kết luận mô hình tuyến tính đơn giản là đủ</td>
      <td align="left">Verified Limitation</td>
    </tr>
    <tr>
      <td align="left"><strong>Môi trường</strong>: repo không kèm <code>data/</code>; máy mới cần Kaggle token hoặc file cache để chạy đủ test</td>
      <td align="left">Một số test không chạy được offline</td>
      <td align="left">Verified Limitation</td>
    </tr>
    <tr>
      <td align="left">Chưa có đánh giá ngoài mẫu (backtest) hay mô hình dự báo</td>
      <td align="left">Kết luận về khả năng dự báo dựa trên chẩn đoán, không dựa trên sai số đo được</td>
      <td align="left">Verified Limitation</td>
    </tr>
    <tr>
      <td align="left">Ngưỡng và lựa chọn lag được tinh chỉnh cho chuỗi này</td>
      <td align="left">Khả năng tổng quát hóa sang dữ liệu khác chưa được kiểm chứng</td>
      <td align="left">Potential Risk</td>
    </tr>
  </tbody>
</table>

> Hiện tượng PACF bất thường được ghi nhận cho **dataset này**; không kết luận đây là lỗi phổ quát của toàn bộ phương pháp Yule&ndash;Walker.

---

## 10. FEATURE IMPROVEMENTS

<table>
  <thead>
    <tr>
      <th align="left">Improvement</th>
      <th align="left">Objective</th>
      <th align="left">Expected Benefit</th>
      <th align="center">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Hoàn thiện Bài 5&ndash;6</td>
      <td align="left">Visualization nâng cao và báo cáo tổng hợp 7 mục từ artifact</td>
      <td align="left">Đủ 6 bài tập và báo cáo tổng hợp đầy đủ bằng chứng (<code>LAB1-REPORT.MD</code>)</td>
      <td align="center">COMPLETED</td>
    </tr>
    <tr>
      <td align="left">Thêm kiểm định nghiệm đơn vị (ADF/KPSS)</td>
      <td align="left">Bổ sung bằng chứng dừng bên cạnh ACF</td>
      <td align="left">Xác định bậc sai phân có căn cứ thống kê</td>
      <td align="center">PROPOSED</td>
    </tr>
    <tr>
      <td align="left">Ước lượng SARIMA tham chiếu</td>
      <td align="left">Triển khai hướng mô hình hóa đề xuất</td>
      <td align="left">Kiểm chứng bằng sai số dự báo thay vì chỉ chẩn đoán</td>
      <td align="center">PROPOSED</td>
    </tr>
    <tr>
      <td align="left">Backtest rolling-origin</td>
      <td align="left">Lượng hóa khả năng dự báo</td>
      <td align="left">Ước lượng MAE/RMSE ổn định theo horizon</td>
      <td align="center">PROPOSED</td>
    </tr>
    <tr>
      <td align="left">Đóng gói <code>src/</code> thành package cài được (<code>pip install -e</code>)</td>
      <td align="left">Tái sử dụng ngoài notebook</td>
      <td align="left">Import sạch, không phụ thuộc <code>sys.path</code></td>
      <td align="center">PROPOSED</td>
    </tr>
    <tr>
      <td align="left">Tự động hóa môi trường (lockfile)</td>
      <td align="left">Tái lập môi trường</td>
      <td align="left"><code>pytest</code> xanh ngay trên máy mới</td>
      <td align="center">PROPOSED</td>
    </tr>
  </tbody>
</table>

---

<div align="center">

<hr />

<p><strong>TIME-SERIES · LAB 1</strong></p>

<p><em>Time Series Exploration &amp; Pre-modeling Diagnostics</em></p>

<p>
  <a href="#table-of-contents">Back to Top</a> &nbsp;·&nbsp;
  <a href="../../../README.md">Repository README</a> &nbsp;·&nbsp;
  <a href="../../../docs/plan/plan_overview/lab1/LAB1-PLAN.MD">Lab Plan</a>
</p>

<p><sub>Technology badges được phục vụ bởi Shields.io &mdash; cần kết nối mạng để hiển thị. Nội dung khoa học và hình ảnh kết quả đều là file nội bộ trong repository.</sub></p>

</div>
