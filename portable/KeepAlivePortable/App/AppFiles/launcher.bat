@echo off
REM Keep-Alive Windows Portable Launcher
REM This launcher starts the Keep-Alive application

setlocal enabledelayedexpansion

REM Get the portable app directory
for %%A in ("%~dp0..") do set "PORTABLE_DIR=%%~fA"
set "APP_DIR=%PORTABLE_DIR%\App\AppFiles"
set "DATA_DIR=%PORTABLE_DIR%\Data"

REM Create data directory if it doesn't exist
if not exist "%DATA_DIR%" mkdir "%DATA_DIR%"

REM Change to app directory
cd /d "%APP_DIR%"

REM Display menu
echo.
echo ====================================
echo   Keep-Alive Windows v2.0.0
echo ====================================
echo.
echo Select interface:
echo 1. CLI (Command-Line Interface)
echo 2. GUI (Graphical User Interface)
echo 3. Tray (System Tray Integration)
echo 4. API (REST API Server)
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto cli
if "%choice%"=="2" goto gui
if "%choice%"=="3" goto tray
if "%choice%"=="4" goto api
if "%choice%"=="5" goto end
echo Invalid choice. Please try again.
goto menu

:cli
echo.
echo Starting Keep-Alive CLI...
echo Usage: keepalive [options]
echo   -d <duration>  Duration (1h, 30m, 2h30m)
echo   -c <time>      Until time (17:00, 5:30pm)
echo   -a             Enable activity simulation
echo   -i <seconds>   Activity interval (30-300)
echo.
start cmd /k keepalive.exe %*
goto end

:gui
echo.
echo Starting Keep-Alive GUI...
start keepalive-gui.exe
goto end

:tray
echo.
echo Starting Keep-Alive System Tray...
start keepalive-tray.exe
goto end

:api
echo.
echo Starting Keep-Alive API Server...
echo API will be available at: http://localhost:5000
echo API Documentation: http://localhost:5000/api/v1/docs
echo.
start cmd /k keepalive-api.exe
goto end

:end
echo Exiting...
endlocal
