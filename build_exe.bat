@echo off
REM Build Keep-Alive as standalone .exe file
REM Requires PyInstaller: pip install pyinstaller

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo  Keep-Alive .EXE Builder
echo ============================================================
echo.

REM Check if PyInstaller is installed
python -c "import PyInstaller" >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Installing PyInstaller...
    python -m pip install pyinstaller
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install PyInstaller
        echo Try: python -m pip install pyinstaller
        pause
        exit /b 1
    )
)

REM Create output directory
if not exist "dist" mkdir dist

REM Build the executable
echo [BUILD] Creating standalone .exe...
pyinstaller ^
    --onefile ^
    --console ^
    --name keepalive ^
    --icon=icon.ico ^
    --add-data "." ^
    keepalive.py

if %errorlevel% equ 0 (
    echo.
    echo [SUCCESS] Build complete!
    echo.
    echo Output: dist\keepalive.exe
    echo.
    echo You can now copy dist\keepalive.exe anywhere and run it
    echo without needing Python installed!
    echo.
) else (
    echo [ERROR] Build failed
    pause
    exit /b 1
)

pause
