@echo off
REM Keep-Alive Usage Examples
REM Uncomment the line below the scenario you want to use

setlocal enabledelayedexpansion

cls
echo.
echo ============================================================
echo  Keep-Alive Examples
echo ============================================================
echo.
echo Choose an example to run:
echo.
echo 1. Keep Active for 1 Hour (with Teams activity)
echo 2. Keep Active Until 5 PM (with Teams activity)
echo 3. Prevent Sleep - 8 Hour Work Day
echo 4. Long Download - Keep System Awake
echo 5. Video Conference - 2 Hours
echo 6. Interactive Mode (choose options)
echo 0. Exit
echo.

set /p choice="Enter your choice (0-6): "

if "%choice%"=="1" (
    echo Starting Keep-Alive for 1 hour with activity...
    python keepalive.py -d 1h -a
) else if "%choice%"=="2" (
    echo Starting Keep-Alive until 5 PM with activity...
    python keepalive.py -c 17:00 -a
) else if "%choice%"=="3" (
    echo Starting Keep-Alive for 8 hours without visible activity...
    python keepalive.py -d 8h
) else if "%choice%"=="4" (
    echo Starting Keep-Alive indefinitely (press Ctrl+C when done)...
    python keepalive.py
) else if "%choice%"=="5" (
    echo Starting Keep-Alive for 2 hours with Teams activity...
    python keepalive.py -d 2h -a
) else if "%choice%"=="6" (
    echo Starting interactive mode...
    python keepalive.py
) else if "%choice%"=="0" (
    exit /b 0
) else (
    echo Invalid choice
)

pause
