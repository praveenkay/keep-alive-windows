@echo off
REM Keep-Alive Windows Portable Launcher
REM This launcher starts the Keep-Alive application
REM Compatible with Windows 7, 8, 10, and 11

setlocal enabledelayedexpansion

REM Get the portable app directory
for %%A in ("%~dp0..") do set "PORTABLE_DIR=%%~fA"
set "APP_DIR=%PORTABLE_DIR%\App\AppFiles"
set "DATA_DIR=%PORTABLE_DIR%\Data"

REM Create data directory if it doesn't exist
if not exist "%DATA_DIR%" mkdir "%DATA_DIR%"

REM Change to app directory
cd /d "%APP_DIR%"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ============================================
    echo ERROR: Python is not installed or not found
    echo ============================================
    echo.
    echo Keep-Alive requires Python 3.7 or later
    echo.
    echo Download Python from: https://www.python.org/downloads/
    echo.
    echo During installation:
    echo   1. Check "Add Python to PATH"
    echo   2. Choose "Install for all users"
    echo   3. Click "Install Now"
    echo.
    echo After installing Python, run this launcher again.
    echo.
    pause
    exit /b 1
)

:menu
cls
echo.
echo ====================================
echo   Keep-Alive Windows v2.0.0
echo ====================================
echo.
echo Select interface:
echo.
echo   1. CLI (Command-Line Interface)
echo      Best for: automation, scheduling, batch scripts
echo.
echo   2. GUI (Graphical User Interface)
echo      Best for: easy one-click operation
echo.
echo   3. Tray (System Tray Integration)
echo      Best for: background operation, quick access
echo.
echo   4. API (REST API Server)
echo      Best for: remote control, integration
echo.
echo   5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto cli
if "%choice%"=="2" goto gui
if "%choice%"=="3" goto tray
if "%choice%"=="4" goto api
if "%choice%"=="5" goto end
echo.
echo Invalid choice. Please enter 1, 2, 3, 4, or 5.
timeout /t 2 /nobreak
goto menu

:cli
echo.
echo Starting Keep-Alive CLI...
echo.
echo Usage examples:
echo   python keepalive.py -d 1h -a
echo   python keepalive.py -c 17:00 -a
echo   python keepalive.py -d 8h
echo.
echo Press Ctrl+C to stop.
echo.
python keepalive.py %*
goto menu

:gui
echo.
echo Starting Keep-Alive GUI...
echo.
start /wait python keepalive_gui.py
goto menu

:tray
echo.
echo Starting Keep-Alive System Tray...
echo Right-click the system tray icon to access options.
echo.
echo Installing required packages (first run only)...
python -m pip install pystray Pillow -q
echo.
start /b python keepalive_tray.py
echo Launched successfully! Check your system tray.
timeout /t 2 /nobreak
goto menu

:api
echo.
echo Starting Keep-Alive REST API Server...
echo.
echo Installing required packages (first run only)...
python -m pip install flask -q
echo.
echo API Server starting on http://localhost:5000
echo API Documentation: http://localhost:5000/api/v1/docs
echo Default API Key: default-api-key
echo.
echo Press Ctrl+C to stop the server.
echo.
python keepalive_api.py
goto menu

:end
echo.
echo Keep-Alive stopped. Goodbye!
echo.
endlocal
