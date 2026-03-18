@echo off
REM Keep-Alive Windows - GitHub Deployment Script (Windows)
REM This script will guide you through pushing to GitHub

setlocal enabledelayedexpansion

cls
color 0A
echo.
echo ============================================================
echo  Keep-Alive Windows - GitHub Deployment
echo ============================================================
echo.

REM Step 1: Check if Git is installed
echo [STEP 1/7] Checking Git Installation...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Git is not installed or not in PATH
    echo.
    echo To fix:
    echo   1. Download Git from: https://git-scm.com/
    echo   2. Run the installer
    echo   3. During install, choose "Add Git to PATH"
    echo   4. Restart and try again
    echo.
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('git --version') do set GIT_VERSION=%%i
echo [OK] %GIT_VERSION%
echo.

REM Step 2: Get GitHub username
echo [STEP 2/7] GitHub Information
set /p GITHUB_USERNAME="Enter your GitHub username: "

if "!GITHUB_USERNAME!"=="" (
    echo [ERROR] Username cannot be empty
    pause
    exit /b 1
)

set REPO_URL=https://github.com/!GITHUB_USERNAME!/keep-alive-windows.git
echo [OK] Username: !GITHUB_USERNAME!
echo [OK] Repository: !REPO_URL!
echo.

REM Step 3: Configure Git
echo [STEP 3/7] Configure Git User
set /p GIT_NAME="Enter your name for git commits: "
set /p GIT_EMAIL="Enter your email for git commits: "

if "!GIT_NAME!"=="" (
    echo [ERROR] Name cannot be empty
    pause
    exit /b 1
)

if "!GIT_EMAIL!"=="" (
    echo [ERROR] Email cannot be empty
    pause
    exit /b 1
)

git config user.name "!GIT_NAME!"
git config user.email "!GIT_EMAIL!"

echo [OK] Configured: !GIT_NAME! ^<!GIT_EMAIL!^>
echo.

REM Step 4: Add remote
echo [STEP 4/7] Add GitHub Remote
git remote get-url origin >nul 2>&1

if %errorlevel% equ 0 (
    echo [INFO] Remote 'origin' already exists
    set /p UPDATE="Update to !REPO_URL!? (y/n): "
    if /i "!UPDATE!"=="y" (
        git remote set-url origin !REPO_URL!
        echo [OK] Remote updated
    )
) else (
    git remote add origin !REPO_URL!
    echo [OK] Remote added: !REPO_URL!
)
echo.

REM Step 5: Check branch
echo [STEP 5/7] Prepare Main Branch
git rev-parse --verify main >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Main branch exists
) else (
    git rev-parse --verify master >nul 2>&1
    if %errorlevel% equ 0 (
        echo [ACTION] Renaming master to main...
        git branch -M main
        echo [OK] Renamed to main
    )
)
echo.

REM Step 6: Summary and confirmation
echo [STEP 6/7] Ready to Push
echo.
echo ============================================================
echo  IMPORTANT - Read This!
echo ============================================================
echo.
echo Before pushing, you MUST create a GitHub repository:
echo.
echo 1. Go to: https://github.com/new
echo 2. Repository name: keep-alive-windows
echo 3. Description: A lightweight Windows utility to prevent...
echo 4. Visibility: PUBLIC
echo 5. DO NOT initialize with README (we have our own)
echo 6. DO NOT add .gitignore (we have it)
echo 7. DO NOT add license (we have it)
echo 8. Click "Create repository"
echo.
echo ============================================================
echo.
set /p CONTINUE="Have you created the repository? (y/n): "

if /i not "!CONTINUE!"=="y" (
    echo.
    echo [CANCELLED] Please create the repository first
    echo Go to: https://github.com/new
    echo.
    pause
    exit /b 0
)
echo.

REM Step 7: Push to GitHub
echo [STEP 7/7] Pushing to GitHub...
echo.
echo Running: git push -u origin main
echo.

git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ============================================================
    echo  ✓ SUCCESS! Repository Pushed to GitHub!
    echo ============================================================
    echo.
    echo Your repository is now LIVE:
    echo https://github.com/!GITHUB_USERNAME!/keep-alive-windows
    echo.
    echo Next steps:
    echo   1. Add repository topics in GitHub Settings
    echo      Topics: windows, utility, teams, slack, automation
    echo   2. Create a release (we'll do this next)
    echo   3. Share with the world!
    echo.
) else (
    echo.
    echo ============================================================
    echo  [ERROR] Push Failed!
    echo ============================================================
    echo.
    echo This might be due to:
    echo   1. Authentication failure
    echo   2. Repository doesn't exist
    echo   3. Network issues
    echo.
    echo Try:
    echo   1. Verify repository exists: !REPO_URL!
    echo   2. Check Git authentication
    echo   3. Try again with: git push -u origin main
    echo.
    pause
    exit /b 1
)

REM Step 8: Create release tag
echo [BONUS] Creating Release Tag v1.0.0...
git tag -a v1.0.0 -m "Release v1.0.0 - Keep-Alive Windows" 2>nul || echo [INFO] Tag already exists
git push origin v1.0.0 2>nul || echo [INFO] Tag push skipped

echo.
echo ============================================================
echo  All Done! Your Project is Live! 🎉
echo ============================================================
echo.
echo Repository: https://github.com/!GITHUB_USERNAME!/keep-alive-windows
echo Issues: https://github.com/!GITHUB_USERNAME!/keep-alive-windows/issues
echo Releases: https://github.com/!GITHUB_USERNAME!/keep-alive-windows/releases
echo.
echo Now go:
echo   1. Add topics and description in Settings
echo   2. Share on social media
echo   3. Help others with Keep-Alive Windows!
echo.
pause
