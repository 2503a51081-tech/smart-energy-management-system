# Product 37: AI-Assisted Smart Energy Consumption and Power Management System
**Enterprise Architecture, Technical Documentation & Phase Deliverables Report**

---

## 1. Executive Summary & Problem Statement

### 1.1 Problem Statement
Rapid growth in industrial and commercial energy consumption demands intelligent real-time monitoring and optimization. Modern organizations face increasing electrical tariff costs, peak-demand ratchet penalties, power quality penalties (low power factor), and stringent carbon emission reduction mandates. Organizations require integrated, automated solutions that:
1. Continuously monitor multi-facility devices and electrical parameters (Real Power $kW$, Reactive Power, Power Factor, Voltage, Current, Temperature).
2. Accurately forecast future energy demand to anticipate capacity violations and price surges.
3. Rapidly detect subtle anomalies, equipment failures, compressor short-cycling, and vampire idle leaks.
4. Recommend prescriptive energy-saving strategies with quantifiable ROI and carbon reduction.
5. Provide automated rule-based load-shedding and smart device control to eliminate peak demand charges.

### 1.2 Development Objective
Develop an end-to-end, AI-assisted energy management platform incorporating an indexed energy database, multi-parameter time-series analytics, machine learning demand forecasting, unsupervised anomaly detection, an interactive enterprise command center, and automated REST API integration.

---

## 2. System Architecture & End-to-End Pipeline

