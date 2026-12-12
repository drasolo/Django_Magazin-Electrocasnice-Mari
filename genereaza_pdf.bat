@echo off
rem Genereaza temp.pdf din template-ul magazin/template.html (cursul 10) si il deschide.
cd /d "%~dp0"
".venv\Scripts\python.exe" genereaza_pdf.py
if exist temp.pdf start "" temp.pdf
pause
