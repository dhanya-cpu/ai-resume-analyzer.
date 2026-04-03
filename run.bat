@echo off
REM Quick Start Script for AI Resume Analyzer (Windows)

echo.
echo ==========================================
echo   AI Resume Analyzer - Quick Start
echo ==========================================
echo.

REM Check Python
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Install dependencies
echo.
echo Installing dependencies... (This may take 2-3 minutes)
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Generate sample resume
echo.
echo Generating sample resume...
python generate_sample_resume.py

REM Run the app
echo.
echo ==========================================
echo Starting AI Resume Analyzer...
echo ==========================================
echo.
echo The application will open at: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

streamlit run main.py

pause
