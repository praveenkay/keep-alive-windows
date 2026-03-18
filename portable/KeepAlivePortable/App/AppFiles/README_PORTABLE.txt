================================================================================
KEEP-ALIVE WINDOWS PORTABLE v2.0.0
A lightweight Windows utility to prevent system sleep and keep Teams Active
================================================================================

⚠️  IMPORTANT - WINDOWS 11 USERS
================================
This portable app requires Python 3.7+ installed on your system.

IF YOU GET AN ERROR:
  "This app can't run on your PC" or "Unable to validate publisher"

SOLUTION:
  1. Install Python from: https://www.python.org/downloads/
  2. During installation, CHECK "Add Python to PATH"
  3. Restart your computer
  4. Run launcher.bat again

Python is FREE and takes 2-3 minutes to install.

QUICK START
===========
1. Install Python (if not already installed) - see above
2. Double-click: launcher.bat
3. Choose your interface (CLI, GUI, Tray, or API)
4. Select option and press Enter
5. Keep-Alive is running!

INTERFACES AVAILABLE
====================

1. CLI (Command-Line Interface)
   - Full control via command-line arguments
   - Best for automation and scripts
   - Run: keepalive.exe -h for help
   - Examples:
     keepalive.exe -d 1h -a
     keepalive.exe -c 17:00 -a

2. GUI (Graphical User Interface)
   - Professional graphical interface
   - Easy to use for beginners
   - Run: keepalive-gui.exe
   - Features: Progress bar, duration controls, activity counter

3. System Tray Integration
   - Runs in system taskbar
   - Right-click for quick options
   - Run: keepalive-tray.exe
   - Features: Quick duration selection, settings dialog

4. REST API Server
   - Remote control via HTTP
   - Perfect for automation and integration
   - Run: keepalive-api.exe
   - Starts on: http://localhost:5000
   - API Docs: http://localhost:5000/api/v1/docs

FEATURES
========
✓ Prevents system sleep indefinitely or for specified durations
✓ Keeps Teams/Slack showing "Active" status
✓ Realistic activity simulation (mouse movements, keyboard presses)
✓ Portable - no installation required
✓ No Python needed (executable version)
✓ Professional logging
✓ Open source and transparent (MIT Licensed)

REQUIREMENTS
============
- Windows 7 or later
- Administrator access not required
- No internet connection needed

TROUBLESHOOTING
===============

⚠️  "This app can't run on your PC" (Windows 11)
  Problem: The .exe file tries to run when Python should be used
  Solution: Install Python 3.7+ from https://www.python.org/downloads/
  → During installation, CHECK "Add Python to PATH"
  → The launcher.bat will automatically use Python scripts

❌ "Python is not installed or not found"
  Problem: Python is not in your PATH
  Solution 1: Install Python from https://www.python.org/downloads/
    → Check "Add Python to PATH" during installation
    → Restart your computer after installing
  Solution 2: Verify Python is installed
    → Open Command Prompt (Windows key + R, type cmd)
    → Type: python --version
    → You should see Python 3.7 or later

⚠️  "Unable to validate the publisher" (Windows 11 SmartScreen)
  Problem: Windows doesn't recognize the application
  Solution: Click "More info" → "Run anyway"
  → Or install Python and use the Python version instead

❌ "Teams still shows Away"
  Solution: Use activity simulation
  → CLI: python keepalive.py -d 1h -a
  → GUI: Enable "Activity Simulation" toggle
  → Tray: Check "Activity Simulation" option

❌ "PC still sleeps"
  Problem: Keep-Alive may have stopped
  Solution:
  → Make sure the launcher window is still open
  → Check you didn't press Ctrl+C
  → Try: python keepalive.py -d 8h

❌ "Required packages not found" (pystray, flask, etc.)
  Solution: The launcher.bat will auto-install these
  → For System Tray: requires pystray and Pillow
  → For REST API: requires flask
  → Internet connection needed for first run only

❌ "Port 5000 already in use" (REST API)
  Problem: Another app is using port 5000
  Solution: Change the API port in keepalive_api.py line 15
    or stop the other application using port 5000

✓ Getting More Help
  → Check README.md in Other/Source/ folder
  → Visit: https://github.com/praveenkay/keep-alive-windows
  → Report issues: https://github.com/praveenkay/keep-alive-windows/issues

USAGE EXAMPLES
==============

Keep Active for 1 Hour:
  CLI: keepalive.exe -d 1h -a
  GUI: Select 1h duration and toggle Activity Simulation ON

Keep Active Until 5:00 PM:
  CLI: keepalive.exe -c 17:00 -a
  GUI: Select "Until specific time" and enter 5:00 PM

Keep Active Indefinitely:
  CLI: keepalive.exe (press Ctrl+C to stop)
  GUI: Select "Indefinite" duration

UNINSTALLATION
==============
Simply delete the KeepAlivePortable folder!
No registry changes, no system files modified, completely clean removal.

LICENSE
=======
This project is licensed under the MIT License.
Original project: https://github.com/stigoleg/keep-alive by Stig Ole Grønn
This Windows Edition: https://github.com/praveenkay/keep-alive-windows

SUPPORT
=======
For issues, questions, or feedback:
https://github.com/praveenkay/keep-alive-windows/issues
https://github.com/praveenkay/keep-alive-windows/discussions

Version: 2.0.0
Last Updated: 2026-03-18
Status: Stable ✓
================================================================================
