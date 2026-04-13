@echo off
REM ─────────────────────────────────────────────────────────────
REM  Sentiment Analysis API — Windows local setup script
REM  Usage: Double-click setup.bat  OR  run it in Command Prompt
REM ─────────────────────────────────────────────────────────────

echo.
echo ========================================
echo  Sentiment Analysis API — Windows Setup
echo ========================================
echo.

REM 1. Check Python is installed
python --version >nul 2>&1
IF ERRORLEVEL 1 (
    echo [ERROR] Python is not installed or not on PATH.
    echo Download it from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during install.
    pause
    exit /b 1
)

echo [OK] Python found.

REM 2. Create virtual environment
IF NOT EXIST ".venv" (
    echo [INFO] Creating virtual environment...
    python -m venv .venv
) ELSE (
    echo [OK] Virtual environment already exists.
)

REM 3. Activate venv and install dependencies
echo [INFO] Installing dependencies...
call .venv\Scripts\activate.bat
pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet
echo [OK] Dependencies installed.

REM 4. Create .env if it doesn't exist
IF NOT EXIST ".env" (
    copy .env.example .env >nul
    echo.
    echo [ACTION REQUIRED] Open .env and set your ANTHROPIC_API_KEY:
    echo   notepad .env
    echo.
) ELSE (
    echo [OK] .env file already exists.
)

echo.
echo ========================================
echo  Setup complete!
echo ========================================
echo.
echo To START the API:
echo   run.bat
echo.
echo Or manually:
echo   .venv\Scripts\activate
echo   uvicorn app.main:app --reload --port 8000
echo.
pause
