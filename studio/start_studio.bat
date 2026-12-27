@echo off
title TV Optimizer Studio
echo ==========================================
echo    Starting TV Optimizer Studio v2.2...
echo ==========================================
cd /d "%~dp0"
python server.py
if errorlevel 1 (
    echo.
    echo [ERROR] Python 3 not found. Please install Python 3 from https://www.python.org/
    pause
)
