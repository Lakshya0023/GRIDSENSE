<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:05080d,55:0b2530,100:06b6d4&height=270&section=header&text=GridSense&fontSize=90&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Stop%20the%20cascade%20before%20it%20starts.&descAlignY=60&descSize=22" alt="GridSense banner" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=2600&pause=900&color=06B6D4&center=true&vCenter=true&width=920&lines=Predict+which+grid+asset+fails+first;Separate+the+root+cause+from+the+symptoms;Trace+the+cascade+hour+by+hour;Test+load+shedding+before+touching+the+grid;Cut+blackout+risk+from+86%25+to+18%25" alt="What GridSense does"/>

<br/>

**An AI decision-support platform for power-grid operators. A Graph Attention Network reads the grid as a graph, predicts which asset will fail first and how long you have, separates the true root cause from the dozens of alarms it triggers, and tests interventions on a 3D digital twin before anyone touches the real network.**

<br/>

<a href="https://gridsense-ochre.vercel.app"><img src="https://img.shields.io/badge/▶_Live_demo-gridsense--ochre.vercel.app-06B6D4?style=for-the-badge" alt="Live demo"/></a>
&nbsp;
<a href="https://gridsense-api-4n4m.onrender.com/docs"><img src="https://img.shields.io/badge/⚡_API_docs-Swagger-0B2530?style=for-the-badge" alt="Swagger API docs"/></a>

