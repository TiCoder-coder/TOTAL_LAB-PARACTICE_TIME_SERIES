<div align="center">

# TIME SERIES

### TOTAL LAB & PRACTICE

<p>
  An academic repository for univariate time series analysis, diagnostics and
  pre-modeling exploration, organized as a layered Python workspace.
</p>

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" title="Python" /></a>
  <a href="https://jupyter.org/"><img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" title="Jupyter Notebook" /></a>
  <a href="https://numpy.org/"><img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" title="NumPy" /></a>
  <a href="https://pandas.pydata.org/"><img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" title="Pandas" /></a>
  <a href="https://matplotlib.org/"><img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib" title="Matplotlib" /></a>
  <a href="https://www.statsmodels.org/"><img src="https://img.shields.io/badge/Statsmodels-3E5C76?style=for-the-badge&logo=python&logoColor=white" alt="Statsmodels" title="Statsmodels" /></a>
  <a href="https://pypi.org/project/kagglehub/"><img src="https://img.shields.io/badge/KaggleHub-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="KaggleHub" title="KaggleHub" /></a>
  <a href="https://pypi.org/project/python-dotenv/"><img src="https://img.shields.io/badge/python--dotenv-ECD53F?style=for-the-badge&logo=dotenv&logoColor=black" alt="python-dotenv" title="python-dotenv" /></a>
  <a href="https://yaml.org/"><img src="https://img.shields.io/badge/YAML-CB171E?style=for-the-badge&logo=yaml&logoColor=white" alt="YAML" title="YAML configuration" /></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Domain-Time%20Series-0A66C2?style=flat-square" alt="Domain: Time Series" />
  <img src="https://img.shields.io/badge/Project-Academic%20Lab%20Repository-6E7681?style=flat-square" alt="Project: Academic Lab Repository" />
  <img src="https://img.shields.io/badge/Lab%201-Implemented-2EA043?style=flat-square" alt="Lab 1 implemented" />
  <img src="https://img.shields.io/badge/Labs%202--4-Scaffold-D29922?style=flat-square" alt="Labs 2-4 scaffold" />
  <img src="https://img.shields.io/badge/Testing-pytest%204%20tiers-8957E5?style=flat-square" alt="Testing: pytest, four tiers" />
  <img src="https://img.shields.io/badge/Status-Active%20Development-1F6FEB?style=flat-square" alt="Status: Active development" />
</p>

</div>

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
      <td align="left">07 &mdash; <a href="#7-example-input--output">Example Input / Output</a></td>
    </tr>
    <tr>
      <td align="left">03 &mdash; <a href="#3-main-features">Main Features</a></td>
      <td align="left">08 &mdash; <a href="#8-results">Results</a></td>
    </tr>
    <tr>
      <td align="left">04 &mdash; <a href="#4-system-architecture">System Architecture</a></td>
      <td align="left">09 &mdash; <a href="#9-limitations">Limitations</a></td>
    </tr>
    <tr>
      <td align="left">05 &mdash; <a href="#5-folder-structure">Folder Structure</a></td>
      <td align="left">10 &mdash; <a href="#10-future-improvements">Future Improvements</a></td>
    </tr>
  </tbody>
</table>

---

## 1. Project Overview

This repository collects time series coursework, laboratory practice and presentation material for a university-style data analysis program. It is organized as a layered Python workspace: every lab is self-contained with its own `config/`, `src/`, `notebook/`, `results/` and `__tests__/` directories, while shared infrastructure lives in `libs/shared/`.

Lab 1 is the implemented reference lab. It explores the classic monthly `AirPassengers` dataset (international airline passengers, 1949-01 to 1960-12, 144 observations) and builds diagnostic evidence before any forecasting model is chosen: autocorrelation structure, a white-noise baseline, and seasonal-trend decomposition.

<table>
  <thead>
    <tr>
      <th align="left">Project Attribute</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong>Domain</strong></td>
      <td align="left">Time series analysis, exploratory diagnostics and pre-modeling statistical testing</td>
    </tr>
    <tr>
      <td align="left"><strong>Project Type</strong></td>
      <td align="left">Academic lab and practice repository (coursework + labs + presentation)</td>
    </tr>
    <tr>
      <td align="left"><strong>Main Language</strong></td>
      <td align="left">Python 3.10</td>
    </tr>
    <tr>
      <td align="left"><strong>Development Environment</strong></td>
      <td align="left">Jupyter Notebook (presentation layer) + Python package-style modules</td>
    </tr>
    <tr>
      <td align="left"><strong>Core Libraries</strong></td>
      <td align="left"><code>pandas</code>, <code>numpy</code>, <code>statsmodels</code>, <code>matplotlib</code>, <code>kagglehub</code>, <code>python-dotenv</code>, <code>pyyaml</code></td>
    </tr>
    <tr>
      <td align="left"><strong>Core Tasks</strong></td>
      <td align="left">ACF/PACF analysis, white-noise comparison, STL and Classical decomposition, residual diagnostics</td>
    </tr>
    <tr>
      <td align="left"><strong>Project Scope</strong></td>
      <td align="left">Four labs (<code>lab_1</code> to <code>lab_4</code>); only Lab 1 currently contains executable implementation</td>
    </tr>
    <tr>
      <td align="left"><strong>Intended Audience</strong></td>
      <td align="left">Students, instructors and developers studying applied time series analysis</td>
    </tr>
  </tbody>
</table>

### Workspace groups

