@echo off
REM Contract Pricing Validator - Quick Start Script for Windows

echo 🚀 Starting Contract Pricing Validator...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH. Please install Python 3.11 or higher.
    pause
    exit /b 1
)

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pip is not installed. Please install pip.
    pause
    exit /b 1
)

REM Check if .env file exists
if not exist .env (
    echo 📝 Creating .env file from template...
    copy env.example .env
    echo ⚠️  Please edit .env file and add your SAP AI Core credentials before running the application.
    echo    You can find your credentials in your SAP AI Core instance.
    pause
    exit /b 1
)

REM Check if requirements.txt exists
if not exist requirements.txt (
    echo ❌ requirements.txt not found. Please ensure you're in the correct directory.
    pause
    exit /b 1
)

REM Install dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

REM Create uploads directory if it doesn't exist
if not exist uploads mkdir uploads

REM Run the application
echo 🌐 Starting Streamlit application...
echo 📱 The application will be available at: http://localhost:8501
echo 🛑 Press Ctrl+C to stop the application
echo.

streamlit run app.py

pause 