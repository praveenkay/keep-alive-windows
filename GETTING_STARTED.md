# Getting Started with Keep-Alive

Complete step-by-step guide for first-time users.

## 🎯 What is Keep-Alive?

Keep-Alive is a utility that:
1. **Prevents your Windows PC from sleeping** - Even if you don't touch it
2. **Keeps Teams/Slack showing "Active"** - Instead of "Away"
3. **Lets long tasks complete** - Downloads, rendering, syncing won't be interrupted
4. **Runs silently** - Minimal impact on your work

Think of it as a virtual "do not disturb" mode for your PC.

## ⚙️ System Requirements

**Minimum:**
- Windows 7 or later
- 50 MB free disk space

**For Python Version:**
- Python 3.7 or later (will auto-install)
- Internet connection (first run only)

**For .EXE Version:**
- Nothing! Just the .exe file

## 🚀 Getting Started in 3 Steps

### Step 1: Extract the Files
```
1. Download keep-alive-portable.zip
2. Right-click → Extract All
3. Choose your folder (e.g., C:\Tools\keep-alive)
4. Click Extract
```

### Step 2: Run the Program
Double-click **`start.bat`**

Wait for ~1-2 minutes (first time only, installing Python dependency)

### Step 3: Choose Your Scenario

The program will show:
```
1. Keep awake for specific duration
2. Keep awake until specific time
3. Keep awake indefinitely
0. Exit
```

**Pick ONE:**

**Option 1: Work for 8 hours**
```
Select: 1
Duration: 8h
Activity: y (so Teams shows active)
```

**Option 2: Until 5 PM**
```
Select: 2
Time: 17:00
Activity: y
```

**Option 3: Long download**
```
Select: 3
Activity: n (no need to simulate activity)
```

That's it! Your PC is now active 🎉

## 📊 What Happens When It's Running

You'll see something like:
```
============================================================
🔆 KEEP-ALIVE ACTIVE
============================================================
Duration: 8h 0m 0s
Simulate Activity: ✓ Yes
============================================================
Press Ctrl+C to stop

⏱  Keep-Alive Active
├─ Time Remaining: 7h 59m 45s
├─ Activities Simulated: 3
├─ Simulate Activity: ✓ Yes
├─ Idle Time: 2m 15s
└─ Status: Running
============================================================
```

This shows:
- ✓ Keep-Alive is working
- ✓ Time until it stops
- ✓ How many activities performed
- ✓ System idle time

## ❌ Stop It Anytime

Simply:
1. Press **Ctrl+C** in the window, or
2. Close the window

Your PC will sleep normally again.

## 📋 Command-Line Quick Reference

Open Command Prompt in the Keep-Alive folder and type:

```bash
# 1 hour with activity
start.bat -d 1h -a

# Until 5 PM with activity
start.bat -c 17:00 -a

# 30 minutes without activity (just sleep prevention)
start.bat -d 30m

# Indefinite (until you press Ctrl+C)
start.bat

# With custom activity interval (every 60 seconds)
start.bat -d 2h -a -i 60
```

## 🎨 Make It Even Easier

### Create a Shortcut on Desktop

1. Right-click `start.bat`
2. Select "Create Shortcut" (or drag to desktop)
3. You now have a desktop icon!
4. Double-click anytime to run

### Pin to Taskbar

1. Right-click `start.bat`
2. "Pin to Quick Access"
3. Now it's in your Quick Access bar
4. Click to run instantly

### Run Automatically at Login

1. Press `Win + R`
2. Type: `shell:startup`
3. Copy `start.bat` into that folder
4. PC will auto-start Keep-Alive when you log in

## 🆘 Troubleshooting

### "Python is not installed"
✓ Solution: Download from https://www.python.org/downloads/
✓ During install, check "Add Python to PATH"
✓ Restart and try again

### Nothing happens when I run it
1. Make sure you're in the right folder
2. Check Windows Defender isn't blocking it
3. Run as Administrator (right-click → Run as administrator)

### It says "pyautogui failed to install"
✓ Open Command Prompt
✓ Type: `python -m pip install pyautogui`
✓ Try running start.bat again

### Teams still shows "Away"
✓ Make sure you chose "y" for activity simulation
✓ Try: `start.bat -d 1h -a`
✓ Activity simulation must be enabled with `-a` flag

### My PC is still sleeping!
✓ Check if Keep-Alive window is still open
✓ Check if you hit Ctrl+C accidentally
✓ Try: `start.bat` (without any arguments)

## 📚 Next Steps

Once you're comfortable:

1. **Learn Command-Line:** See QUICK_START.md for more examples
2. **Automate:** Create scheduled tasks in ADVANCED_SETUP.md
3. **Customize:** Modify keepalive.py for your needs
4. **Build .EXE:** Run `build_exe.bat` for standalone executable
5. **Deep Dive:** Read REPO_ANALYSIS.md for technical details

## 💡 Common Use Cases

### Remote Worker
- Run at login: `start.bat -c 17:00 -a`
- Keeps Teams active all day
- Stops at end of day

### Long Downloads
```bash
start.bat
# Keep running until download completes
# Press Ctrl+C when done
```

### Video Conference Prep
```bash
start.bat -d 2h -a
# Runs for 2 hours of meetings
```

### Overnight Rendering
```bash
start.bat -d 12h
# PC stays awake for 12 hours
# No visible activity (so it doesn't interfere)
```

### Backup/Sync
```bash
start.bat -d 4h
# Prevents sleep during data sync
```

## ✅ Verification Checklist

After running Keep-Alive:
- [ ] Window shows "KEEP-ALIVE ACTIVE"
- [ ] Time counter is counting down
- [ ] "Activities Simulated" number is increasing
- [ ] Check Teams/Slack - should show "Active"
- [ ] PC doesn't go to sleep
- [ ] Mouse/keyboard work normally (activity is minimal)

## 🔐 Safety & Privacy

✅ **This is safe because:**
- Open source code (you can read it all)
- No internet connection used
- No data collection
- No files created outside Keep-Alive folder
- Uses Windows native APIs
- Completely reversible (just close it)

✅ **About file changes:**
- Only creates log file: `C:\Users\[YourName]\.keepalive\keepalive.log`
- No Windows registry changes
- No system files modified
- No permanent installation

## 🎁 Pro Tips

1. **Check the log:**
   Open `C:\Users\[YourName]\.keepalive\keepalive.log` to see detailed activity

2. **Copy the .exe**
   If you build one, you can copy it to USB and run on any Windows PC!

3. **Combine with other tools**
   Keep-Alive + Teams + Work Mode = perfect combo

4. **Schedule it**
   Set it to run automatically at 9 AM - no more clicking!

5. **Share with team**
   Your teammates can use the same copy you're using

## 📞 Getting Help

1. **Read the documentation:**
   - QUICK_START.md - Fast examples
   - README.md - Complete guide
   - ADVANCED_SETUP.md - Automation tricks

2. **Check the log:**
   - Shows exactly what's happening
   - Helps troubleshoot issues

3. **Original project:**
   - https://github.com/stigoleg/keep-alive
   - Issues and discussions there

## 🎉 You're All Set!

Now you have a powerful tool that keeps your PC awake!

**Quick Reference:**
- Run: Double-click `start.bat`
- Stop: Press Ctrl+C
- Command: `start.bat -d 1h -a` (1 hour with activity)
- Help: See README.md or QUICK_START.md

Enjoy! 🚀
