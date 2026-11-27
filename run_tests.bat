@echo off
title EcoPulse AI - Test Suite Runner
color 0E
echo Running all 7 automated unit and integration tests...
python -m unittest tests/test_energy_system.py
pause
