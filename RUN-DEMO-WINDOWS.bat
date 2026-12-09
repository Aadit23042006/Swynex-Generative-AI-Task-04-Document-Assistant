@echo off
cd /d %~dp0
python -m unittest discover -s tests -v
if errorlevel 1 pause & exit /b 1
python evaluate.py
if errorlevel 1 pause & exit /b 1
python app.py