<table>
  <thead>
    <tr>
      <th align="left">Group</th>
      <th align="left">Role</th>
      <th align="left">Current State</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><code>src/coursework/</code></td>
      <td align="left">Course assignments and common material</td>
      <td align="left">Directory scaffold with README files only</td>
    </tr>
    <tr>
      <td align="left"><code>src/lab/</code></td>
      <td align="left">Laboratory practice, four independent labs</td>
      <td align="left">Lab 1 implemented; Labs 2&ndash;4 scaffolded</td>
    </tr>
    <tr>
      <td align="left"><code>src/presentation/</code></td>
      <td align="left">Presentation material</td>
      <td align="left">Directory scaffold with README files only</td>
    </tr>
    <tr>
      <td align="left"><code>libs/shared/</code></td>
      <td align="left">Cross-project reusable components</td>
      <td align="left">Directory scaffold with README files only</td>
    </tr>
    <tr>
      <td align="left"><code>docs/</code></td>
      <td align="left">Plans, architecture decisions, lab reports and governance rules</td>
      <td align="left">Lab 1 planning and reporting documents present</td>
    </tr>
    <tr>
      <td align="left"><code>tests/</code></td>
      <td align="left">Centralized test discovery location</td>
      <td align="left">README placeholder</td>
    </tr>
  </tbody>
</table>

---

## 2. Problem Statement

Before training any forecasting model, an analyst must decide whether a series contains predictable structure or is indistinguishable from random noise, and which components drive it. The Lab 1 problem is stated as four quantitative questions over a univariate series $Y_t$:

1. **Does $Y_t$ exhibit autocorrelation, and at which lags?** Short-term inertia, trend signature and seasonal cycles at lags 12, 24 and 36.
2. **Is $Y_t$ fundamentally different from white noise?** A pure random process has no forecastable memory; the empirical series should show a clear contrast in its ACF and in Ljung&ndash;Box statistics.
3. **What composes $Y_t$?** Trend, seasonal and residual components, their relative strength, and whether the residual is itself white noise.
4. **Is the series forecastable, and how should it be modeled?** Consolidated evidence for choosing a modeling strategy.

### Formal framing

For an observed series $Y_t$ with $t = 1, \dots, n$:

$$
\rho_k = \frac{\operatorname{Cov}(Y_t, Y_{t-k})}{\operatorname{Var}(Y_t)}, \qquad
\alpha_k = \operatorname{Corr}\!\left(Y_t - \mathbb{E}[Y_t \mid Y_{t-1}, \dots, Y_{t-k+1}],\; Y_{t-k}\right)
$$

where $\rho_k$ is the autocorrelation at lag $k$ and $\alpha_k$ is the partial autocorrelation. Under the white-noise null hypothesis, the 95% confidence bound is approximately

$$
\left|\rho_k\right| \le \frac{z_{0.975}}{\sqrt{n}} = \frac{1.96}{\sqrt{144}} \approx 0.1633 .
$$

The Ljung&ndash;Box statistic aggregates these deviations:

$$
Q = n(n+2)\sum_{k=1}^{h}\frac{\hat{\rho}_k^{\,2}}{n-k} \;\sim\; \chi^2_{h} \text{ under } H_0 .
$$

Additive decomposition expresses the series as

$$
Y_t = T_t + S_t + R_t ,
$$

and the FPP3 component-strength measures used in Lab 1 are

$$
F_T = \max\!\left(0,\; 1 - \frac{\operatorname{Var}(R_t)}{\operatorname{Var}(T_t + R_t)}\right), \qquad
F_S = \max\!\left(0,\; 1 - \frac{\operatorname{Var}(R_t)}{\operatorname{Var}(S_t + R_t)}\right).
$$

### Modeling challenges

<table>
  <thead>
    <tr>
      <th align="left">Challenge</th>
      <th align="left">Evidence in this project</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Non-stationarity</td>
      <td align="left">ACF decays very slowly and stays above the confidence bound at all 40 tested lags</td>
    </tr>
    <tr>
      <td align="left">Multiplicative variance</td>
      <td align="left">Within-year amplitude grows from 44 to 232 across the 12 observed years</td>
    </tr>
    <tr>
      <td align="left">Seasonality</td>
      <td align="left">Local ACF peaks verified at lags 12, 24 and 36</td>
    </tr>
    <tr>
      <td align="left">Short series</td>
      <td align="left">144 observations force care with PACF estimators; the default Yule&ndash;Walker PACF is numerically unstable here</td>
    </tr>
  </tbody>
</table>

---

## 3. Main Features

Every feature below is verified against source code or a stored artifact.

