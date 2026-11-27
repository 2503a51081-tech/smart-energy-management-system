@echo off
title EcoPulse AI - Smart Energy Consumption & Power Management System
color 0B
cls
echo ===============================================================================
echo                ECOPULSE AI - SMART ENERGY MANAGEMENT SYSTEM
echo            Product 37: AI-Assisted Smart Energy & Power Management
echo ===============================================================================
echo.
echo [1/3] Verifying Python environment...
python --version
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH! Please install Python.
    pause
    exit /b
)

echo.
echo [2/3] Checking dependencies & database initialization...
python -c "from core.database import init_db; init_db(); print('Energy Database initialized successfully.')"

echo.
echo [3/3] Launching Streamlit Web Dashboard on http://localhost:8501 ...
echo ===============================================================================
echo The dashboard will open automatically in your default browser.
echo Press Ctrl+C in this window anytime to stop the server.
echo ===============================================================================
echo.
streamlit run app.py --server.headless false

pause
