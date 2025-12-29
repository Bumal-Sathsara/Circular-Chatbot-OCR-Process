@echo off
echo Setting up PaddleOCR Project Environment...
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

echo Python found. Setting up virtual environment...

REM Create virtual environment
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

REM Activate virtual environment and install packages
echo Installing PaddleOCR and dependencies...
venv\Scripts\python.exe -m pip install --upgrade pip
venv\Scripts\python.exe -m pip install -r requirements.txt

echo.
echo ✅ Setup completed successfully!
echo.
echo To test PaddleOCR:
echo   venv\Scripts\python.exe paddle_ocr_processor.py
echo.
echo To process all PDFs:
echo   venv\Scripts\python.exe batch_processor.py
echo.
echo Note: PaddleOCR will download models (~8MB) on first run.
pause