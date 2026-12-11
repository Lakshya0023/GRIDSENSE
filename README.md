<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,12,20&height=270&section=header&text=GRIDSENSE&fontSize=84&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Predict%20%C2%B7%20Explain%20%C2%B7%20Prevent%20Grid%20Blackouts&descAlignY=60&descSize=22" alt="GridSense banner" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=21&duration=2800&pause=900&color=F59E0B&center=true&vCenter=true&width=950&lines=Predict+the+problem;Understand+why+it+is+happening;Simulate+what+happens+next;Test+possible+solutions;Help+the+operator+prevent+the+blackout" alt="GridSense typing animation"/>

<br/>

**A power-grid cascading-failure analysis platform that finds where failures start, traces how they spread, separates the true root cause from downstream symptoms, and tests interventions before a blackout happens.**

<br/>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-16-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](https://nextjs.org/)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![Three.js](https://img.shields.io/badge/Three.js-3D_Map-000000?style=for-the-badge&logo=threedotjs&logoColor=white)](https://threejs.org/)
[![License](https://img.shields.io/badge/License-MIT-3B82F6?style=for-the-badge)](#-license)

<br/>

[![ROC-AUC](https://img.shields.io/badge/ROC--AUC-0.9887-22C55E?style=flat-square)](#-model-performance)
[![Accuracy](https://img.shields.io/badge/Accuracy-98.47%25-22C55E?style=flat-square)](#-model-performance)
[![Recall](https://img.shields.io/badge/Recall-85.89%25-22C55E?style=flat-square)](#-model-performance)
[![Dataset](https://img.shields.io/badge/Grid_Assets-22,753-F59E0B?style=flat-square)](#-dataset)
[![Scenarios](https://img.shields.io/badge/Cascade_Scenarios-5,000-F59E0B?style=flat-square)](#-dataset)

<br/>

<a href="#-overview">Overview</a> &nbsp;·&nbsp;
<a href="#-features">Features</a> &nbsp;·&nbsp;
<a href="#-architecture">Architecture</a> &nbsp;·&nbsp;
<a href="#-how-it-works">How It Works</a> &nbsp;·&nbsp;
<a href="#-model-performance">Performance</a> &nbsp;·&nbsp;
<a href="#-api-reference">API</a> &nbsp;·&nbsp;
<a href="#-quick-start">Quick Start</a> &nbsp;·&nbsp;
<a href="#-roadmap">Roadmap</a>

</div>

<br/>

```text
  ____ ____  ___ ____  ____  _____ _   _ ____  _____
 / ___|  _ \|_ _|  _ \/ ___|| ____| \ | / ___|| ____|
| |  _| |_) || || | | \___ \|  _| |  \| \___ \|  _|
| |_| |  _ < | || |_| |___) | |___| |\  |___) | |___
 \____|_| \_\___|____/|____/|_____|_| \_|____/|_____|
```

> **GridSense** turns raw grid telemetry into an operator's decision tool. It does not just say *"something will fail"*. It says **where it starts, why, what happens next, and what to do about it.**

<br/>

## ✦ At a Glance

<div align="center">

| 🧠 **3** | 📐 **14** | 🎯 **90%** | ⚡ **0.9887** | 🌐 **12** |
|:---:|:---:|:---:|:---:|:---:|
| Prediction heads | Node features | Conformal confidence | ROC-AUC | API endpoints |

</div>

<br/>

## ✦ Overview

When one transformer or line overloads, the load it drops lands on its neighbours, and the failure can spread across the network. During a cascade, dozens of assets show alarms at once, but only one or two are the **real cause**. Operators have minutes to tell the cause from the symptoms.

GridSense works through that problem in five steps:

<div align="center">

| 🔮 Predict | 🔍 Explain | 🌊 Simulate | 🛠️ Test | 🛡️ Prevent |
|:---:|:---:|:---:|:---:|:---:|
| Failure risk per asset | True root cause vs. symptoms | Cascade path over time | Counterfactual interventions | Minimal action to halt the blackout |

</div>

```mermaid
flowchart LR
    T(["📡 Grid Telemetry<br/>SCADA + Topology"]) --> G["🕸️ Graph<br/>Construction"]
    G --> N["🧠 GAT Model<br/>Risk · Time · Load"]
    N --> R["🔍 Root-Cause<br/>Ranking"]
    R --> U["📏 Conformal<br/>Uncertainty"]
    U --> P["⚖️ Physics<br/>Validation"]
    P --> I["🛠️ What-If<br/>Interventions"]
    I --> D(["🗺️ 3D Digital Twin<br/>Operator Console"])

    classDef in fill:#FEF3C7,stroke:#F59E0B,color:#0B1220
    classDef ml fill:#DBEAFE,stroke:#3B82F6,color:#0B1220
    classDef guard fill:#EDE9FE,stroke:#8B5CF6,color:#0B1220
    classDef out fill:#22C55E,stroke:#166534,color:#fff,stroke-width:2px
    class T,G in
    class N,R ml
    class U,P,I guard
    class D out
```

<br/>

## ✦ Features

<div align="center">

| 🧠 Intelligence | 🔬 Trust & Validation | 🖥️ Operator Experience |
|:---|:---|:---|
| 3-layer multi-head Graph Attention Network | Split-conformal 90% confidence intervals | Interactive 3D digital-twin grid map |
| Node-level failure risk probability | Kirchhoff power-balance checks | Operational dashboard |
| Time-to-critical regression | Thermal and voltage limit validation | Cascade path with time offsets |
| Peak loading prediction | Pandapower AC/DC feasibility checks | Custom CSV upload and instant scoring |
| Temporal root-cause disambiguation | Held-out test-set evaluation | Swagger / OpenAPI docs |
| Counterfactual load-shed and redispatch engine | Distribution-free, finite-sample guarantees | One-command launch scripts |

</div>

<br/>

## ✦ Architecture

```text
Power Grid SCADA / Topology  (India 20k National Dataset)
  │
  ├──► Graph Construction  (14 node features + 3 edge physical attributes)
  │      ↓
  ├──► 3-Layer Multi-Head Graph Attention Network (PyTorch GAT)
  │      ├─► Failure Risk Probability Head        [0, 1]
  │      ├─► Time-to-Critical Regression Head     (hours / steps)
  │      └─► Peak Loading Regression Head         (%)
  │      ↓
  ├──► Temporal Root-Cause Hierarchy  (upstream precedence disambiguation)
  │      ↓
  ├──► Split-Conformal Prediction Uncertainty  (rigorous 90% intervals)
  │      ↓
  ├──► Kirchhoff & Thermal Physics Constraint Validation
  │      ↓
  ├──► Counterfactual What-If Optimizer  (load curtailment & redispatch)
  │      ↓
  └──► Interactive 3D Digital Twin Map & Intelligence Console  (Next.js + Three.js)
```

<div align="center">

| Layer | Technology | Purpose |
|:---|:---|:---|
| 🔌 **Backend API** | FastAPI · Pydantic v2 · Uvicorn | Async REST API on `localhost:8000` |
| 🧠 **GNN Risk Model** | PyTorch (3-layer GAT) | Multi-task node risk and time-to-critical |
| 🔍 **Root Cause** | Temporal precedence + graph traversal | Separates the originator from overload symptoms |
| 📏 **Uncertainty** | Split-conformal prediction | Distribution-free 90% confidence intervals |
| ⚖️ **Physics Validation** | Kirchhoff + Pandapower AC/DC | Power balance, thermal limits, voltage feasibility |
| 🛠️ **Intervention** | Counterfactual what-if engine | Minimal load shedding / rerouting to halt a cascade |
| 🗺️ **Frontend UI** | Next.js 16 · React 19 · Three.js · Zustand | 3D grid explorer on `localhost:3000` |

</div>

<br/>

## ✦ How It Works

```mermaid
sequenceDiagram
    autonumber
    actor O as 👷 Operator
    participant UI as 🗺️ Next.js 3D Console
    participant API as ⚡ FastAPI Backend
    participant ML as 🧠 GAT Model
    participant PH as ⚖️ Physics Checks

    O->>UI: Pick initiating node, demand stress, ambient temp
    UI->>API: POST /api/simulate
    API->>ML: Run cascade stress + GNN inference
    ML-->>API: Node risk, time-to-critical, peak load
    API->>API: Rank root causes (temporal precedence)
    API->>API: Apply conformal 90% interval
    API->>PH: Validate balance, voltage, thermal limits
    PH-->>API: Sanity-check flags
    API-->>UI: Risk map + cascade path + root cause
    O->>UI: Try load shedding
    UI->>API: POST /api/intervention
    API-->>UI: Counterfactual outcome
```

### ① Predict

A 3-layer multi-head **Graph Attention Network** reads the grid as a graph. Each asset is a node with 14 features, and each line is an edge with capacity, reactance and length. It outputs three things for every node:

<div align="center">

| 🎲 Failure Risk | ⏱️ Time-to-Critical | 📈 Peak Loading |
|:---:|:---:|:---:|
| Probability in `[0, 1]` | Hours / steps until critical | Expected peak load in % |

</div>

### ② Explain

In a cascade, many assets alarm together but only one or two started it. GridSense uses **temporal precedence** and graph traversal to score each node's root-cause likelihood and to show how much of its failure is *explained by upstream nodes*. The result is a ranked list of true originators instead of a wall of alarms.

### ③ Simulate

The cascade path is returned step by step, with the risk at each step and a time offset in hours. Operators can see *when* each asset is expected to fall, not only *whether* it will.

### ④ Validate

Predictions are never trusted blindly:

- **Split-conformal prediction** gives rigorous 90% confidence intervals with no distributional assumptions.
- **Physics checks** confirm power balance, voltage constraints, thermal constraints and power-flow convergence.

### ⑤ Prevent

The **counterfactual engine** asks *"what if we shed 12% of load at this node?"* and evaluates the outcome. It computes the minimal curtailment or redispatch needed to halt the cascade.

<br/>

## ✦ Model Performance

Evaluated on **200 held-out test scenarios (6,872 nodes)** from the India dataset.

<div align="center">

| Metric | Value | What it means |
|:---|:---:|:---|
| 🎯 **ROC-AUC** | **0.9887** | Separates failing from secure assets |
| ⚖️ **F1 Score** | **0.8392** | Balance of precision and recall |
| 🔔 **Precision** | **0.8204** | How often a cascade alert is correct |
| 📡 **Recall** | **0.8589** | Share of real failures detected |
| ✅ **Accuracy** | **0.9847** | Overall node classification accuracy |
| ⏳ **TTC MAE** | **0.1758** | Time-to-critical mean absolute error |

</div>

```text
models/gridsense_gnn.pt      ← trained checkpoint
models/feature_norm.json     ← normalization statistics
results/metrics.json         ← evaluation metrics
```

<br/>

## ✦ Dataset

GridSense is powered by the **India Cascade Dataset**.

<div align="center">

| File | Contents |
|:---|:---|
| `dataset/node_samples.csv` | **158,923** node training samples across 5,000 cascade scenarios |
| `dataset/edges.csv` | **168,757** scenario subgraph edges (`capacity_mva`, `reactance_pu`, `length_km`) |
| `dataset/scenarios.csv` | **5,000** simulated events: heatwaves, line outages, transformer overloads, cascade emergencies |
| `dataset/india_national_nodes.csv` | **22,753** grid assets with real coordinates across 20,000 Indian cities |
| `dataset/india_national_edges.csv` | **23,337** transmission lines: 765 kV, 400 kV, 220 kV, 132 kV, 33 kV |

</div>

<details>
<summary><b>📐 The 14 node features</b></summary>

<br/>

| # | Feature | Meaning |
|:-:|:---|:---|
| 1 | `f_load_pct` | Operating loading percentage |
| 2 | `f_temp_c` | Conductor / transformer core temperature (°C) |
| 3 | `f_voltage_pu_proxy` | Per-unit voltage proxy |
| 4 | `f_capacity_mva` | Rated asset capacity (MVA) |
| 5 | `f_age_years` | Asset service age (years) |
| 6 | `f_demand_mw` | Real power demand (MW) |
| 7 | `f_gen_mw` | Generation dispatch (MW) |
| 8 | `f_degree` | Graph topological degree |
| 9 | `f_ambient_c` | Ambient air temperature |
| 10 | `f_headroom_pct` | Remaining capacity headroom (%) |
| 11 | `f_stress_multiplier` | External demand stress multiplier |
| 12 | `f_load_multiplier` | Grid load factor |
| 13 | `f_weather_factor` | Weather severity multiplier |
| 14 | `f_hops_from_initiator` | Topological distance from the initiating stress |

</details>

<br/>

## ✦ Quick Start

### Prerequisites

<div align="center">

| 🐍 Python | 🟢 Node.js |
|:---:|:---:|
| **3.11+** | **18+** with npm |

</div>

<details open>
<summary><b>1 · Install Python dependencies</b></summary>

<br/>

```bash
pip install -r requirements.txt
```

</details>

<details>
<summary><b>2 · (Optional) Retrain the GNN</b></summary>

<br/>

```bash
python scripts/train.py
```

</details>

<details open>
<summary><b>3 · Install frontend dependencies</b></summary>

<br/>

```bash
npm install
```

</details>

<details open>
<summary><b>4 · Launch the backend (port 8000)</b></summary>

<br/>

```bash
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

- API root: `http://localhost:8000`
- Swagger docs: `http://localhost:8000/docs`

</details>

<details open>
<summary><b>5 · Launch the frontend (port 3000)</b></summary>

<br/>

```bash
npm run dev -- --port 3000
```

<div align="center">

| Page | URL |
|:---|:---|
| 🗺️ Map Explorer | `http://localhost:3000` or `/map-explorer` |
| 📊 Operational Dashboard | `http://localhost:3000/dashboard` |
| 📁 Custom Data Upload | `http://localhost:3000/custom-data` |

</div>

</details>

> 💡 **Shortcut:** the repo also includes `run_project.sh`, `start_gridsense.bat` and `start_gridsense.ps1` for one-command startup.

<br/>

## ✦ Deployment

The frontend (Vercel) proxies every `/api/*` request to the FastAPI backend, which must be hosted separately.

1. **Backend:** deploy the root `Dockerfile` (Render: New → Blueprint, which reads `render.yaml`; Hugging Face Spaces, Railway or Fly.io also work). Check that `https://<api-host>/api/health` returns `"status":"online"`.
2. **Frontend:** in Vercel → Project → Settings → Environment Variables, set:

| Variable | Example | Purpose |
|:---|:---|:---|
| `BACKEND_URL` | `https://gridsense-api.onrender.com` | Target of the `/api/*` proxy. Defaults to `http://127.0.0.1:8000` for local dev. |

Redeploy after setting it — the proxy target is read at build time. Without it the live site shows the *"Backend unreachable — displaying mock demo data"* banner.

> On Render's free plan the API sleeps after 15 minutes without traffic; the first request after that takes about a minute while it wakes, and the site shows demo data until then.

<br/>

## ✦ API Reference

<div align="center">

| Method | Endpoint | Description |
|:---:|:---|:---|
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/health` | Backend status, model load status, conformal coverage |
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/grid/nodes` | All grid assets with coordinates and telemetry |
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/grid/edges` | All transmission / distribution lines |
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/grid/node/{node_id}` | Telemetry and connected branches for one node |
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/grid/topology` | Full baseline healthy grid state (`GridState`) |
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/scenarios` | List cascade scenarios from the dataset |
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/scenarios/{id}` | Fetch one scenario's details |
| ![GET](https://img.shields.io/badge/GET-22C55E?style=flat-square) | `/api/model/info` | GNN architecture and evaluated test metrics |
| ![POST](https://img.shields.io/badge/POST-3B82F6?style=flat-square) | `/api/simulate` | Cascade stress simulation + GNN inference + root-cause ranking |
| ![POST](https://img.shields.io/badge/POST-3B82F6?style=flat-square) | `/api/predict` | Direct GNN inference on an arbitrary grid state |
| ![POST](https://img.shields.io/badge/POST-F59E0B?style=flat-square) | `/api/intervention` | Counterfactual load curtailment / redistribution |
| ![POST](https://img.shields.io/badge/POST-3B82F6?style=flat-square) | `/api/datasets/custom` | Validate a custom CSV and return a model-ready grid state |

</div>

### Example 1 · Run a cascade simulation

```bash
curl -X POST "http://localhost:8000/api/simulate" \
  -H "Content-Type: application/json" \
  -d '{"initiating_node": "T17", "demand_stress_pct": 18.0, "ambient_temp_c": 36.0}'
```

<details>
<summary><b>📤 Example response</b></summary>

<br/>

```json
{
  "grid_state": {
    "timestamp": "2026-09-07T11:42:54.320248",
    "grid_id": "india_national_grid",
    "nodes": [...],
    "edges": [...],
    "overall_health_pct": 10.9
  },
  "prediction": {
    "node_risk": {"T17": 0.99, "F8": 0.42, "T21": 0.38, "S4": 0.25},
    "root_cause_ranking": [
      {
        "node_id": "T17",
        "root_cause_score": 0.977,
        "explained_by_upstream": 0.0,
        "explained_by": [],
        "failure_mode": "Primary Thermal Overload & Dielectric Breakdown (95.6% load, 80.7°C)"
      }
    ],
    "confidence_interval": {"lower": 93.0, "upper": 100.0},
    "cascade_path": [
      {"node_id": "T17", "sequence": 1, "risk_at_step": 0.99, "time_offset_hours": 0.0},
      {"node_id": "F8",  "sequence": 2, "risk_at_step": 0.42, "time_offset_hours": 0.4}
    ],
    "cascade_risk_pct": 99.0,
    "physics_sanity_checks": {
      "power_balance_ok": true,
      "voltage_constraints_ok": true,
      "thermal_constraints_ok": false,
      "powerflow_converged": true
    }
  }
}
```

</details>

### Example 2 · Test an intervention

```bash
curl -X POST "http://localhost:8000/api/intervention" \
  -H "Content-Type: application/json" \
  -d '{"initiating_node": "T17", "load_shed_pct": 12.0}'
```

### Example 3 · Bring your own data

Open **Custom Data** at `http://localhost:3000/custom-data` and upload a CSV. The page previews the mapped fields and can run the existing risk model on your data.

<div align="center">

| Required | Optional |
|:---|:---|
| `load_pct` (or `load`) | `id`, `temperature_c`, `capacity_mva` |
| `voltage_pu` **or** `voltage_kv` | `type`, `region`, `state`, `lat`, `lon` |

</div>

```csv
id,load_pct,voltage_pu,temperature_c,capacity_mva
TX-01,82,0.96,65,120
TX-02,45,1.01,40,80
```

<br/>

## ✦ Project Structure

```text
GRIDSENSE/
│
├── backend/                  # FastAPI app, GNN inference, root cause, interventions
├── frontend/                 # Next.js + Three.js 3D digital twin and dashboard
├── scripts/                  # Training and utility scripts (train.py)
│
├── src_india_assets.py       # India grid asset generation
├── schema.json               # Data schema
├── custom-grid-demo.csv      # Sample CSV for the Custom Data page
├── gridsense_single_file.html# Standalone single-file demo
│
├── requirements.txt          # Python dependencies
├── package.json              # Frontend dependencies
├── run_project.sh            # Launch script (Linux / macOS)
├── start_gridsense.bat       # Launch script (Windows CMD)
├── start_gridsense.ps1       # Launch script (PowerShell)
└── README.md
```

<br/>

## ✦ Testing

Run the backend integration test suite:

```bash
python -m pytest tests/test_api_endpoints.py -v
```

<br/>

## ✦ Roadmap

```mermaid
timeline
    title GridSense Roadmap
    section Current
        Core : 3-layer GAT multi-task model : Temporal root-cause ranking : Split-conformal uncertainty
        Platform : FastAPI backend : 3D digital twin : Custom CSV upload
    section Next
        Realism : Live SCADA streaming : Deeper AC power-flow validation
        Optimization : Smarter redispatch search : Multi-objective intervention ranking
    section Later
        Scale : Containerized deployment : Real-time alerting
        Integration : Utility control-room integration
```

<br/>

## ✦ Contributing

Ideas, issues and pull requests are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-idea`
3. Commit your changes and push the branch
4. Open a pull request

<br/>

## ✦ License

Released under the **MIT License**.

<br/>

## ✦ Author

<div align="center">

**Lakshya**

[![GitHub](https://img.shields.io/badge/GitHub-Lakshya0023-181717?style=for-the-badge&logo=github)](https://github.com/Lakshya0023)

</div>

<br/>

<div align="center">

```text
PREDICT  →  EXPLAIN  →  SIMULATE  →  TEST  →  PREVENT
```

### Seeing the blackout before it happens

**Built with Python · PyTorch · FastAPI · Next.js · Three.js**

<br/>

[Source Code](https://github.com/Lakshya0023/GRIDSENSE) &nbsp;·&nbsp; [Report an Issue](https://github.com/Lakshya0023/GRIDSENSE/issues)

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,12,20&height=120&section=footer" alt="footer" width="100%"/>

</div>
