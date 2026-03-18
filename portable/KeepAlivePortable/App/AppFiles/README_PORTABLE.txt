================================================================================
KEEP-ALIVE WINDOWS PORTABLE v2.0.0
A lightweight Windows utility to prevent system sleep and keep Teams Active
================================================================================

QUICK START
===========
1. Double-click: launcher.bat
2. Choose your interface (CLI, GUI, Tray, or API)
3. Start using Keep-Alive!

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

"Application not found" or "Cannot find Python":
  → Use the executable versions (keepalive.exe, etc.)
  → No Python installation needed!

"Teams still shows Away":
  → Make sure to use the -a flag for activity simulation
  → CLI: keepalive.exe -d 1h -a
  → GUI/Tray: Enable "Activity Simulation" checkbox

"PC still sleeps":
  → Verify the Keep-Alive window is open and shows "ACTIVE"
  → Check that you haven't pressed Ctrl+C
  → Try: keepalive.exe -d 1h

More help: See README.md in the Other/Source/ folder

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