<table>
  <thead>
    <tr>
      <th align="left">Feature</th>
      <th align="left">Description</th>
      <th align="left">Implementation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong>Centralized configuration</strong></td>
      <td align="left">Single YAML source for dataset, paths, ACF/PACF, white noise, decomposition, data quality and visualization parameters</td>
      <td align="left"><a href="src/lab/lab_1/config/config.yaml"><code>config/config.yaml</code></a></td>
    </tr>
    <tr>
      <td align="left"><strong>Cache-first data loading</strong></td>
      <td align="left">Kaggle dataset downloaded only when absent; cleaning to monthly-start (<code>MS</code>) frequency</td>
      <td align="left"><a href="src/lab/lab_1/src/data_loader.py"><code>src/data_loader.py</code></a></td>
    </tr>
    <tr>
      <td align="left"><strong>ACF/PACF analysis</strong></td>
      <td align="left">40 lags, Levinson&ndash;Durbin PACF, 95% bound, seasonal local-peak verification</td>
      <td align="left"><a href="src/lab/lab_1/src/autocorrelation.py"><code>src/autocorrelation.py</code></a></td>
    </tr>
    <tr>
      <td align="left"><strong>White-noise baseline</strong></td>
      <td align="left">Seeded Gaussian noise, ACF comparison and Ljung&ndash;Box tests at lags 10, 20, 40</td>
      <td align="left"><a href="src/lab/lab_1/src/white_noise.py"><code>src/white_noise.py</code></a></td>
    </tr>
    <tr>
      <td align="left"><strong>Decomposition</strong></td>
      <td align="left">STL (raw and log scale) and Classical multiplicative decomposition with FPP3 strengths and residual diagnostics</td>
      <td align="left"><a href="src/lab/lab_1/src/decomposition.py"><code>src/decomposition.py</code></a></td>
    </tr>
    <tr>
      <td align="left"><strong>Standardized visualization</strong></td>
      <td align="left">Reusable Matplotlib figure builders for series, ACF panels, decomposition and residual diagnostics</td>
      <td align="left"><a href="src/lab/lab_1/src/visualization.py"><code>src/visualization.py</code></a></td>
    </tr>
    <tr>
      <td align="left"><strong>Artifact persistence</strong></td>
      <td align="left">Uniform PNG, CSV and JSON export into per-exercise result folders</td>
      <td align="left"><a href="src/lab/lab_1/src/artifact_io.py"><code>src/artifact_io.py</code></a></td>
    </tr>
    <tr>
      <td align="left"><strong>Four-tier testing</strong></td>
      <td align="left">Configuration schema, module units, notebook smoke checks and integrated deliverables</td>
      <td align="left"><a href="src/lab/lab_1/config/__tests__/README.md"><code>config/__tests__</code></a>, <a href="src/lab/lab_1/src/__tests__/README.md"><code>src/__tests__</code></a>, <a href="src/lab/lab_1/notebook/__tests__/README.md"><code>notebook/__tests__</code></a>, <a href="src/lab/lab_1/__tests__/README.md"><code>__tests__</code></a></td>
    </tr>
  </tbody>
</table>

### Lab index

<table>
  <thead>
    <tr>
      <th align="left">Lab</th>
      <th align="left">Topic</th>
      <th align="left">Implemented Methods</th>
      <th align="left">Entry Point</th>
      <th align="center">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong>Lab 1</strong></td>
      <td align="left">Structure exploration and pre-modeling diagnostics</td>
      <td align="left">ACF/PACF, white-noise test, STL, Classical decomposition, residual diagnostics</td>
      <td align="left"><a href="src/lab/lab_1/notebook/01_acf_pacf.ipynb"><code>notebook/01_acf_pacf.ipynb</code></a>, <a href="src/lab/lab_1/notebook/02_white_noise.ipynb"><code>02_white_noise.ipynb</code></a>, <a href="src/lab/lab_1/notebook/03_decomposition.ipynb"><code>03_decomposition.ipynb</code></a>, <a href="src/lab/lab_1/notebook/04_data_quality.ipynb"><code>04_data_quality.ipynb</code></a></td>
      <td align="center">Implemented</td>
    </tr>
    <tr>
      <td align="left">Lab 2</td>
      <td align="left">Not yet documented</td>
      <td align="left">&mdash;</td>
      <td align="left"><a href="src/lab/lab_2/README.md"><code>lab_2/README.md</code></a></td>
      <td align="center">Scaffold</td>
    </tr>
    <tr>
      <td align="left">Lab 3</td>
      <td align="left">Not yet documented</td>
      <td align="left">&mdash;</td>
      <td align="left"><a href="src/lab/lab_3/README.md"><code>lab_3/README.md</code></a></td>
      <td align="center">Scaffold</td>
    </tr>
    <tr>
      <td align="left">Lab 4</td>
      <td align="left">Not yet documented</td>
      <td align="left">&mdash;</td>
      <td align="left"><a href="src/lab/lab_4/README.md"><code>lab_4/README.md</code></a></td>
      <td align="center">Scaffold</td>
    </tr>
  </tbody>
</table>

---

## 4. System Architecture

### 4.1 Layered architecture

Each lab follows a one-directional dependency chain: configuration feeds the reusable domain library, which the notebooks orchestrate, producing standardized artifacts that the test suite verifies read-only.

```mermaid
flowchart TD
    CFG["config/config.yaml<br/>single parameter source"]
    SRC["src/<br/>reusable infrastructure modules"]
    NB["notebook/<br/>thin presentation layer"]
    RES["results/exercise_N_*/<br/>PNG + CSV + summary.json + REPORT.md"]
    TST["__tests__/<br/>four verification tiers"]

    CFG --> SRC
    SRC --> NB
    NB --> RES
    CFG -.-> TST
    SRC -.-> TST
    NB -.-> TST
    RES -.-> TST
```

