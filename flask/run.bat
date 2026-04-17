@echo off
REM Quick Start Script for Expense Tracker

echo.
echo ====================================
echo   Expense Tracker - Quick Start
echo ====================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created!
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

REM Run the application
echo.
echo ====================================
echo   Starting Expense Tracker...
echo ====================================
echo.
echo Open your browser and go to:
echo http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