<br/><br/>

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-GAT-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![pandapower](https://img.shields.io/badge/pandapower-AC_power_flow-0B2530?style=for-the-badge)](https://www.pandapower.org/)
[![Next.js](https://img.shields.io/badge/Next.js-16.3-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](https://nextjs.org/)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![Three.js](https://img.shields.io/badge/Three.js-3D_twin-000000?style=for-the-badge&logo=threedotjs&logoColor=white)](https://threejs.org/)
[![MQTT](https://img.shields.io/badge/MQTT-Live_telemetry-660066?style=for-the-badge&logo=mqtt&logoColor=white)](https://mqtt.org/)

<br/>

[![ROC-AUC](https://img.shields.io/badge/ROC--AUC-0.9887-06B6D4?style=flat-square)](#-the-model)
[![F1](https://img.shields.io/badge/F1-0.8392-06B6D4?style=flat-square)](#-the-model)
[![Recall](https://img.shields.io/badge/Recall-85.9%25-06B6D4?style=flat-square)](#-the-model)
[![Uncertainty](https://img.shields.io/badge/Uncertainty-90%25_split--conformal-0B2530?style=flat-square)](#-how-it-works)
[![Physics](https://img.shields.io/badge/Physics-Kirchhoff_·_thermal_·_voltage-0B2530?style=flat-square)](#-how-it-works)
[![Tests](https://img.shields.io/badge/pytest-33_tests-16A34A?style=flat-square&logo=pytest&logoColor=white)](#-testing)
[![Deploy](https://img.shields.io/badge/Deploy-Vercel_+_Render-000000?style=flat-square&logo=vercel&logoColor=white)](#-deployment)

<br/>

<a href="#-the-problem">Problem</a> &nbsp;·&nbsp;
<a href="#-watch-a-cascade-get-stopped">Demo</a> &nbsp;·&nbsp;
<a href="#-screenshots">Screenshots</a> &nbsp;·&nbsp;
<a href="#-features">Features</a> &nbsp;·&nbsp;
<a href="#-how-it-works">How it works</a> &nbsp;·&nbsp;
<a href="#-the-model">Model</a> &nbsp;·&nbsp;
<a href="#-architecture">Architecture</a> &nbsp;·&nbsp;
<a href="#-quick-start">Quick start</a> &nbsp;·&nbsp;
<a href="#-api-reference">API</a>

<br/><br/>

<a href="https://gridsense-ochre.vercel.app/map-explorer"><img src="docs/screenshots/map-explorer.png" alt="GridSense Map Explorer: live GIS map of the Maharashtra grid with a predicted cascade path, live alerts, and root cause vs. symptom panel" width="100%"/></a>

<sub>The Map Explorer on the live site. G1 is flagged as the <b>true root cause</b> (98%), the cascade path G1 → S6 → S5 → S4 → S3 is drawn on the map, and downstream assets are labelled as symptoms.</sub>

</div>

<br/>

## ✦ At a glance

<div align="center">

| 🗺️ **22,753** | 🔌 **23,337** | 🌪️ **5,000** | 🎯 **0.9887** | 🧠 **6** | 🔗 **32** | ✅ **33** |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Grid assets mapped across India | Transmission lines, 33 kV to 765 kV | Simulated cascade scenarios | ROC-AUC on held-out scenarios | Trained models (1 GNN + 5 maintenance) | API endpoints | Backend tests |

</div>

<br/>

## ✦ The problem

When one transformer overloads, the load it drops lands on its neighbours. They overload too, and within minutes a single fault can become a regional blackout.

The hard part is not seeing that something is wrong. During a cascade, **dozens of assets alarm at once, but only one or two of them started it.** An operator has minutes to find the cause in a wall of red, decide what to shed, and act. Shed the wrong load and you lose customers for nothing. Wait too long and you lose the region.

**GridSense answers the four questions an operator actually has:**

<div align="center">

| ❓ Operator asks | 🧠 GridSense answers with |
|:---|:---|
| *Which asset is going to fail, and how soon?* | Failure probability and **time-to-critical** for every node, with a 90% confidence interval |
| *Is this alarm the cause, or a symptom?* | A **root-cause ranking** that shows how much of each failure is explained by something upstream |
| *What happens next if I do nothing?* | The **cascade path**, step by step, with the hour each asset is expected to fall |
| *What is the smallest thing I can do to stop it?* | A **counterfactual** run of load shedding or redispatch, checked against power-flow physics |

</div>

```mermaid
flowchart LR
    T(["📡 Grid telemetry<br/>load · voltage · temp"]) --> G["🕸️ Build the graph<br/>14 node + 3 edge features"]
    G --> N["🧠 GAT model<br/>risk · time · peak load"]
    N --> R["🔍 Root cause<br/>vs. symptom"]
    R --> U["📏 Conformal<br/>90% interval"]
    U --> P["⚖️ Physics<br/>checks"]
    P --> I["🛠️ What-if<br/>interventions"]
    I --> D(["🗺️ Operator console<br/>3D twin · GIS map"])

    classDef src fill:#ecfeff,stroke:#06b6d4,color:#05080d
    classDef ml fill:#0b2530,stroke:#06b6d4,color:#fff
    classDef out fill:#06b6d4,stroke:#0e7490,color:#05080d,stroke-width:2px
    class T,G src
    class N,R,U,P,I ml
    class D out
```

<br/>

## ✦ Watch a cascade get stopped

The 3D digital twin has a six-step **Demo mode**: Healthy → Stress → Predict → Root cause → Cascade → Mitigated. These two frames are steps 5 and 6 on the live site.

<div align="center">

<table>
  <tr>
    <th width="50%">⚠️ Step 5 · Cascade</th>
    <th width="50%">✅ Step 6 · Mitigated</th>
  </tr>
  <tr>
    <td><img src="docs/screenshots/digital-twin-cascade.png" alt="3D digital twin during a cascade: G1 marked as root, S6 failing, red propagation lines"/></td>
    <td><img src="docs/screenshots/digital-twin-mitigated.png" alt="3D digital twin after the counterfactual intervention: cascade risk eliminated, 86% before, 18% after"/></td>
  </tr>
  <tr>
    <td>The GAT gives <b>G1 (Koyna Hydro)</b> a 98% failure probability with about 24 h to critical. Root-cause isolation names it the <b>true root</b> (thermal overload at 140 °C) and traces the spread to S6.</td>
    <td>The counterfactual engine curtails G1 by 12% and moves the surplus to the T14 / T19 tie-lines. <b>Cascade risk drops from 86% to 18%</b>, a 68-point reduction, before any real breaker moves.</td>
  </tr>
</table>

</div>

<br/>

## ✦ Screenshots

<div align="center">

<table>
  <tr>
    <td colspan="2"><a href="https://gridsense-ochre.vercel.app"><img src="docs/screenshots/home-hero.png" alt="GridSense homepage: Stop the cascade before it starts"/></a></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/intelligence.png" alt="Grid Intelligence page: top predicted risks ranked by failure probability"/><br/><sub><b>AI Intelligence</b>: every asset ranked by predicted failure probability</sub></td>
    <td width="50%"><img src="docs/screenshots/operations.png" alt="Operations command center: live asset queue, alert workflow and scenario library"/><br/><sub><b>Operations</b>: live asset queue, alert workflow, scenario library</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/analytics.png" alt="Analytics: grid health, system load, cascade exposure and risk radar"/><br/><sub><b>Analytics</b>: grid health, demand trajectory, risk radar</sub></td>
    <td width="50%"><img src="docs/screenshots/custom-data.png" alt="Custom data upload page for your own grid CSV"/><br/><sub><b>Custom data</b>: upload your own grid CSV and score it</sub></td>
  </tr>
</table>

<sub>All captured from the live site. Open <a href="https://gridsense-ochre.vercel.app">gridsense-ochre.vercel.app</a> to try it.</sub>

</div>

<br/>

## ✦ Features

<div align="center">

| 🧠 Predict | 🔬 Trust | 🖥️ Operate |
|:---|:---|:---|
| 3-layer multi-head Graph Attention Network | Split-conformal 90% intervals, no distribution assumptions | 3D digital twin with a six-step demo mode |
| Failure probability for every asset | Kirchhoff power-balance check (±5 MW tolerance) | Live GIS map of 22,753 assets across India |
| Time-to-critical and peak-loading heads | Voltage band 0.95–1.05 pu and thermal limit 100% | Search 20,000 Indian cities and 5,000 scenarios |
| Root cause vs. symptom ranking | AC power-flow convergence with pandapower | Alert workflow: New → Acknowledged → Assigned → Resolved |
| Step-by-step cascade path with time offsets | Per-asset feature attribution (temperature, load, neighbours, voltage) | Upload your own CSV and score it instantly |
| Counterfactual load shedding and redispatch | Clear "simulated data" banner whenever the API is offline | Exportable operator brief, light and dark themes |

</div>

<details>
<summary><b>Plus a full plant predictive-maintenance module</b></summary>
<br/>

GridSense also watches the **generators themselves**. A second pipeline listens to live plant telemetry over MQTT and runs three model families on every packet:

| Model | Algorithm | Trained on the pattern of | Predicts |
|:---|:---|:---|:---|
| **Remaining useful life** | Gradient Boosting Regressor | NASA PCoE bearing degradation | Hours until generator-brush failure |
| **Anomaly** | Isolation Forest + Random Forest | Microsoft Azure predictive maintenance | Health score, anomaly flag, failure type |
| **Fault and blackout** | XGBoost + blackout classifier | Electrical fault detection | Fault class (`LG` … `LLLG`), blackout probability |

Each fault class maps to a concrete grid impact and action:

| Fault | Sections hit | MW lost | Recommended action |
|:---:|:---:|:---:|:---|
| `NO` | 0 | 0 | No action needed |
| `LG` | 1 | 15 | Monitor phase A, check relay |
| `LL` | 2 | 40 | Isolate affected phases, reroute |
| `LLG` | 2 | 60 | Emergency isolation required |
| `LLL` | 3 | 120 | Full 3-phase fault: trip generator |
| `LLLG` | 4 | 180 | 🔴 **Blackout risk: activate backup now** |

Alerts fire at **WARNING** when remaining life drops under 24 h and **CRITICAL** under 6 h. A real response from the live API:

```json
{
  "rul_hours": 17.3,
  "health": { "health_score": 39.6, "is_anomaly": true, "failure_type": "none", "confidence": 0.7 },
  "cascade": { "fault_type": "NO", "blackout_risk": false, "blackout_proba": 0.003, "estimated_mw_loss": 0 },
  "alert_level": "WARNING",
  "summary": "Brush failure in 17.3h | Health: 39.6% | Grid: NO"
}
```

</details>

<br/>

## ✦ How it works

```mermaid
sequenceDiagram
    autonumber
    actor O as 👷 Operator
    participant UI as 🗺️ Next.js console
    participant API as ⚡ FastAPI
    participant SIM as 🌪️ Cascade simulator
    participant ML as 🧠 GAT model
    participant PH as ⚖️ Physics checks

    O->>UI: Pick an asset, demand stress, temperature
    UI->>API: POST /api/simulate
    API->>SIM: Stress the grid, iterate AC power flow
    SIM-->>API: Overloaded lines trip, step by step
    API->>ML: Graph of 14 node + 3 edge features
    ML-->>API: Risk, time-to-critical, peak load per node
    API->>API: Rank root causes, add 90% conformal interval
    API->>PH: Power balance, voltage, thermal, convergence
    PH-->>API: Pass / fail flags
    API-->>UI: Risk map, cascade path, root cause
    O->>UI: "What if I shed 12% here?"
    UI->>API: POST /api/intervention
    API-->>UI: Risk before vs. after
```

<table>
<tr><td width="60"><h3>①</h3></td><td>

**Predict.** The grid becomes a graph: every asset is a node with 14 features and every line is an edge with capacity, reactance and length. The GAT returns three numbers per node: **failure probability** in `[0, 1]`, **time-to-critical** and **peak loading** in %.

</td></tr>
<tr><td><h3>②</h3></td><td>

**Explain.** In a cascade many assets alarm together. `RootCauseAnalyzer` uses **temporal precedence** (who failed first), graph traversal and thermal/electrical signs to score each node, and reports how much of its failure is *explained by upstream nodes*. A node with 0% explained-by-upstream is an originator; the rest are symptoms.

</td></tr>
<tr><td><h3>③</h3></td><td>

**Simulate.** `CascadeSimulator` stresses the network, runs **iterative AC power flow**, trips any line above 100% loading or outside 0.88–1.15 pu, and repeats. The result is the cascade path with the risk at each step and the hour it happens.

</td></tr>
<tr><td><h3>④</h3></td><td>

**Validate.** Nothing is trusted blindly. **Split-conformal prediction** (α = 0.10) wraps each risk score in a 90% interval with a finite-sample guarantee. `PhysicsValidator` then checks power balance within ±5 MW, voltages within 0.95–1.05 pu, thermal loading under 100% and that power flow converged.

</td></tr>
<tr><td><h3>⑤</h3></td><td>

**Prevent.** `InterventionEngine` re-runs the physics with a change applied (load shedding, generation redispatch or load redistribution) and reports the risk reduction. `find_optimal_intervention` tries curtailment steps from 5% to 20% and returns the **smallest** one that cuts risk by at least 50 points and still passes the physics checks.

</td></tr>
</table>

<br/>

## ✦ The model

```mermaid
flowchart LR
    X["Node features<br/>14 per asset"] --> P["Linear 14→64<br/>+ LayerNorm"]
    E["Edge features<br/>capacity · reactance · length"] -.-> C1
    P --> C1["GAT layer 1<br/>4 heads · edge-aware"]
    C1 --> C2["GAT layer 2<br/>4 heads"]
    C2 --> C3["GAT layer 3<br/>node embeddings"]
    C3 --> H1(["🎲 Failure risk"])
    C3 --> H2(["⏱️ Time-to-critical"])
    C3 --> H3(["📈 Peak loading"])

    classDef io fill:#ecfeff,stroke:#06b6d4,color:#05080d
    classDef layer fill:#0b2530,stroke:#06b6d4,color:#fff
    classDef head fill:#06b6d4,stroke:#0e7490,color:#05080d
    class X,E io
    class P,C1,C2,C3 layer
    class H1,H2,H3 head
```

The attention layer is written from scratch in PyTorch ([`backend/ml/models/gnn.py`](backend/ml/models/gnn.py)): per-head source and destination attention, edge features added to the attention logits, softmax over each node's neighbours, ReLU and 10% dropout between layers.

### Performance

Evaluated on **200 held-out scenarios (6,872 nodes)** the model never saw during training. Source: [`backend/ml/results/metrics.json`](backend/ml/results/metrics.json).

<div align="center">

| Metric | Value | What it means for an operator |
|:---|:---:|:---|
| 🎯 **ROC-AUC** | **0.9887** | Almost always ranks a failing asset above a safe one |
| 📡 **Recall** | **0.8589** | Catches about 86 of every 100 real failures |
| 🔔 **Precision** | **0.8204** | About 82 of every 100 alerts are real |
| ⚖️ **F1** | **0.8392** | Balance of the two above |
| ⏳ **Time-to-critical MAE** | **0.1758** | Mean absolute error of the time-to-critical head |
| ✅ **Accuracy** | 0.9847 | See the note below |

</div>

> [!NOTE]
> Only **4.6%** of nodes fail in the test data, so a model that never raised an alarm would still score 95% accuracy. That is why ROC-AUC, recall and F1 are the headline numbers here, not accuracy.

<details>
<summary><b>📐 The 14 node features</b></summary>
<br/>

| # | Feature | Meaning |
|:-:|:---|:---|
| 1 | `f_load_pct` | Operating loading (%) |
| 2 | `f_temp_c` | Conductor / transformer core temperature (°C) |
| 3 | `f_voltage_pu_proxy` | Per-unit voltage |
| 4 | `f_capacity_mva` | Rated capacity (MVA) |
| 5 | `f_age_years` | Asset age (years) |
| 6 | `f_demand_mw` | Real power demand (MW) |
| 7 | `f_gen_mw` | Generation dispatch (MW) |
| 8 | `f_degree` | Number of connected lines |
| 9 | `f_ambient_c` | Ambient air temperature (°C) |
| 10 | `f_headroom_pct` | Remaining capacity headroom (%) |
| 11 | `f_stress_multiplier` | External demand stress |
| 12 | `f_load_multiplier` | Grid load factor |
| 13 | `f_weather_factor` | Weather severity |
| 14 | `f_hops_from_initiator` | Distance in hops from the initiating stress |

</details>

<details>
<summary><b>🗂️ The datasets (row counts)</b></summary>
<br/>

**Grid and cascade data** in [`backend/ml/datasets/`](backend/ml/datasets/):

| File | Rows | Contents |
|:---|---:|:---|
| `india_national_nodes.csv` | 22,753 | Grid assets with real coordinates |
| `india_national_edges.csv` | 23,337 | Lines at 765, 400, 220, 132 and 33 kV |
| `india_cities_20000.csv` | 20,000 | Searchable Indian cities |
| `scenarios.csv` | 5,000 | Heatwaves, line outages, transformer overloads, cascade emergencies |
| `node_samples.csv` | 158,923 | Node training samples across the 5,000 scenarios |
| `edges.csv` | 168,757 | Scenario subgraph edges |
| `cascade_steps.csv` | 351,834 | Step-by-step cascade progressions |
| `synthetic_telemetry_5min.csv` | 120,000 | 5-minute operational telemetry |

**Maintenance data** in [`backend/ml/datasets/maintenance/`](backend/ml/datasets/maintenance/):

| File | Rows | Used for |
|:---|---:|:---|
| `nasa_bearing_rul.csv` | 13,206 | Remaining useful life |
| `azure_predictive.csv` | 18,000 | Anomaly and failure type |
| `electrical_fault.csv` | 15,000 | Fault class and blackout risk |
| `uci_power_plant.csv` | 10,000 | Plant output baseline |

</details>

<br/>

## ✦ Architecture

```mermaid
flowchart TB
    subgraph Browser["🌐 Browser"]
        UI["Next.js 16 · React 19 · Tailwind v4<br/>three.js twin · Leaflet GIS · Chart.js · Zustand"]
    end

    subgraph Vercel["▲ Vercel"]
        RW["next.config.ts rewrite<br/>/api/* → BACKEND_URL"]
    end

    subgraph Render["⚙️ Render (Docker)"]
        API["FastAPI · Pydantic v2"]
        GNN["🧠 GAT inference"]
        RC["🔍 Root cause · 📏 conformal<br/>💡 attribution"]
        SIM["🌪️ Cascade sim · 🛠️ interventions<br/>⚖️ physics (pandapower)"]
        PDM["🏭 Maintenance engine<br/>RUL · anomaly · fault"]
    end

    MQ[("📡 MQTT broker<br/>powerplant/#")]

    UI --> RW --> API
    API --> GNN --> RC
    API --> SIM
    API --> PDM
    MQ -.-> PDM

    classDef cyan fill:#06b6d4,stroke:#0e7490,color:#05080d
    classDef dark fill:#0b2530,stroke:#06b6d4,color:#fff
    class API cyan
    class UI,RW,GNN,RC,SIM,PDM,MQ dark
    style Browser fill:#f0fdff,stroke:#06b6d4,color:#05080d
    style Vercel fill:#f0fdff,stroke:#06b6d4,color:#05080d
    style Render fill:#f0fdff,stroke:#06b6d4,color:#05080d
```

The browser only ever talks to one origin: Vercel rewrites `/api/*` to the FastAPI service, so there is no CORS setup in production. If the API is asleep or unreachable, the UI falls back to clearly labelled demo data instead of breaking.

<div align="center">

| Layer | Technology | Responsibility |
|:---|:---|:---|
| 🎨 **UI** | Next.js 16.3, React 19, Tailwind CSS v4, Framer Motion, Lucide | 13 pages, mega-menu navigation, light and dark themes |
| 🗺️ **Visuals** | three.js / React Three Fiber, Leaflet, d3-geo, Chart.js | 3D twin, GIS map, India outline, charts |
| 🔌 **API** | FastAPI, Pydantic v2, Uvicorn | 32 endpoints, validation, Swagger at `/docs` |
| 🧠 **ML** | PyTorch for training, NumPy for serving, scikit-learn, XGBoost | Risk, time-to-critical, maintenance models |
| ⚖️ **Physics** | pandapower | AC power flow, cascade tripping, feasibility checks |
| 📡 **Streaming** | paho-mqtt (server), mqtt.js (browser) | Live plant telemetry |
| ☁️ **Hosting** | Vercel (frontend), Render free plan via Docker (API) | Auto-deploy from `main` |

</div>

<br/>

## ✦ Quick start

**Prerequisites:** Python 3.11 and Node.js 20+.

```bash
# 1. Clone
git clone https://github.com/Lakshya0023/GRIDSENSE.git
cd GRIDSENSE

# 2. Backend
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload

# 3. Frontend (in a second terminal)
cd frontend && npm ci
npm run dev -- --port 3000                          # → http://localhost:3000
```

> [!TIP]
> One command does both: `./run_project.sh` on macOS / Linux, `start_gridsense.bat` or `start_gridsense.ps1` on Windows.

The trained model is already in the repo, so you do not need to train anything. It is trained in PyTorch (`gridsense_gnn.pt`) and served in plain NumPy (`gridsense_gnn.npz`), so the API runs without PyTorch. To retrain, run `python scripts/train.py`, then `python scripts/export_gnn_numpy.py` to refresh the NumPy weights.

### Where to go first

<div align="center">

| Page | URL | What you'll see |
|:---|:---|:---|
| 🗺️ **Map Explorer** | `/map-explorer` | Live GIS map, alerts, root cause vs. symptom |
| 🧊 **3D twin** | `/dashboard` | What-if simulator and the six-step demo |
| 🧠 **AI Intelligence** | `/intelligence` | Assets ranked by predicted risk |
| 🚨 **Operations** | `/operations` | Live asset queue and alert workflow |
| 📊 **Analytics** | `/analytics` | Grid health and demand trends |
| 📁 **Custom data** | `/custom-data` | Upload and score your own grid |
| ⚡ **API docs** | `localhost:8000/docs` | Swagger for every endpoint |

</div>

### Environment variables

All optional. GridSense runs with none of them set.

| Variable | Where | Default | Purpose |
|:---|:---|:---|:---|
| `BACKEND_URL` | Frontend build | `http://127.0.0.1:8000` locally, the Render API on Vercel | Target of the `/api/*` proxy |
| `MQTT_ENABLED` | Backend | `1` | Set to `0` to keep the API fully offline |
| `MQTT_BROKER` | Backend | `broker.hivemq.com` | Broker for plant telemetry |
| `MQTT_PORT` | Backend | `1883` | Broker port |

To stream plant telemetry into the maintenance module locally, run `python scripts/mqtt_publisher.py`.

<br/>

## ✦ Deployment

<div align="center">

| Part | Host | How |
|:---|:---|:---|
| **API** | Render (free) | New → Blueprint → this repo. [`render.yaml`](render.yaml) builds the [`Dockerfile`](Dockerfile) (no PyTorch at runtime: about 200 MB idle, 280 MB under load) and health-checks `/api/health`. Hugging Face Spaces, Railway and Fly.io also work. |
| **Frontend** | Vercel | Import the repo with `frontend/` as the root. Set `BACKEND_URL` to your API, then redeploy: the proxy target is read at build time. |

</div>

> [!NOTE]
> Render's free plan sleeps after 15 minutes without traffic. The first request after that takes about a minute; until it wakes, the site shows the *"Backend unreachable — displaying mock demo data"* banner.

<br/>

## ✦ API reference

Full interactive docs: **[`/docs`](https://gridsense-api-4n4m.onrender.com/docs)**. Aliases are listed after the main path.

<details open>
<summary><b>🧠 Simulation and prediction</b></summary>
<br/>

| Method | Endpoint | Purpose |
|:---|:---|:---|
| `POST` | `/api/simulate` · `/api/predict/cascade` | Stress the grid, run the GAT, rank root causes, trace the cascade |
| `POST` | `/api/predict` · `/api/predict/risk` | GAT inference on any grid state you send |
| `POST` | `/api/intervention` · `/api/intervene` · `/api/what-if` | Counterfactual load shedding or redistribution |
| `GET` | `/api/model/info` · `/api/model/metrics` | Architecture and test metrics |
| `GET` | `/api/health` | API status, model loaded, conformal level |

</details>

<details>
<summary><b>🗺️ Grid, scenarios and cities</b></summary>
<br/>

| Method | Endpoint | Purpose |
|:---|:---|:---|
| `GET` | `/api/grid/topology` · `/api/grid` | Full healthy grid state |
| `GET` | `/api/grid/nodes` · `/api/grid/edges` | All assets / all lines |
| `GET` | `/api/grid/node/{node_id}` | One asset and its connected lines |
| `GET` | `/api/live/grid` | One polling payload for map, alerts and inspector (GNN-blended risk) |
| `GET` | `/api/scenarios` · `/api/scenarios/{id}` | The 5,000 cascade scenarios |
| `GET` | `/api/assessments/{scenario_id}` | Condition assessment for a scenario |
| `GET` | `/api/cities?q=` | Search 20,000 Indian cities |
| `GET` | `/api/cities/{city_id}/grid-context` | Nearest grid assets to a city |
| `GET` | `/api/india/real-substations` | Verified real substations |
| `GET` | `/api/realtime/transformers` | Simulated control-room transformer feed, refreshed every 2 s |
| `POST` | `/api/datasets/custom` | Validate a CSV (≤ 5 MB, ≤ 5,000 rows) into a grid state |
| `PUT` | `/api/admin/grid/nodes/{node_id}` | Admin override of one asset's telemetry |

</details>

<details>
<summary><b>🚨 Alerts</b></summary>
<br/>

| Method | Endpoint | Purpose |
|:---|:---|:---|
| `POST` | `/api/alerts/sync` | Open alerts for every at-risk asset |
| `GET` | `/api/alerts` | List alerts (`?include_resolved=false` to hide resolved) |
| `POST` | `/api/alerts/{asset_id}/transition` | Move to `New`, `Acknowledged`, `Assigned` or `Resolved` |

</details>

<details>
<summary><b>🏭 Predictive maintenance (<code>/api/pdm</code>)</b></summary>
<br/>

| Method | Endpoint | Purpose |
|:---|:---|:---|
| `GET` | `/api/pdm/status` · `/api/pdm/health` | Models loaded, MQTT connected, message count |
| `GET` | `/api/pdm/live` · `/api/pdm/history` | Latest packet / last N readings |
| `GET` | `/api/pdm/predictions` · `/api/pdm/alerts` · `/api/pdm/cascade` | Recent model outputs, alerts, fault events |
| `GET` | `/api/pdm/rul` | Remaining useful life from vibration, temperature, resistance |
| `GET` | `/api/pdm/anomaly` | Health score and failure type |
| `GET` | `/api/pdm/simulate` | Run all three model families on any sensor vector |

</details>

### Example: run a cascade

```bash
curl -X POST http://localhost:8000/api/simulate \
  -H "Content-Type: application/json" \
  -d '{"initiating_node": "T17", "demand_stress_pct": 18, "ambient_temp_c": 36}'
```

<details>
<summary><b>📤 Response (trimmed)</b></summary>
<br/>

```json
{
  "prediction": {
    "node_risk": { "T17": 0.99, "F8": 0.42, "T21": 0.38, "S4": 0.25 },
    "root_cause_ranking": [
      {
        "node_id": "T17",
        "root_cause_score": 0.977,
        "explained_by_upstream": 0.0,
        "failure_mode": "Primary Thermal Overload & Dielectric Breakdown (95.6% load, 80.7°C)"
      }
    ],
    "confidence_interval": { "lower": 93.0, "upper": 100.0 },
    "cascade_path": [
      { "node_id": "T17", "sequence": 1, "risk_at_step": 0.99, "time_offset_hours": 0.0 },
      { "node_id": "F8",  "sequence": 2, "risk_at_step": 0.42, "time_offset_hours": 0.4 }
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

### Example: test an intervention

```bash
curl -X POST http://localhost:8000/api/intervention \
  -H "Content-Type: application/json" \
  -d '{"initiating_node": "T17", "load_shed_pct": 12}'
```

### Example: bring your own grid

Upload a CSV on `/custom-data`, or try [`custom-grid-demo.csv`](custom-grid-demo.csv):

```csv
id,type,region,state,lat,lon,load_pct,voltage_pu,temperature_c,capacity_mva
DEL-SUB-01,substation,NR,Delhi,28.6139,77.2090,68.4,0.982,54.0,320
DEL-TX-01,transformer,NR,Delhi,28.6240,77.2150,91.8,0.948,79.0,160
```

**Required:** `load_pct` (or `load`) and `voltage_pu` (or `voltage_kv`). Add `lat` and `lon` to place assets on the map; everything else is optional.

<br/>

## ✦ Project structure

```text
GRIDSENSE/
├── backend/
│   ├── main.py                 # Entry point: uvicorn backend.main:app
│   ├── api/
│   │   ├── main.py             # Grid, simulation, alerts and model routes
│   │   ├── maintenance.py      # /api/pdm router + MQTT listener
│   │   └── schemas.py          # Pydantic request and response models
│   ├── ml/
│   │   ├── models/gnn.py       # Hand-written multi-head GAT
│   │   ├── training/train.py   # Training loop
│   │   ├── inference/          # Load checkpoint, normalize, predict
│   │   ├── causal/             # Root cause vs. symptom
│   │   ├── uncertainty/        # Split-conformal intervals
│   │   ├── physics/            # Kirchhoff, voltage and thermal checks
│   │   ├── explainability/     # Per-asset feature attribution
│   │   ├── maintenance/        # RUL, anomaly and fault engine
│   │   ├── datasets/           # India grid, scenarios, maintenance CSVs
│   │   ├── trained_models/     # gridsense_gnn.pt + 10 maintenance .pkl files
│   │   └── results/            # metrics.json
│   ├── simulation/             # pandapower loader, cascade sim, interventions
│   └── tests/                  # 31 pytest tests
├── frontend/
│   └── src/
│       ├── app/                # 13 routes: map-explorer, dashboard, intelligence, ...
│       ├── components/         # grid/ (3D), dashboard/, maintenance/, home/, motion/
│       ├── lib/                # API client, mock fallback, CSV parsing, geo
│       └── store/              # Zustand grid store
├── scripts/                    # train.py, mqtt_publisher.py, data generators
├── docs/screenshots/           # Images used in this README
├── Dockerfile · render.yaml    # API deployment
└── run_project.sh · start_gridsense.bat · start_gridsense.ps1
```

<br/>

## ✦ Testing

```bash
MQTT_ENABLED=0 python -m pytest backend/tests -v    # 33 tests, fully offline
cd frontend && npm run lint && npm run build         # frontend checks
```

<div align="center">

| Suite | Tests | Covers |
|:---|:---:|:---|
| `test_api_endpoints.py` · `test_api.py` | 15 | Health, grid, scenarios, simulate, predict, intervention, custom CSV, model info |
| `test_maintenance.py` | 7 | Model loading, RUL, anomaly, full prediction, no route shadowing |
| `test_india_grid.py` | 4 | National grid loader, verified substations, India cascade and what-if |
| `test_model.py` | 4 | GAT forward pass, risk predictor, NumPy output matches PyTorch |
| `test_simulation.py` | 2 | IEEE 24-bus loader and cascade simulator |
| `test_causal.py` | 1 | Root-cause ranking |

</div>

<br/>

## ✦ Limitations and responsible use

GridSense is a **decision-support** prototype, not a control system.

- **The data is simulated.** Scenarios and telemetry are generated from realistic patterns, not taken from a live utility SCADA feed.
- **A human approves every action.** GridSense recommends; it never operates a breaker. The Operations page says so on screen.
- **Time-to-critical is learned from simulated cascades.** Treat it as a relative urgency signal until it is calibrated against real outage records.
- **Conformal coverage holds only** when new data looks like the calibration data. A grid very different from the training set needs recalibration.

<br/>

## ✦ Roadmap

- [x] Hand-written multi-task GAT with three prediction heads
- [x] Root cause vs. symptom ranking
- [x] Split-conformal 90% intervals and physics validation
- [x] Counterfactual interventions with optimal-action search
- [x] 3D digital twin, GIS map and six-step demo mode
- [x] Plant predictive maintenance over MQTT
- [x] Custom CSV upload
- [x] Docker deployment on Render + Vercel
- [ ] Live SCADA / IEC 61850 ingestion
- [ ] Multi-objective intervention ranking (cost vs. customers lost)
- [ ] Calibrate time-to-critical to real hours
- [ ] Push alerts (email, SMS) for Critical assets
- [ ] Model card and drift monitoring

<br/>

## ✦ Contributing

Issues and pull requests are welcome.

1. Fork the repo and create a branch: `git checkout -b feature/your-idea`
2. Add or update tests in `backend/tests/` for any API, ML or simulation change
3. Run `pytest` and, for UI work, `npm run lint && npm run build`
4. Open a pull request with screenshots for any visual change

<br/>

## ✦ License

Released under the **MIT License**. See [`LICENSE`](LICENSE).

<br/>

<div align="center">

```text
PREDICT  →  EXPLAIN  →  SIMULATE  →  VALIDATE  →  PREVENT
```

**Built by [Lakshya Gupta](https://github.com/Lakshya0023)**

[Live demo](https://gridsense-ochre.vercel.app) &nbsp;·&nbsp; [API docs](https://gridsense-api-4n4m.onrender.com/docs) &nbsp;·&nbsp; [Report an issue](https://github.com/Lakshya0023/GRIDSENSE/issues)

If GridSense helped you, consider giving it a ⭐

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:06b6d4,45:0b2530,100:05080d&height=120&section=footer" alt="" width="100%"/>

</div>
