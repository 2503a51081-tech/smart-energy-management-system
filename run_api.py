"""
REST API Server Runner
Phase 5: API Integration and Automation
AI-Assisted Smart Energy Consumption and Power Management System
"""

import sys
from core.database import init_db
from core.api import api_app

if __name__ == "__main__":
    print("=" * 65)
    print("⚡ EcoPulse AI - Smart Energy & Power Management REST API Service")
    print("=" * 65)
    print("Initializing Energy Database...")
    init_db(seed_if_empty=True)
    print("Starting REST API on http://127.0.0.1:5000 ...")
    print("Endpoints available:")
    print("  - GET  /api/v1/health")
    print("  - GET  /api/v1/facilities")
    print("  - GET  /api/v1/facilities/<id>/summary")
    print("  - GET  /api/v1/devices")
    print("  - POST /api/v1/devices/<id>/control")
    print("  - POST /api/v1/telemetry")
    print("  - GET  /api/v1/forecast/<facility_id>")
    print("  - GET  /api/v1/anomalies")
    print("  - GET  /api/v1/rules")
    print("  - POST /api/v1/rules")
    print("  - GET  /api/v1/logs")
    print("=" * 65)
    api_app.run(host="127.0.0.1", port=5000, debug=False)