<table>
  <thead>
    <tr>
      <th align="left">Component</th>
      <th align="left">Responsibility</th>
      <th align="left">Implementation Reference</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Configuration layer</td>
      <td align="left">Owns every runtime parameter; no business value is hardcoded downstream</td>
      <td align="left"><a href="src/lab/lab_1/config/config.yaml"><code>lab_1/config/config.yaml</code></a></td>
    </tr>
    <tr>
      <td align="left">Infrastructure layer</td>
      <td align="left">Single-purpose modules: loading, computation, plotting, persistence</td>
      <td align="left"><a href="src/lab/lab_1/src/README.md"><code>lab_1/src/</code></a></td>
    </tr>
    <tr>
      <td align="left">Presentation layer</td>
      <td align="left">One notebook per exercise; imports modules, displays results, writes conclusions</td>
      <td align="left"><a href="src/lab/lab_1/notebook/README.md"><code>lab_1/notebook/</code></a></td>
    </tr>
    <tr>
      <td align="left">Artifact layer</td>
      <td align="left">Standardized outputs consumable by later exercises and reports</td>
      <td align="left"><a href="src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md"><code>lab_1/results/</code></a></td>
    </tr>
    <tr>
      <td align="left">Verification layer</td>
      <td align="left">Four tiers, from configuration schema to integrated deliverables</td>
      <td align="left"><code>*/__tests__/</code></td>
    </tr>
  </tbody>
</table>

### 4.2 Repository organization

```mermaid
flowchart LR
    ROOT["TOTAL_LAB-PARACTICE_TIME_SERIES"]
    CW["src/coursework<br/>course assignments"]
    LAB["src/lab<br/>lab_1 .. lab_4"]
    PRES["src/presentation<br/>slides material"]
    LIBS["libs/shared<br/>reusable components"]
    DOCS["docs<br/>plans, ADRs, reports, rules"]
    TESTS["tests<br/>central discovery"]

    ROOT --> CW
    ROOT --> LAB
    ROOT --> PRES
    ROOT --> LIBS
    ROOT --> DOCS
    ROOT --> TESTS
```

### 4.3 Lab 1 execution data flow

```mermaid
flowchart TD
    A["notebook/NN_*.ipynb"] --> B["config_loader<br/>load_config / resolve_lab_paths"]
    B --> C["data_loader<br/>load_or_prepare_dataset"]
    C --> D["analysis modules<br/>autocorrelation / white_noise / decomposition"]
    D --> E["visualization<br/>figure builders"]
    E --> F["artifact_io<br/>save_figure / save_dataframe_csv / save_summary_json"]
    F --> G["results/exercise_N_*/"]

    C -.-> RAW["data/raw/AirPassengers.csv<br/>read-only cache"]
    C -.-> PROC["data/processed/AirPassengers_clean.csv"]
```

A full flow-to-code traceability table is maintained in [flow_to_code_architecture.md](docs/rule_for_human&AI/architecture_rule/flow_to_code_architecture.md), and the architecture decisions are recorded in the [ADR index](docs/architecture/adr/README.md).

---

## 5. Folder Structure

```text
TOTAL_LAB-PARACTICE_TIME_SERIES/
├── README.md
├── .gitignore
├── .agents/                     Agent constitution, rules and templates
├── .claude/ .codex/ .cursor/ .gemini/   Runtime agent configs + signatures
├── docs/
│   ├── architecture/
│   │   ├── README.md
│   │   └── adr/                 ADR-001 .. ADR-006
│   ├── agent-signatures/        Agent acknowledgements and archive
│   ├── description&report/
│   │   ├── labs/lab1/ .. lab4/  DATA_DESCRIPTION, ENV_SETUP_GUIDE, AUDIT_REPORT + Lab slide deck
│   │   └── presentations/       Topic presentation decks (HTML)
│   ├── plan/
│   │   ├── plan_overview/lab1/  LAB1-PLAN.MD
│   │   ├── plan_before_process/lab1/  Per-exercise plans
│   │   └── plan_detail/         Per-lab detail plans
│   └── rule_for_human&AI/       Architecture, code and working rules
├── libs/
│   └── shared/                  Cross-project reusable component
├── src/
│   ├── coursework/              Course assignments
│   ├── presentation/            Presentation material
│   ├── tests/                   Source-level test notes
│   └── lab/
│       ├── commons/
│       └── lab_1/               Implemented reference lab
│           ├── README.md
│           ├── requirements.txt
│           ├── .env.example
│           ├── config/          config.yaml + schema tests
│           ├── data/            raw/ and processed/ (gitignored)
│           ├── notebook/        01..04 .ipynb + smoke tests
│           ├── results/         exercise_1_acf_pacf/
│           │                    exercise_2_white_noise/
│           │                    exercise_3_decomposition/
│           │                    exercise_4_data_quality/
│           ├── src/             Infrastructure modules + unit tests
│           └── __tests__/       Integrated deliverable tests
├── tests/                       Centralized test discovery
└── venv/                        Local virtual environment (gitignored)
```

<table>
  <thead>
    <tr>
      <th align="left">Directory / File</th>
      <th align="left">Purpose</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><code>src/lab/lab_1/src/</code></td>
      <td align="left">Reusable infrastructure: <code>config_loader</code>, <code>data_loader</code>, <code>autocorrelation</code>, <code>white_noise</code>, <code>decomposition</code>, <code>visualization</code>, <code>artifact_io</code></td>
    </tr>
    <tr>
      <td align="left"><code>src/lab/lab_1/notebook/</code></td>
      <td align="left">Executed presentation notebooks, one per exercise</td>
    </tr>
    <tr>
      <td align="left"><code>src/lab/lab_1/results/</code></td>
      <td align="left">Standardized artifacts: figures, tables, summaries and reports</td>
    </tr>
    <tr>
      <td align="left"><code>src/lab/lab_1/config/</code></td>
      <td align="left">The only parameter source for Lab 1</td>
    </tr>
    <tr>
      <td align="left"><code>src/lab/lab_1/data/</code></td>
      <td align="left">Local dataset cache; excluded by <code>.gitignore</code></td>
    </tr>
    <tr>
      <td align="left"><code>docs/</code></td>
      <td align="left">Evolving project knowledge: architecture records, lab reports, plans and governance rules</td>
    </tr>
    <tr>
      <td align="left"><code>.agents/</code></td>
      <td align="left">Immutable agent constitution, shared rules and document templates</td>
    </tr>
    <tr>
      <td align="left"><code>libs/shared/</code></td>
      <td align="left">Reserved for components reused across projects</td>
    </tr>
  </tbody>
