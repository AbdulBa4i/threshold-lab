@echo off
setlocal
cd /d "%~dp0"

echo ===================================================================
echo   Threshold Lab - Machine learning evaluation in Python
echo   Portfolio edition by Abdul Bari Siddiqia
echo ===================================================================
echo.
echo [1/2] Verifying Python 3 environment...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python 3 is not found in your PATH.
    echo Please ensure Python 3.10+ is installed and accessible.
    pause
    exit /b 1
)

echo [2/2] Launching TarkAI Studio at http://127.0.0.1:8000 ...
start "" "http://127.0.0.1:8000"
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
if errorlevel 1 (
    echo.
    echo [FALLBACK] Attempting direct backend/main.py launcher...
    python backend\main.py
)
pause
