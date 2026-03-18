# Advanced Setup Guide - Keep-Alive

Advanced configurations, automation, and integration options.

## 🔄 Schedule Keep-Alive with Windows Task Scheduler

Run Keep-Alive automatically without manual intervention.

### Setup Method 1: Simple (Graphical)

1. **Open Task Scheduler**
   - Press `Win + R`
   - Type: `taskschd.msc`
   - Press Enter

2. **Create Basic Task**
   - Right-click "Task Scheduler Library" → New Folder
   - Name: `KeepAlive`
   - Right-click new folder → Create Basic Task

3. **Configure Task**

   **General Tab:**
   - Name: `Daily Keep-Alive`
   - Description: `Prevents system sleep during work hours`
   - Check: "Run with highest privileges"

   **Trigger Tab:**
   - New Trigger...
   - Begin the task: `On a schedule`
   - Recurrence: `Daily`
   - Start time: `08:00 AM` (when you arrive)
   - Repeat every: `1 day`

   **Action Tab:**
   - Action: `Start a program`
   - Program: `C:\path\to\start.bat`
   - Arguments: `-d 9h -a`
   - Start in: `C:\path\to\folder\`

4. **Conditions Tab**
   - Check: "Start only if computer is on AC power" (laptop users)
   - Uncheck: "Stop if computer switches to battery power"

5. **Settings Tab**
   - Check: "Allow task to be run on demand"
   - Uncheck: "Stop the task if it runs longer than..."

6. Click OK and done!

### Setup Method 2: Command-Line (Advanced)

```batch
REM Create scheduled task via command line
schtasks /create /tn "KeepAlive\Daily Keep-Alive" ^
  /tr "C:\path\to\start.bat -d 9h -a" ^
  /sc daily /st 08:00 /ru SYSTEM
```

### Setup Method 3: PowerShell (Most Control)

```powershell
# Save as create_task.ps1 and run as Administrator

$taskName = "KeepAlive"
$taskPath = "\KeepAlive\"
$scriptPath = "C:\path\to\start.bat"
$arguments = "-d 9h -a"

# Remove existing task if it exists
Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue

# Create trigger
$trigger = New-ScheduledTaskTrigger -Daily -At 8:00AM

# Create action
$action = New-ScheduledTaskAction `
  -Execute $scriptPath `
  -Argument $arguments `
  -WorkingDirectory (Split-Path $scriptPath)

# Create task settings
$settings = New-ScheduledTaskSettingsSet `
  -AllowStartIfOnBatteries `
  -DontStopOnIdleEnd `
  -StartWhenAvailable

# Register the task
Register-ScheduledTask `
  -TaskName $taskName `
  -TaskPath $taskPath `
  -Trigger $trigger `
  -Action $action `
  -Settings $settings `
  -RunLevel Highest `
  -Force

Write-Host "Task created: $taskName"
```

### Manage Your Scheduled Task

**View all tasks:**
```batch
schtasks /query /tn "KeepAlive\*"
```

**Run immediately:**
```batch
schtasks /run /tn "KeepAlive\Daily Keep-Alive"
```

**Disable task:**
```batch
schtasks /change /tn "KeepAlive\Daily Keep-Alive" /disable
```

**Delete task:**
```batch
schtasks /delete /tn "KeepAlive\Daily Keep-Alive" /f
```

## 🗂️ Custom Batch File Launcher Scripts

Create shortcuts for different scenarios:

### work_day.bat (8 Hour Work Mode)
```batch
@echo off
title Keep-Alive - Work Day Mode
color 0A
echo Activating Work Day Mode (8 hours)...
python keepalive.py -d 8h -a
pause
```

### quick_1h.bat (Quick 1 Hour)
```batch
@echo off
title Keep-Alive - 1 Hour
python keepalive.py -d 1h -a
pause
```

### until_5pm.bat (Until 5 PM)
```batch
@echo off
title Keep-Alive - Until 5 PM
python keepalive.py -c 17:00 -a
pause
```

### download_mode.bat (Long Download)
```batch
@echo off
title Keep-Alive - Download Mode
echo System will stay awake until you press Ctrl+C
python keepalive.py
pause
```

### minimal.bat (No Activity - Just Sleep Prevention)
```batch
@echo off
title Keep-Alive - Minimal Mode
python keepalive.py -d 4h
pause
```

### agile.bat (Custom Interval)
```batch
@echo off
REM High activity - every 30 seconds
title Keep-Alive - Aggressive Mode
python keepalive.py -d 2h -a -i 30
pause
```

## 🖥️ Create Windows Shortcuts

### Desktop Shortcut (Easy!)

1. Right-click `start.bat`
2. Select "Create Shortcut" (or "Send To" → "Desktop")
3. A shortcut appears on your desktop
4. Double-click anytime to run

### Advanced Shortcut Settings