</table>

Per-lab details start from the [Lab 1 README](src/lab/lab_1/README.md), which documents its own sub-structure.

---

## 6. Installation / Run / Test

### 6.1 Prerequisites

<table>
  <thead>
    <tr>
      <th align="left">Requirement</th>
      <th align="left">Detail</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Python</td>
      <td align="left">3.10 (the verified development environment); no version is pinned in a manifest</td>
    </tr>
    <tr>
      <td align="left">Package manager</td>
      <td align="left"><code>pip</code> with <code>venv</code></td>
    </tr>
    <tr>
      <td align="left">Notebook runtime</td>
      <td align="left">Jupyter Notebook or JupyterLab</td>
    </tr>
    <tr>
      <td align="left">Dataset</td>
      <td align="left"><code>AirPassengers</code> from Kaggle <code>chirag19/air-passengers</code>, or a cached CSV at <code>src/lab/lab_1/data/raw/AirPassengers.csv</code></td>
    </tr>
    <tr>
      <td align="left">Credentials</td>
      <td align="left">Optional <code>KAGGLE_API_TOKEN</code> in <code>src/lab/lab_1/.env</code>, required only for the first download</td>
    </tr>
  </tbody>
</table>

### 6.2 Installation

The only dependency manifest in the repository is [src/lab/lab_1/requirements.txt](src/lab/lab_1/requirements.txt).

```bash
# From the repository root
python -m venv .venv
source .venv/bin/activate

pip install -r src/lab/lab_1/requirements.txt
pip install jupyter pytest
```

`jupyter` and `pytest` are the tooling used to run notebooks and tests; the requirements file pins the analysis libraries.

### 6.3 Environment configuration

```bash
# Only needed when data/raw/AirPassengers.csv is not cached yet
cp src/lab/lab_1/.env.example src/lab/lab_1/.env
# Then edit .env and set KAGGLE_API_TOKEN
```

See [ENV_SETUP_GUIDE.md](docs/description&report/labs/lab1/ENV_SETUP_GUIDE.md) for the detailed Kaggle token procedure. The `.env` file is gitignored and must never be committed.

### 6.4 Repository acquisition

A Git remote exists for this project:

```bash
git clone https://github.com/TiCoder-coder/TOTAL_LAB-PARACTICE_TIME_SERIES.git
cd TOTAL_LAB-PARACTICE_TIME_SERIES
```

The active development branch in the local checkout is `lab1.v3`.

### 6.5 How to run

Each notebook is an independent entry point; there is no `main.py`.

```bash
# Start Jupyter from the repository root
jupyter notebook
```

Then open, for example:

```text
src/lab/lab_1/notebook/01_acf_pacf.ipynb        ACF/PACF analysis
src/lab/lab_1/notebook/02_white_noise.ipynb     White-noise comparison
src/lab/lab_1/notebook/03_decomposition.ipynb   STL and Classical decomposition
src/lab/lab_1/notebook/04_data_quality.ipynb    Missing values, imputation and outlier detection
```

<table>
  <thead>
    <tr>
      <th align="left">Aspect</th>
      <th align="left">Detail</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Working directory</td>
      <td align="left">Repository root (notebooks inject <code>src/lab/lab_1/src</code> into <code>sys.path</code>)</td>
    </tr>
    <tr>
      <td align="left">Required inputs</td>
      <td align="left">Cached or downloadable <code>AirPassengers</code> dataset</td>
    </tr>
    <tr>
      <td align="left">Expected output</td>
      <td align="left">Artifacts written to <code>src/lab/lab_1/results/exercise_N_*/</code></td>
    </tr>
    <tr>
      <td align="left">Runtime</td>
      <td align="left">Seconds per notebook; STL and Ljung&ndash;Box on 144 observations are inexpensive</td>
    </tr>
  </tbody>
</table>

### 6.6 How to test

The project has a four-tier `pytest` suite: 14 test files covering configuration schema, infrastructure modules, notebook smoke checks and integrated deliverables.

```bash
# All four tiers
pytest src/lab/lab_1 -q

# One tier at a time
pytest src/lab/lab_1/config/__tests__ -q
pytest src/lab/lab_1/src/__tests__ -q
pytest src/lab/lab_1/notebook/__tests__ -q
pytest src/lab/lab_1/__tests__ -q
```

The suite requires the dependencies from `requirements.txt` plus the cached dataset (or Kaggle credentials) because data-loading tests fetch `AirPassengers.csv` when it is absent. No CI workflow is configured in the repository, so no automated pass/fail badge is published.

### 6.7 Reproducibility notes

