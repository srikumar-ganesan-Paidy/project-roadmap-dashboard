@echo off
REM Project Roadmap Dashboard - Setup Script for Windows

echo Project Roadmap Dashboard Setup
echo ==================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo Python found
echo.

REM Create virtual environment
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo Dependencies installed
echo.

REM Create example file if needed
if not exist "data\examples\example_projects.xlsx" (
    echo Creating example Excel file...
    python scripts\create_example.py
    echo.
)

echo ==================================
echo Setup complete!
echo.
echo To run the dashboard:
echo   1. Activate virtual environment: venv\Scripts\activate.bat
echo   2. Run the app: streamlit run app.py
echo.
echo The dashboard will open at: http://localhost:8501
echo.
echo Example files available in: data\examples\
echo ==================================
pause
