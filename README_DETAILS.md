# Keep-Alive Portable Windows App

A lightweight, portable utility to prevent your Windows system from going to sleep and keep Microsoft Teams/Slack from showing "Away" status due to inactivity.

**Based on:** [stigoleg/keep-alive](https://github.com/stigoleg/keep-alive)

## 🚀 Quick Start

### Option 1: Run with Python (Easiest)
1. Double-click `start.bat`
2. The app will automatically install dependencies and start

### Option 2: Run as Standalone .EXE (No Python Required)
1. Double-click `build_exe.bat` to create the executable
2. The `.exe` will be created in the `dist` folder
3. Copy `dist/keepalive.exe` anywhere you want
4. Double-click to run (no installation needed!)

## 📋 Requirements

### For Python Version:
- Windows 7 or later
- Python 3.7+ ([Download](https://www.python.org/downloads/))
  - Make sure to check "Add Python to PATH" during installation
- Internet connection (first run only, to install pyautogui)

### For .EXE Version:
- Windows 7 or later
- Nothing else! It's completely standalone.

## 💡 Features

✅ **System Stay-Awake**
- Prevents Windows sleep and hibernation
- Uses Windows API for native integration
- Runs indefinitely or for a specified duration

✅ **Activity Simulation** (Optional)
- Moves mouse realistically along smooth curves
- Presses Shift key discreetly
- Keeps Teams/Slack showing "Active" instead of "Away"
- Minimal, non-disruptive activity

✅ **Multiple Runtime Modes**
- Interactive menu-based interface
- Command-line arguments for automation
- Runs invisibly in background

✅ **Logging**
- Detailed activity log stored in `%USERPROFILE%\.keepalive\keepalive.log`
- Real-time status display
- Idle time monitoring

## 🎮 Usage

### Interactive Mode (Default)
```bash
start.bat
```
Follow the menu prompts to select:
1. Duration-based keep-alive (1h, 30m, 2h30m, etc.)
2. Until specific time (17:00, 5:30pm)
3. Indefinite keep-alive
4. With or without activity simulation

### Command-Line Arguments
```bash
start.bat -d 1h                    # Keep awake for 1 hour
start.bat -d 2h30m -a              # 2.5 hours with activity simulation
start.bat -c 17:00 -a              # Until 5 PM with activity
start.bat -d 30m -a                # 30 minutes with mouse/keyboard activity
start.bat -i 45                    # Custom interval (45 seconds between activities)
start.bat --log mylog.txt          # Custom log file location
```

### Windows Shortcut (For Easy Access)
1. Create a shortcut to `start.bat`
2. Right-click → Properties
3. Set:
   - **Target:** `C:\path\to\start.bat -d 8h -a`
   - **Start in:** `C:\path\to\`
   - **Run:** Minimized (optional)
4. Click OK
5. Double-click the shortcut anytime to start

## 📊 Status Display

While running, the app shows:
```
============================================================
🔆 KEEP-ALIVE ACTIVE
============================================================
Duration: 1h 0m 0s
Simulate Activity: ✓ Yes
============================================================
Press Ctrl+C to stop

============================================================
⏱  Keep-Alive Active
├─ Time Remaining: 59m 54s
├─ Activities Simulated: 23
├─ Simulate Activity: ✓ Yes
├─ Idle Time: 2m 15s
└─ Status: Running
============================================================
```

## 🔧 Creating a Standalone .EXE

To create a portable `.exe` that requires no Python installation:

1. Double-click `build_exe.bat`
2. Wait for the build to complete
3. Find `keepalive.exe` in the `dist` folder
4. Copy it anywhere and run without installation!

### Manual Build:
```bash
pip install pyinstaller
pyinstaller --onefile --console --name keepalive keepalive.py
```

## 📁 File Structure

```
keep-alive-portable/
├── keepalive.py              # Main application
├── start.bat                 # Easy launcher
├── build_exe.bat             # .EXE builder script
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── USAGE_GUIDE.md           # Detailed usage guide
└── LICENSE                  # MIT License
```

## 🛠️ Configuration

### Default Values
- **Activity Interval:** 50 seconds
- **Mouse Movement:** 3 pixels (very small)
- **Log Location:** `C:\Users\[YourUsername]\.keepalive\keepalive.log`

### Environment Variables (Optional)
None required - everything is automatic!

## 🔍 How It Works

### Windows API Integration
```python
SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED)
```
Tells Windows: "Keep the system awake - an important task is running"

### Activity Simulation (When -a flag enabled)
1. **Smooth Mouse Curves** - Natural-looking Bézier curve trajectories
2. **Mouse Jitter** - Tiny 2-3 pixel movements
3. **Keyboard Press** - Non-disruptive Shift key presses
4. **Intelligent Alternation** - Randomly switches between methods

### Idle Time Detection
Monitors system idle time using Windows API to verify activity is being detected by the OS.

## 📝 Examples

### Keep Teams Active During Long Meetings
```bash
start.bat -d 3h -a
```

### Prevent Laptop from Sleeping While Downloading
```bash
start.bat
# Select option 3 (Indefinite) - Ctrl+C when done
```

### Work Day Automation
Create `work_mode.bat`:
```batch
@echo off
start.bat -c 17:00 -a
```
Run this each morning - it keeps your PC active until 5 PM!

### Background Scheduled Task
1. Press `Win + R`, type `taskschd.msc`
2. Create Basic Task
3. Set trigger to "At log on"
4. Set action to: `C:\path\to\start.bat -d 8h -a`

## 🐛 Troubleshooting

### "Python is not installed"
1. Download Python: https://www.python.org/downloads/
2. Run installer
3. **Important:** Check "Add Python to PATH"
4. Restart and try again

### "pyautogui failed to install"
Run manually:
```bash
python -m pip install pyautogui
```

### Activity not detected in Teams
- Increase interval: `start.bat -i 30` (30 seconds)
- Enable activity: `start.bat -d 1h -a`
- Check Teams settings - may be overriding activity detection

### Log file not being created
- Make sure `C:\Users\[YourUsername]\.keepalive\` folder exists
- Create it manually if needed
- Run as Administrator if permission denied

### Can't build .EXE
```bash
pip install --upgrade pyinstaller
# Then run build_exe.bat again
```

## 🔐 Security & Privacy

✓ **Open Source** - View all code in `keepalive.py`
✓ **No Data Collection** - Stays completely local
✓ **No Network Calls** - Except first-run pip install
✓ **No Admin Required** - Works with regular user account
✓ **Windows API Only** - Uses native, documented APIs

## ⚙️ System Impact

- **CPU:** Negligible (only active when simulating activity)
- **Memory:** ~20-40 MB (Python version), ~5-10 MB (.EXE)
- **Disk I/O:** Only for logging
- **Power:** Prevents sleep mode (by design)

## 📚 Advanced Usage

### Custom Log Location
```bash
start.bat --log "D:\my_logs\keepalive.log"
```

### Change Activity Interval
```bash
start.bat -d 1h -a -i 45
```
Changes interval to 45 seconds between activities

### Combine with Other Tools
```batch
REM Start Keep-Alive, then launch Teams
start.bat -d 8h -a
start "" "C:\Program Files\Microsoft\Teams\current\Teams.exe"
```

## 🤝 Contributing

Found a bug? Have a feature request?
- Original project: [stigoleg/keep-alive](https://github.com/stigoleg/keep-alive)
- This Python version: Feel free to modify as needed!

## 📄 License

MIT License - See LICENSE file for details

Original project by [stigoleg](https://github.com/stigoleg)
Python port and enhancements

## ❓ FAQ

**Q: Will this harm my computer?**
A: No. It simply prevents sleep mode, which Windows supports for long-running tasks.

**Q: Does it work with VPN?**
A: Yes, VPN doesn't affect system-level sleep prevention.

**Q: Can I run multiple instances?**
A: Yes, but it's redundant since one is enough.

**Q: Does it consume lots of battery on laptops?**
A: It prevents sleep, so yes, battery will drain faster. Disable on battery.

**Q: Will antivirus flag it?**
A: No. The .EXE is built by PyInstaller (trusted tool) and contains no malicious code.

**Q: How do I uninstall?**
A: Delete the folder! It's completely portable with no registry entries.

**Q: Can I run it minimized?**
A: Use Windows Shortcut and set "Run" to "Minimized" in properties.

**Q: Why does my mouse move slightly?**
A: That's the activity simulation (if -a flag enabled). Disable it with regular mode.

---

**Version:** 1.0.0
**Last Updated:** 2026
**Status:** Stable