<table>
  <thead>
    <tr>
      <th align="left">Setting</th>
      <th align="left">Value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Random seed (white noise, data quality)</td>
      <td align="left"><code>42</code></td>
    </tr>
    <tr>
      <td align="left">PACF estimator</td>
      <td align="left"><code>method="ldb"</code> (Levinson&ndash;Durbin)</td>
    </tr>
    <tr>
      <td align="left">Significance level</td>
      <td align="left"><code>alpha = 0.05</code>, <code>z_critical_95 = 1.96</code></td>
    </tr>
    <tr>
      <td align="left">Seasonal period</td>
      <td align="left"><code>12</code> months</td>
    </tr>
    <tr>
      <td align="left">Dataset version</td>
      <td align="left">Kaggle <code>chirag19/air-passengers</code>, monthly index <code>MS</code></td>
    </tr>
    <tr>
      <td align="left">Execution order</td>
      <td align="left">Notebooks 01 &rarr; 02 &rarr; 03; each is independently runnable</td>
    </tr>
  </tbody>
</table>

---

## 7. Example Input / Output

Examples below are taken from existing artifacts in the repository, not invented.

### 7.1 Input &mdash; `data/raw/AirPassengers.csv`

```csv
Month,Passengers
1949-01,112
1949-02,118
1949-03,132
...
1960-12,432
```

After cleaning (`data/processed/AirPassengers_clean.csv`) the index is a monthly-start `DatetimeIndex` and the series has no missing values.

### 7.2 Output &mdash; Lab 1, Exercise 1: autocorrelation table

From [acf_pacf_40lags.csv](src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv) (values rounded, 41 rows for lags 0&ndash;40):

```text
lag        acf       pacf     ci_bound
0       1.0000     1.0000      0.1633
1       0.9480     0.9480      0.1633
12      0.7604    -0.0753      0.1633
24      0.5322    -0.0266      0.1633
```

From [summary.json](src/lab/lab_1/results/exercise_1_acf_pacf/summary.json):

```json
{
  "n_observations": 144,
  "confidence_bound_95pct": 0.1633,
  "acf_lag1": 0.948,
  "pacf_lag1": 0.948,
  "acf_lag12": 0.7604,
  "acf_lag24": 0.5322,
  "acf_lag36": 0.337,
  "n_significant_acf_of_40": 40,
  "n_significant_pacf_of_40": 6
}
```

### 7.3 Output &mdash; Lab 1, Exercise 2: white noise versus observed series

From [summary.json](src/lab/lab_1/results/exercise_2_white_noise/summary.json):

<table>
  <thead>
    <tr>
      <th align="left">Quantity</th>
      <th align="right">White noise (seed 42, n = 1000)</th>
      <th align="right">AirPassengers (n = 144)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Lags outside the 95% CI (of 40)</td>
      <td align="right">~1 (2 expected by chance)</td>
      <td align="right">40</td>
    </tr>
    <tr>
      <td align="left">Maximum absolute ACF</td>
      <td align="right">~0.09</td>
      <td align="right">0.948</td>
    </tr>
    <tr>
      <td align="left">Ljung&ndash;Box p-value, lag 10 / 20 / 40</td>
      <td align="right">0.33 / 0.14 / 0.56</td>
      <td align="right">1.1e-177 / 5.3e-292 / 0.0</td>
    </tr>
  </tbody>
</table>

### 7.4 Output &mdash; Lab 1, Exercise 3: decomposition summaries

From [summary.json](src/lab/lab_1/results/exercise_3_decomposition/summary.json):

```json
{
  "observed_yearly_growth": {
    "first_year": 1949,
    "last_year": 1960,
    "first_year_mean": 126.67,
    "last_year_mean": 476.17,
    "mean_growth_ratio": 3.76,
    "first_year_amplitude": 44.0,
    "last_year_amplitude": 232.0,
    "amplitude_growth_ratio": 5.27
  }
}
```

Every example is traceable to the artifact path cited above and to the generating notebook.

---

## 8. Results

All results below are read from stored artifacts produced by the executed notebooks in this repository. They were not regenerated for this README.

### 8.1 Exercise 1 &mdash; ACF/PACF

<table>
  <thead>
    <tr>
      <th align="left">Metric</th>
      <th align="right">Value</th>
      <th align="left">Interpretation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">ACF(1)</td>
      <td align="right">0.9480</td>
      <td align="left">Very strong short-term inertia</td>
    </tr>
    <tr>
      <td align="left">ACF(12)</td>
      <td align="right">0.7604</td>
      <td align="left">Pronounced 12-month seasonality</td>
    </tr>
    <tr>
      <td align="left">ACF(24)</td>
      <td align="right">0.5322</td>
      <td align="left">Second seasonal harmonic still strong</td>
    </tr>
    <tr>
      <td align="left">ACF(36)</td>
      <td align="right">0.3370</td>
      <td align="left">Still above the 95% bound</td>
    </tr>
    <tr>
      <td align="left">Significant ACF lags</td>
      <td align="right">40 / 40</td>
      <td align="left">Non-stationary series with trend</td>
    </tr>
    <tr>
      <td align="left">Significant PACF lags</td>
      <td align="right">6 / 40</td>
      <td align="left">Small number of meaningful AR terms</td>
    </tr>
    <tr>
      <td align="left">Seasonal local peaks</td>
      <td align="right">12, 24, 36</td>
      <td align="left">All verified as local maxima</td>
    </tr>
  </tbody>
</table>

<p align="center">
  <img src="src/lab/lab_1/results/exercise_1_acf_pacf/01_airpassengers_timeseries.png" alt="AirPassengers monthly series 1949-1960" width="720" />
