@echo off
REM ─────────────────────────────────────────────────────────────
REM  Sentiment Analysis API — Windows run script
REM  Usage: run.bat
REM ─────────────────────────────────────────────────────────────

REM Check .env exists
IF NOT EXIST ".env" (
    echo [ERROR] .env file not found. Run setup.bat first.
    pause
    exit /b 1
)

REM Load ANTHROPIC_API_KEY from .env
FOR /F "tokens=1,2 delims==" %%A IN (.env) DO (
    IF "%%A"=="ANTHROPIC_API_KEY" SET ANTHROPIC_API_KEY=%%B
)

IF "%ANTHROPIC_API_KEY%"=="your_anthropic_api_key_here" (
    echo [ERROR] You have not set your ANTHROPIC_API_KEY in .env
    echo Open .env and replace the placeholder with your real key.
    pause
    exit /b 1
)

IF "%ANTHROPIC_API_KEY%"=="" (
    echo [ERROR] ANTHROPIC_API_KEY is empty in .env
    pause
    exit /b 1
)

REM Activate venv
IF NOT EXIST ".venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found. Run setup.bat first.
    pause
    exit /b 1
)

call .venv\Scripts\activate.bat

echo.
echo ========================================
echo  Sentiment Analysis API starting...
echo  http://localhost:8000
echo  http://localhost:8000/docs  (Swagger UI)
echo  Press Ctrl+C to stop
echo ========================================
echo.

uvicorn app.main:app --reload --port 8000
