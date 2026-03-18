# Quick Start Guide - Keep-Alive

## ⚡ 30-Second Setup

### Step 1: Run the Launcher
Double-click **`start.bat`**

Wait for Python to download dependencies (first time only, ~1 minute)

### Step 2: Choose Your Option
```
1. Keep awake for specific duration
2. Keep awake until specific time
3. Keep awake indefinitely
0. Exit
```

### Step 3: Done!
Your system will stay awake and Teams will show "Active"

## 🎯 Common Scenarios

### Scenario 1: During Work Day
```
Option: 2
Time: 17:00
Activity: y
```
✓ Your PC stays awake until 5 PM and Teams shows active

### Scenario 2: Long Video Download
```
Option: 3
Activity: n
```
✓ System won't sleep until you press Ctrl+C

### Scenario 3: Meeting for 1 Hour
```
Option: 1
Duration: 1h
Activity: y
```
✓ Teams shows active, PC doesn't sleep for 1 hour

### Scenario 4: Overnight Process
```
Option: 1
Duration: 8h
Activity: n
```
✓ PC stays awake for 8 hours without visible activity

## 🚀 Command-Line Quick Commands

Save these as `.bat` files in the folder for one-click use:

**Keep Active 1 Hour:**
```batch
@echo off
start.bat -d 1h -a
```
Save as `keep_1h.bat`

**Keep Until 5 PM:**
```batch
@echo off
start.bat -c 17:00 -a
```
Save as `keep_until_5pm.bat`

**Prevent Sleep Now:**
```batch
@echo off
start.bat
```
Save as `stay_awake.bat`

## 📋 Understand the Display

```
⏱  Keep-Alive Active                    ← Currently running
├─ Time Remaining: 59m 54s              ← How much time left
├─ Activities Simulated: 23             ← Number of mouse/keyboard actions
├─ Simulate Activity: ✓ Yes             ← Teams will see activity
├─ Idle Time: 2m 15s                    ← System idle time
└─ Status: Running                      ← All good!
```

## ❌ Stop It Anytime

Press **Ctrl+C** in the window

Or just close the window

## 🔑 Key Arguments

| Argument | Example | What It Does |
|----------|---------|------------|
| `-d` | `-d 1h` | Keep awake for 1 hour |
| `-d` | `-d 30m` | Keep awake for 30 minutes |
| `-d` | `-d 2h30m` | Keep awake for 2.5 hours |
| `-c` | `-c 17:00` | Keep awake until 5 PM |
| `-a` | `-a` | Simulate mouse/keyboard activity |
| `-i` | `-i 60` | Activity every 60 seconds |

## ⚙️ Make It Even Easier

### Create Desktop Shortcut (Windows Shortcut)
1. Right-click desktop → New → Shortcut
2. Location: `C:\path\to\start.bat -d 8h -a`
3. Name: `Keep Active`
4. Click Finish
5. Now double-click the shortcut anytime!

### Pin to Taskbar
1. Right-click `start.bat`
2. Select "Pin to Quick Access"
3. Now it's in your Quick Access folder

### Run on Startup (Windows)
1. Press `Win+R`
2. Type: `shell:startup`
3. Copy `start.bat` into that folder
4. PC will auto-start Keep-Alive when you log in

## 🔍 Check the Log File

Your activity is logged to:
```
C:\Users\[YourName]\.keepalive\keepalive.log
```

Open with Notepad to see detailed history

## 📦 Upgrade to .EXE (No Python Needed)

Once you like the tool, create a standalone EXE:

1. Double-click **`build_exe.bat`**
2. Wait for build to complete
3. Copy `dist/keepalive.exe` anywhere
4. Run it on any Windows PC without Python!

## ✅ Verify It's Working

Look for:
- ✓ Window says "Keep-Alive Active"
- ✓ Timer counting down (if duration set)
- ✓ "Activities Simulated" number increasing
- ✓ Teams shows "Active" instead of "Away"
- ✓ PC doesn't sleep

## ❓ Still Have Questions?

See **README.md** for complete documentation

## 🎉 You're Done!

That's it! Keep-Alive is now running.

It will:
- Keep your PC awake
- Keep Teams/Slack showing Active
- Not interfere with your work
- Stop when you close the window or press Ctrl+C

Enjoy! 🚀