</p>

<p align="center">
  <img src="src/lab/lab_1/results/exercise_1_acf_pacf/02_acf_pacf_40lags.png" alt="ACF and PACF of AirPassengers to 40 lags with 95% confidence bounds" width="720" />
</p>

### 8.2 Exercise 2 &mdash; White noise

The seeded Gaussian noise behaves as expected: mean approximately -0.029, standard deviation approximately 0.989, almost all lags inside the confidence bound, and Ljung&ndash;Box does not reject the null. AirPassengers, by contrast, has 40 of 40 lags outside the bound and Ljung&ndash;Box p-values effectively zero. The observed series is therefore clearly distinguishable from white noise and contains forecastable structure.

<p align="center">
  <img src="src/lab/lab_1/results/exercise_2_white_noise/03_acf_comparison_wn_vs_airpassengers.png" alt="ACF comparison between white noise and AirPassengers" width="720" />
</p>

### 8.3 Exercise 3 &mdash; Decomposition

<table>
  <thead>
    <tr>
      <th align="left">Method</th>
      <th align="left">Model</th>
      <th align="right">Trend Strength <em>F<sub>T</sub></em></th>
      <th align="right">Seasonal Strength <em>F<sub>S</sub></em></th>
      <th align="right">Residual lags outside CI</th>
      <th align="right">Max |ACF|</th>
      <th align="right">Ljung&ndash;Box p (10 / 20 / 40)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">STL (raw series)</td>
      <td align="left">Additive</td>
      <td align="right">0.9962</td>
      <td align="right">0.9753</td>
      <td align="right">4 / 40</td>
      <td align="right">0.2483</td>
      <td align="right">0.0030 / 0.0015 / 0.0339</td>
    </tr>
    <tr>
      <td align="left">STL (log scale)</td>
      <td align="left">Additive</td>
      <td align="right">0.9961</td>
      <td align="right">0.9593</td>
      <td align="right">4 / 40</td>
      <td align="right">0.3747</td>
      <td align="right">0.0003 / 0.0005 / 0.0017</td>
    </tr>
    <tr>
      <td align="left">Classical</td>
      <td align="left">Multiplicative</td>
      <td align="right">0.9927</td>
      <td align="right">0.9337</td>
      <td align="right">15 / 40</td>
      <td align="right">0.4034</td>
      <td align="right">8.6e-12 / 2.0e-18 / 3.7e-19</td>
    </tr>
  </tbody>
</table>

<p align="center">
  <img src="src/lab/lab_1/results/exercise_3_decomposition/01_stl_decomposition.png" alt="STL decomposition into trend, seasonal and residual components" width="720" />
</p>

<p align="center">
  <img src="src/lab/lab_1/results/exercise_3_decomposition/03_residual_diagnostics.png" alt="Residual series and residual ACF diagnostics" width="720" />
</p>

Both trend and seasonal strength exceed 0.93 in every method, so the series is dominated by deterministic structure. STL residuals are far cleaner than Classical residuals, but neither is pure white noise: STL still shows short-term autocorrelation. This supports a combined strategy of log transformation (variance stabilization) plus AR/MA terms, such as SARIMA, for forecasting.

### 8.4 Is the series forecastable?

Yes, based on the verified evidence: the ACF decays slowly with seasonal repetition at 12, 24 and 36; Ljung&ndash;Box strongly rejects the no-autocorrelation null; and both component strengths are high. The natural next step is a seasonal-difference model on the log scale, with residual checking after fitting.

### 8.5 Result artifacts

<table>
  <thead>
    <tr>
      <th align="left">Exercise</th>
      <th align="left">Artifacts</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Exercise 1</td>
      <td align="left"><a href="src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md">REPORT.md</a>, <a href="src/lab/lab_1/results/exercise_1_acf_pacf/summary.json">summary.json</a>, <a href="src/lab/lab_1/results/exercise_1_acf_pacf/acf_pacf_40lags.csv">acf_pacf_40lags.csv</a>, 2 figures</td>
    </tr>
    <tr>
      <td align="left">Exercise 2</td>
      <td align="left"><a href="src/lab/lab_1/results/exercise_2_white_noise/REPORT.md">REPORT.md</a>, <a href="src/lab/lab_1/results/exercise_2_white_noise/summary.json">summary.json</a>, <a href="src/lab/lab_1/results/exercise_2_white_noise/white_noise_acf.csv">white_noise_acf.csv</a>, 3 figures</td>
    </tr>
    <tr>
      <td align="left">Exercise 3</td>
      <td align="left"><a href="src/lab/lab_1/results/exercise_3_decomposition/REPORT.md">REPORT.md</a>, <a href="src/lab/lab_1/results/exercise_3_decomposition/summary.json">summary.json</a>, <a href="src/lab/lab_1/results/exercise_3_decomposition/decomposition_components.csv">decomposition_components.csv</a>, 3 figures</td>
    </tr>
    <tr>
      <td align="left">Exercise 4</td>
      <td align="left"><a href="src/lab/lab_1/results/exercise_4_data_quality/REPORT.md">REPORT.md</a>, <a href="src/lab/lab_1/results/exercise_4_data_quality/summary.json">summary.json</a>, 5 CSVs, 7 figures</td>
    </tr>
  </tbody>
</table>

---

## 9. Limitations

### 9.1 Verified limitations