```
┌────────────────────────────────────────────────────────────────────────┐
│                        IOT / SMART METERS TIER                         │
│  [HVAC Chillers]  [Data Center CRACs]  [Ind. Motors]  [Solar Inverters]│
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ Telemetry Stream (kW, V, A, PF, °C)
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│                      INGESTION & DATABASE LAYER                        │
│  • SQLite Multi-Facility Schema with Composite Time & Device Indexes   │
│  • Facilities, Devices, Energy Telemetry, Anomalies, Forecasts, Rules  │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
         ┌──────────────────────────┴──────────────────────────┐
         ▼                                                     ▼
┌───────────────────────────────────┐ ┌───────────────────────────────────┐
│     AI & ANALYTICS ENGINE         │ │     AUTOMATION & RULE CONTROLLER  │
│ • ML Demand Forecasting (Ridge)   │ │ • Dynamic Threshold Evaluator     │
│ • Unsupervised Isolation Forest   │ │ • Automated Load Shedding         │
│ • Moving Z-Score & Physics Rules  │ │ • Eco-Mode Actuation Engine       │
│ • Prescriptive Optimization Model │ │ • Audit Trail & Carbon Savings    │
└─────────────────┬─────────────────┘ └─────────────────┬─────────────────┘
                  │                                     │
                  └──────────────────┬──────────────────┘
                                     │
                                     ▼
┌────────────────────────────────────────────────────────────────────────┐
│                   PRESENTATION & INTEGRATION LAYER                     │
│  • Streamlit Executive Command Center (Real-Time Gauges, Forecasts)   │
│  • Flask RESTful API (Microservices, ERP & SCADA integration)         │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Development Phases & Deliverables

### Phase 1: Requirement Analysis
- **Functional Requirements:**
  - Multi-facility data isolation (HQ Campus, Cloud Data Center, Precision Manufacturing, Logistics Depot).
  - High-frequency telemetry acquisition: Real Power ($kW$), Voltage ($V$), Current ($A$), Power Factor ($PF$), Energy ($kWh$), Ambient Temperature ($°C$).
  - Time-of-Use (ToU) tiered tariff calculation (Peak vs Off-Peak hours).
  - Greenhouse gas emission tracking ($0.82\ kg\ CO_2/kWh$).
  - Dual-mode anomaly detection: sudden spikes vs subtle multivariate degradation.
  - Machine learning load forecasting with 95% confidence intervals.
  - Automated demand response: Peak shaving, HVAC Eco-mode drift, non-critical circuit shed.
- **Non-Functional Requirements:**
  - Low latency query execution via database indexing.
  - High model interpretability with root-cause diagnostic feedback.
  - Modular, extensible software design conforming to PEP 8 standards.

---

### Phase 2: Energy Database (`core/database.py`)
- **Database Engine:** Embedded relational SQLite with foreign key enforcement and composite indexing.
- **Database Tables:**
  1. `facilities`: Facility metadata, location, contracted grid capacity ($kW$), ToU tariff rates.
  2. `devices`: Monitored assets, rated power capacity, location zones, operating status (`Online`, `Offline`, `Standby`), and Eco-Mode flags.
  3. `energy_telemetry`: High-frequency sensor readings indexed on `timestamp`, `device_id`, and `facility_id`.
  4. `anomalies`: Anomaly incident records including metric, observed vs expected values, anomaly score, severity, status, and root cause diagnosis.
  5. `forecasts`: Multi-step forward predictions with upper and lower confidence intervals.
  6. `automation_rules`: Condition definitions (`trigger_metric`, `operator`, `threshold_value`, `action_type`, `cooldown_minutes`).
  7. `automation_logs`: Execution audit trail recording action executed, target asset, and estimated $kWh$ and dollars saved.
  8. `recommendations`: AI-generated energy conservation initiatives with calculated monthly ROI.
- **Realistic Telemetry Generation:**
  - 30 days of hourly historical data across 16 commercial/industrial devices.
  - Diurnal patterns, ambient temperature thermal correlations, and injected physical failure modes (chiller short-cycling, capacitor bank degradation, overnight vampire power leaks).

---

### Phase 3: Consumption Analytics & AI Engine (`core/analytics.py`)

#### 3.1 Machine Learning Demand Forecasting
- **Algorithm:** Autoregressive Ridge Regression with Regularization.
- **Feature Engineering:**
  - Cyclical time features: $\sin(2\pi \cdot \text{hour}/24)$ and $\cos(2\pi \cdot \text{hour}/24)$.
  - Calendar indicators: `dayofweek`, `is_weekend`.
  - Autoregressive lag features: $t-1\text{ hour}$ lag, $t-24\text{ hour}$ diurnal lag.
  - Rolling trend: 6-hour moving window average.
  - Meteorological exogenous feature: Projected ambient temperature ($°C$).
- **Performance Evaluation:**
  - $R^2$ Score: **0.902+**
  - Mean Absolute Error (MAE): **~11.16 kW**
  - Root Mean Squared Error (RMSE): **~14.36 kW**
- **Confidence Intervals:** Gaussian residual error estimation generating $±1.96\sigma$ (95% confidence bounds).

#### 3.2 Unsupervised Isolation Forest Anomaly Detection
- **Algorithm:** `sklearn.ensemble.IsolationForest` trained in multi-dimensional feature space $[kW, PF, V, T]$.
- **Complementary Physics Rules:**
  - Power Factor threshold checks ($PF < 0.82 \rightarrow$ Inductive reactive surcharge alert).
  - Thermal surge overcurrent ($P > 1.25 \times P_{\text{rated}} \rightarrow$ Compressor short-cycling).
  - Undervoltage detection ($V < 380V \rightarrow$ Brownout motor thermal stress).
  - Off-hours vampire load ($P_{\text{night}} > 0.4 \times P_{\text{rated}} \rightarrow$ Inadvertent continuous run).
- **Automated Root-Cause Diagnostic Engine:** Outputs clear natural language root-cause classifications for field engineers.

#### 3.3 Prescriptive Optimization Engine
- Formulates actionable energy-saving initiatives:
  - Automated peak demand limiting & pre-cooling.
  - Automatic Power Factor Correction (APFC) tuning to avoid utility penalties.
  - Non-essential auxiliary sleep-scheduling.

---

### Phase 4: Dashboard Development (`app.py`)
- Built using **Streamlit** with enterprise UI design:
  - **Executive Command Center:** Real-time KPI scorecards, contracted demand threshold tracking, load breakdown donut chart.
  - **Device Monitoring & Remote Control:** Interactive grid of devices with voltage, current, power factor, and remote 1-click Eco-Mode toggling.
  - **AI Demand Forecasting Visualizer:** Multi-horizon forecast curve (24h to 168h) with confidence bands and capacity breach warnings.
  - **Anomaly Detection & Incident Hub:** Severity badges (`Critical`, `High`, `Medium`), incident acknowledge and resolve workflow.
  - **AI Prescriptive Optimization Center:** Detailed initiative cards with calculated monthly dollar savings and payback period.
  - **Smart Automation Rules:** Configurable rule builder, rule toggle switches, and verifiable energy savings audit log.
  - **REST API Explorer & IoT Simulator:** Interactive sensor packet injection tool and API documentation.
  - **Phase Deliverables Documentation:** In-app interactive breakdown of Phases 1 to 6.

---

### Phase 5: API Integration & Automation (`core/api.py` & `core/automation.py`)
- **Production RESTful Endpoints:**
  - `GET /api/v1/health`: System health and status check.
  - `GET /api/v1/facilities`: List all facilities.
  - `GET /api/v1/facilities/<id>/summary`: Real-time KPIs, peak demand, energy cost, and carbon emissions.
  - `GET /api/v1/devices`: Monitored device inventory.
  - `POST /api/v1/devices/<id>/control`: Update operational state or toggle Eco-mode.
  - `POST /api/v1/telemetry`: Ingest IoT meter packets with instantaneous rule evaluation.
  - `GET /api/v1/forecast/<facility_id>`: Machine learning load predictions.
  - `GET /api/v1/anomalies`: Anomaly incidents log.
  - `GET /api/v1/rules` & `POST /api/v1/rules`: Manage automation rules.
  - `GET /api/v1/logs`: Audit trail of automated actions and energy savings.
- **Automation Rule Engine:**
  - Enforces configurable cooldown timers to prevent flapping.
  - Executes automated load shedding (`SET_ECO_MODE`, `SHED_LOAD`, `POWER_OFF`, `ALERT_ONLY`).
  - Automatically calculates and logs verifiable $kWh$ and dollar savings per intervention.

---

### Phase 6: Testing & Deployment (`tests/test_energy_system.py`)
- **Automated Test Suite:**
  - Database schema integrity and multi-facility device queries.
  - Telemetry insertion and time-series retrieval.
  - KPI aggregations, Time-of-Use costs, and carbon calculations.
  - Machine learning demand forecast training, feature engineering, and $R^2$ validation.
  - Multi-dimensional Isolation Forest anomaly detection.
  - Automation rule condition evaluation and load-shedding execution.
  - Flask REST API endpoints and telemetry ingestion.
- **Test Result:**
  ```
  Ran 7 tests in 1.929s
  OK (100% Pass Rate)
  ```

---

## 4. How to Run the Platform

### Running the Streamlit Web Application:
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

### Running the Standalone REST API Microservice:
```bash
python run_api.py
```
API server will start on `http://127.0.0.1:5000`.

### Executing the Automated Test Suite:
```bash
python -m unittest tests/test_energy_system.py
```

---
*Product 37: AI-Assisted Smart Energy Consumption and Power Management System*
