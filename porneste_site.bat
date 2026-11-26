@echo off
rem Porneste site-ul la http://127.0.0.1:8000/magazin/ si il deschide in browser.
rem Fereastra ramane deschisa: aici apar accesarile (Lab 1). Ctrl+C opreste serverul.
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (echo Lipseste .venv. Vezi README.md. & pause & exit /b 1)
start "" cmd /c "timeout /t 3 >nul & start http://127.0.0.1:8000/magazin/"
".venv\Scripts\python.exe" manage.py runserver
pause
