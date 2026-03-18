@echo off
REM Keep-Alive Windows - Uninstallation Script
REM Clean removal with optional backup

setlocal enabledelayedexpansion

color 0C
cls

echo.
echo ============================================================
echo  Keep-Alive Windows - Uninstallation
echo ============================================================
echo.

echo Keep-Alive is a PORTABLE application with NO installation.
echo Simply deleting the folder completely removes it.
echo.
echo No registry entries | No system files modified | No cleanup needed
echo.

REM Optional: Back up log files
set LOGDIR=%USERPROFILE%\.keepalive
if exist "%LOGDIR%" (
    echo.
    echo [FOUND] Log files exist in: %LOGDIR%
    echo.
    set /p BACKUP="Back up log files before deletion? (y/n) [y]: "
    if "!BACKUP!"=="" set BACKUP=y

    if /i "!BACKUP!"=="y" (
        echo.
        echo Backing up log files...
        if not exist "backup" mkdir backup
        if exist "%LOGDIR%\keepalive.log" (
            copy "%LOGDIR%\keepalive.log" "backup\keepalive.log" >nul
            echo [OK] Log file backed up to: backup\keepalive.log
        )
        echo.
    )
)

echo.
echo ============================================================
echo  Uninstallation Methods
echo ============================================================
echo.
echo Option 1 - MANUAL (Recommended)
echo   Simply delete this folder using Windows Explorer
echo   Right-click folder → Delete
echo.
echo Option 2 - COMMAND LINE (This script)
echo   This will remove all files
echo   Continue? (y/n) [n]:
echo.

set /p CONFIRM="Proceed with automated removal? (y/n) [n]: "
if "!CONFIRM!"=="" set CONFIRM=n

if /i not "!CONFIRM!"=="y" (
    echo.
    echo [CANCELLED] Uninstallation cancelled
    echo.
    echo To uninstall manually:
    echo   1. Close all Keep-Alive windows
    echo   2. Open Windows Explorer
    echo   3. Navigate to the Keep-Alive folder
    echo   4. Right-click → Delete
    echo   5. Done!
    echo.
    pause
    exit /b 0
)

echo.
echo [WARNING] This will delete all files in the current directory
echo Current directory: %cd%
echo.
set /p FINAL_CONFIRM="Are you ABSOLUTELY SURE? (y/n) [n]: "
if "!FINAL_CONFIRM!"=="" set FINAL_CONFIRM=n

if /i not "!FINAL_CONFIRM!"=="y" (
    echo.
    echo [CANCELLED] Uninstallation cancelled
    echo.
    pause
    exit /b 0
)

echo.
echo [ACTION] Preparing removal...
echo.

REM Kill any running keep-alive processes
taskkill /F /IM keepalive.exe /T >nul 2>&1
taskkill /F /IM python.exe /FI "WINDOWTITLE eq Keep-Alive*" >nul 2>&1

REM Change to parent directory
cd /d ..

echo [ACTION] Removing application files...

REM Remove the installation directory
if exist "keep-alive-windows" (
    rmdir /s /q "keep-alive-windows"
    if %errorlevel% equ 0 (
        echo [OK] Application files removed
    ) else (
        echo [ERROR] Failed to remove some files
        echo Some files may still be in use. Close any running Keep-Alive windows and try again.
        pause
        exit /b 1
    )
)

echo.
echo ============================================================
echo  Uninstallation Complete! ✓
echo ============================================================
echo.
echo Summary:
echo   ✓ Application files removed
echo   ✓ No registry entries to clean
echo   ✓ No system files modified
echo   ✓ No leftover files (except optional backup)
echo.

if exist "backup\keepalive.log" (
    echo Backup location: backup\keepalive.log
    echo You can delete this folder when ready
    echo.
)

echo To fully remove (optional):
echo   Delete: %USERPROFILE%\.keepalive\ folder
echo   Delete: backup\ folder
echo.
echo Keep-Alive has been successfully removed!
echo.

pause
