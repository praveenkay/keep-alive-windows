@echo off
REM Keep-Alive Windows - Installation Script
REM A portable Windows utility to prevent system sleep and keep Teams active

setlocal enabledelayedexpansion

REM Color and formatting
color 0A
cls

echo.
echo ============================================================
echo  Keep-Alive Windows - Installation
echo ============================================================
echo.

REM Get current directory
set INSTALL_DIR=%cd%

echo [INFO] Installation Directory: %INSTALL_DIR%
echo.

REM Step 1: Check if Python is installed
echo [STEP 1/3] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Python is not installed or not in PATH
    echo.
    echo To fix this:
    echo 1. Visit: https://www.python.org/downloads/
    echo 2. Download Python 3.7 or later
    echo 3. Run the installer
    echo 4. IMPORTANT: Check "Add Python to PATH"
    echo 5. Restart your computer
    echo 6. Run this script again
    echo.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo [OK] %PYTHON_VERSION% found
echo.

REM Step 2: Install dependencies
echo [STEP 2/3] Installing Python dependencies...
echo.
pip install pyautogui --upgrade --quiet

if %errorlevel% neq 0 (
    echo [ERROR] Failed to install pyautogui
    echo.
    echo Try running manually:
    echo   python -m pip install pyautogui
    echo.
    pause
    exit /b 1
)

echo [OK] pyautogui installed successfully
echo.

REM Step 3: Optional - Install PyInstaller for building .EXE
echo [STEP 3/3] Installing build tools (optional for .EXE creation)...
pip install pyinstaller --upgrade --quiet

if %errorlevel% equ 0 (
    echo [OK] PyInstaller installed - you can now build .EXE
) else (
    echo [WARNING] PyInstaller installation failed - build_exe.bat may not work
    echo You can install it manually: python -m pip install pyinstaller
)

echo.
echo ============================================================
echo  Installation Complete! ✓
echo ============================================================
echo.
echo Next steps:
echo   1. Double-click: start.bat
echo   2. Choose your scenario
echo   3. Keep-Alive will start!
echo.
echo For more information:
echo   • Read: 00_START_HERE.txt
echo   • Read: GETTING_STARTED.md
echo   • Run: examples.bat
echo.

pause