<table>
  <thead>
    <tr>
      <th align="left">Area</th>
      <th align="left">Limitation</th>
      <th align="left">Evidence</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Coverage</td>
      <td align="left">Only Lab 1 contains executable code; Labs 2&ndash;4, coursework and presentation are README scaffolds</td>
      <td align="left">Directory inspection shows only <code>.gitkeep</code> and <code>README.md</code> in those folders</td>
    </tr>
    <tr>
      <td align="left">Exercises</td>
      <td align="left">Exercises 5 (visualization) and 6 (final report) have no notebook or artifact yet</td>
      <td align="left"><code>notebook/</code> contains 01&ndash;04 only</td>
    </tr>
    <tr>
      <td align="left">Dependency management</td>
      <td align="left">A single <code>requirements.txt</code> in Lab 1; no lock file, and no pinned Python version</td>
      <td align="left"><a href="src/lab/lab_1/requirements.txt">requirements.txt</a></td>
    </tr>
    <tr>
      <td align="left">Automated testing</td>
      <td align="left">No CI workflow is configured; the suite depends on local dependencies and cached data</td>
      <td align="left">No workflow files exist; data-loading tests require the dataset</td>
    </tr>
    <tr>
      <td align="left">Data availability</td>
      <td align="left"><code>data/</code> is gitignored, so a fresh clone must download or place the dataset before running tests</td>
      <td align="left"><code>.gitignore</code> excludes <code>data/</code></td>
    </tr>
    <tr>
      <td align="left">Licensing</td>
      <td align="left">No <code>LICENSE</code> file exists in the repository</td>
      <td align="left">Root directory inspection</td>
    </tr>
    <tr>
      <td align="left">PACF numerical stability</td>
      <td align="left">The default Yule&ndash;Walker PACF is degenerate on this short trending series (PACF(39) &asymp; 37.1, outside [-1, 1]); <code>ldb</code> is mandatory</td>
      <td align="left"><a href="src/lab/lab_1/results/exercise_1_acf_pacf/REPORT.md">Exercise 1 REPORT.md</a></td>
    </tr>
  </tbody>
</table>

### 9.2 Scientific limitations

<table>
  <thead>
    <tr>
      <th align="left">Limitation</th>
      <th align="left">Classification</th>
      <th align="left">Explanation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Single dataset</td>
      <td align="left">Verified limitation</td>
      <td align="left">All conclusions are tied to one monthly series; no multivariate or alternative-frequency data is analyzed</td>
    </tr>
    <tr>
      <td align="left">Residual autocorrelation</td>
      <td align="left">Verified limitation</td>
      <td align="left">Neither STL nor Classical residuals pass as white noise, so a simple linear model is insufficient</td>
    </tr>
    <tr>
      <td align="left">No out-of-sample evaluation</td>
      <td align="left">Verified limitation</td>
      <td align="left">No forecast is produced or backtested; the forecastability conclusions are diagnostic, not measured error</td>
    </tr>
    <tr>
      <td align="left">Multiplicative variance</td>
      <td align="left">Verified limitation</td>
      <td align="left">Amplitude grows 5.27x across years; additive models on the raw scale are mis-specified</td>
    </tr>
    <tr>
      <td align="left">Generalization of methods</td>
      <td align="left">Potential risk</td>
      <td align="left">Thresholds and lag choices are tuned to this series and would need review on other data</td>
    </tr>
  </tbody>
</table>

---

## 10. Future Improvements

Proposed directions, derived from the limitations above. None is implemented in the current repository state.

<table>
  <thead>
    <tr>
      <th align="left">Improvement</th>
      <th align="left">Motivation</th>
      <th align="left">Expected Benefit</th>
      <th align="center">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left">Complete Exercises 5&ndash;6</td>
      <td align="left">Visualization and final report are missing</td>
      <td align="left">Full coverage of the Lab 1 syllabus</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Implement Labs 2&ndash;4</td>
      <td align="left">Three labs are scaffolds only</td>
      <td align="left">Reusable lab structure proven across topics</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Add unit-root tests (ADF, KPSS)</td>
      <td align="left">Non-stationarity is currently judged only from ACF decay</td>
      <td align="left">Formal evidence for the differencing order</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Fit and backtest SARIMA</td>
      <td align="left">No forecast model or error metric exists yet</td>
      <td align="left">Measured forecast error instead of diagnostic inference</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Add rolling-origin backtesting</td>
      <td align="left">Single-split evaluation would be misleading on 144 points</td>
      <td align="left">Robust MAE/RMSE estimates per horizon</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Configure CI for the test suite</td>
      <td align="left">No automated verification exists</td>
      <td align="left">Visible test status and regression protection</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Add a dependency lock file</td>
      <td align="left">Only loose lower bounds are pinned</td>
      <td align="left">Reproducible environments</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Package <code>src/</code> as installable module</td>
      <td align="left">Notebooks rely on <code>sys.path</code> injection</td>
      <td align="left">Clean imports outside notebooks</td>
      <td align="center">Proposed</td>
    </tr>
    <tr>
      <td align="left">Add a LICENSE</td>
      <td align="left">No license is declared</td>
      <td align="left">Clear reuse terms</td>
      <td align="center">Proposed</td>
    </tr>
  </tbody>
</table>

---

<div align="center">
  <sub>Documentation generated from verified repository evidence. Technology icons and badges are served by shields.io and require network access to render.</sub>
  <br />
  <sub><a href="#table-of-contents">Back to top</a></sub>
</div>
