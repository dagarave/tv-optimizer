@echo off
title TV Optimizer Studio v3.4.2
cd /d "%~dp0"

echo ==================================================
echo   Iniciando TV Optimizer Studio v3.4.2 (Blindado)
echo ==================================================

REM Comprobar si el puerto 8765 ya esta ocupado por una instancia anterior
netstat -ano | findstr ":8765 " | findstr "LISTENING" >nul 2>&1
if %errorlevel%==0 (
    echo [AVISO] Ya hay un servidor escuchando en el puerto 8765.
    echo Cerrando instancia anterior para evitar conflictos de version...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8765 " ^| findstr "LISTENING"') do (
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 1 /nobreak >nul
)

where python >nul 2>&1
if %errorlevel%==0 (
    start "" http://127.0.0.1:8765
    python server.py
    goto :end
)

where py >nul 2>&1
if %errorlevel%==0 (
    start "" http://127.0.0.1:8765
    py -3 server.py
    goto :end
)

echo [ERROR] Python 3 no esta instalado en este PC.
echo Instalalo desde https://www.python.org/downloads/ marcando "Add Python to PATH".
pause
:end
