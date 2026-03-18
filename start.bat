@echo off
REM Keep-Alive Portable Windows Application Launcher
REM Based on: https://github.com/stigoleg/keep-alive

setlocal enabledelayedexpansion

REM Get script directory
set SCRIPT_DIR=%~dp0
cd /d %SCRIPT_DIR%

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

REM Check if pyautogui is installed
python -c "import pyautogui" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [INFO] Installing required dependency: pyautogui
    echo.
    python -m pip install pyautogui --quiet
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install pyautogui
        echo Try: python -m pip install pyautogui
        pause
        exit /b 1
    )
    echo [OK] pyautogui installed successfully
    echo.
)

REM Run the application
echo.
echo Starting Keep-Alive...
echo.
python keepalive.py %*

pause