1. Right-click the shortcut → Properties
2. **Shortcut Tab:**
   - Target: `C:\path\to\start.bat -d 8h -a`
   - Start in: `C:\path\to\`
   - Run: `Minimized` (keeps window hidden)
   - Check "Run with highest privileges"

3. **Advanced Button:**
   - Check "Run as administrator"

4. Click OK

Now double-click your shortcut to launch Keep-Alive!

## 📌 Pin to Start Menu / Taskbar

### Pin to Taskbar (Quick Access)
1. Right-click `start.bat`
2. Hold and drag to taskbar
3. Release to pin it
4. Now click taskbar icon anytime to run!

### Pin to Start Menu
1. Right-click `start.bat`
2. "Pin to Start"
3. Find it in your Start Menu

## 🎨 Create Custom Launcher With Icon

Make Keep-Alive look professional:

1. Create `launcher.vbs`:
```vbs
' Invisible launcher - no console window
Set objShell = CreateObject("WScript.Shell")
objShell.Run "cmd.exe /c start.bat -d 8h -a", 0
```

2. Create shortcut to `launcher.vbs`

3. Find/create an icon (`.ico` file)

4. Right-click shortcut → Properties → Change Icon

Now it runs invisibly with a custom icon!

## 🔄 Multiple Instances

Run different Keep-Alive instances:

### scenario1.bat
```batch
@echo off
title Work Hours Keep-Alive
python keepalive.py -d 8h -a -i 50
```

### scenario2.bat
```batch
@echo off
title Download Protection
python keepalive.py -i 30 -a
```

Run both simultaneously for different purposes!

## 📊 Monitor Keep-Alive Activity

### View Log File in Real-Time
```batch
@echo off
REM Real-time log viewer
color 0F
title Keep-Alive Activity Monitor
:loop
cls
echo.
echo === Keep-Alive Activity Log ===
echo.
type "%USERPROFILE%\.keepalive\keepalive.log"
timeout /t 2
goto loop
```

Save as `monitor_log.bat` to watch activity in real-time!

### Create Log Parser
```batch
@echo off
REM Show only recent activities
findstr /C:"Activity simulated" "%USERPROFILE%\.keepalive\keepalive.log"
```

## 🔐 Security & Permissions

### Run as Specific User

```batch
@echo off
REM Run Keep-Alive as different user
runas /user:DOMAIN\username "C:\path\to\start.bat -d 8h -a"
```

### Require Administrator Privileges

```batch
@echo off
REM Check if running as admin
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo Requesting administrator privileges...
    powershell -Command "Start-Process cmd -ArgumentList '/c %~s0' -Verb RunAs"
    exit /b
)

REM Your command here
python keepalive.py -d 8h -a
```

## 🔗 Integration with Other Tools

### Start Keep-Alive Before Teams
```batch
@echo off
REM Launch Keep-Alive first
start "Keep-Alive" cmd /k "python keepalive.py -d 8h -a"

REM Wait a bit then launch Teams
timeout /t 5
start "" "C:\Program Files\Microsoft\Teams\current\Teams.exe"
```

### Keep-Alive + VPN Checker
```batch
@echo off
REM Only run if VPN is connected
ipconfig | find /i "VPN" >nul
if %errorlevel% equ 0 (
    python keepalive.py -d 8h -a
) else (
    echo VPN not connected. Keep-Alive not started.
    pause
)
```

## 🌙 Power Management Integration

### Check Power Status
```batch
@echo off
REM Check if on battery
powercfg /getactivescheme | find /i "Power saver" >nul
if %errorlevel% equ 0 (
    echo Battery saver mode - Keep-Alive may not work as intended
)
```

### Auto-Stop When on Battery
```batch
@echo off
REM Only run on AC power
for /f "tokens=4" %%A in ('powercfg /getactivescheme') do set SCHEME=%%A
if "%SCHEME%"=="Power saver" goto :EOF

python keepalive.py -d 8h -a
```

## 📝 Advanced Logging

### Log to Custom Location
```batch
start.bat -d 8h -a --log "D:\Logs\keepalive.log"
```

### Append to Existing Log
Create `append_log.bat`:
```batch
@echo off
setlocal enabledelayedexpansion
for /f "tokens=2-4 delims=/ " %%a in ('date /t') do (set mydate=%%c-%%a-%%b)
for /f "tokens=1-2 delims=/:" %%a in ('time /t') do (set mytime=%%a:%%b)
echo [%mydate% %mytime%] Keep-Alive Session Started >> "%USERPROFILE%\.keepalive\keepalive.log"
python keepalive.py %*
```

## 🧪 Testing Your Setup

### Test Scheduled Task
```batch
REM Run scheduled task manually
schtasks /run /tn "KeepAlive\Daily Keep-Alive"

REM Check if running
schtasks /query /tn "KeepAlive\Daily Keep-Alive" /v
```

### Test Log Output
```batch
@echo off
REM Verify logging works
python keepalive.py -d 30s
echo.
echo === Checking Log ===
type "%USERPROFILE%\.keepalive\keepalive.log"
```

## 🎯 System Integration Best Practices

1. **Use Absolute Paths**
   - Always use `C:\full\path\to\file` not relative paths
   - Ensures scripts work from anywhere

2. **Add Error Handling**
   - Check if Python is installed before running
   - Verify log folder exists
   - Handle permission errors gracefully

3. **Use Environment Variables**
   ```batch
   set KEEPALIVE_PATH=C:\Users\%USERNAME%\Documents\keep-alive
   cd /d %KEEPALIVE_PATH%
   python keepalive.py -d 8h -a
   ```

4. **Log Everything**
   - Redirect output to file for troubleshooting
   ```batch
   python keepalive.py -d 8h -a >> keepalive_sessions.log 2>&1
   ```

5. **Test Before Automating**
   - Always test manually first
   - Then add to scheduler
   - Monitor logs for issues

## 📞 Support

For issues with:
- **Keep-Alive itself** - See README.md
- **Windows Scheduler** - Check Task Scheduler logs
- **Batch script errors** - Add `pause` at end to see error message
- **Python errors** - Check `%USERPROFILE%\.keepalive\keepalive.log`

---

**Keep-Alive v1.0.0** | Portable Windows Edition
