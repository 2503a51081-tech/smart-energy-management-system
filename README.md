# EcoPulse AI: Smart Energy Consumption and Power Management System
**Product 37: AI-Assisted Smart Energy Consumption and Power Management System**

An enterprise-grade, AI-driven energy monitoring, forecasting, anomaly detection, and automated power management platform developed in accordance with all 6 development phases:

- **Phase 1: Requirement Analysis**
- **Phase 2: Energy Database**
- **Phase 3: Consumption Analytics & AI Modeling**
- **Phase 4: Dashboard Development**
- **Phase 5: API Integration and Automation**
- **Phase 6: Testing and Deployment**

---

## 🚀 Quick Start Guide

### 1. Launch the Streamlit Web Dashboard:
```bash
streamlit run app.py
```
Open `http://localhost:8501` in your browser.

### 2. Run the Automated Unit Test Suite:
```bash
python -m unittest tests/test_energy_system.py
```

### 3. Run the Standalone REST API Service:
```bash
python run_api.py
```
Service runs on `http://127.0.0.1:5000`.

---

## 📁 Project Structure

```
product/
├── core/
│   ├── __init__.py
│   ├── database.py              # Phase 2: Schema, SQLite DB, Telemetry Generator
│   ├── analytics.py             # Phase 3: ML Forecast (Ridge), Isolation Forest, Optimizer
│   ├── automation.py            # Phase 5: Rule Engine, Load Shedding, Audit Logger
│   └── api.py                   # Phase 5: Flask REST API Endpoints
├── tests/
│   ├── __init__.py
│   └── test_energy_system.py    # Phase 6: Automated Test Suite (7/7 Passing)
├── app.py                       # Phase 4: Professional Streamlit Web Dashboard
├── run_api.py                   # Standalone REST API server entrypoint
├── smart_energy.db              # SQLite Database with 30-day realistic IoT telemetry
├── PROJECT_DOCUMENTATION.md     # Comprehensive Phase Deliverables Report
└── README.md                    # Project README
```

---

## ⚡ Key Highlights & Capabilities

- **AI Demand Forecasting:** Autoregressive Ridge model with cyclical hour features, 1h & 24h lags, and temperature correlation ($R^2 > 0.90$) with 95% confidence bands.
- **Multi-Dimensional Anomaly Detection:** Scikit-learn `IsolationForest` detecting compressor surges, power factor drops ($PF < 0.82$), voltage sags, and off-hours vampire leaks with natural language root-cause diagnosis.
- **Smart Automation & Automated Load Shedding:** Evaluates configurable conditions in real-time, sheds non-essential loads, activates Eco-Modes, and logs verified kWh and dollar savings.
- **Interactive REST API & IoT Simulator:** Ingests live telemetry packets, triggers immediate rule evaluations, and integrates with external BMS / SCADA networks.
- **Executive UI:** Real-time gauges, time-series power profiles with contracted threshold alarms, device remote control, and ESG carbon emission trackers.
