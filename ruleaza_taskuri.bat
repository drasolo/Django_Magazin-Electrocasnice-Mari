@echo off
rem Porneste taskurile programate (cursul 9): "Buna ziua" la fiecare 2 secunde. Ctrl+C opreste.
cd /d "%~dp0"
".venv\Scripts\python.exe" ruleaza_taskuri.py
pause
