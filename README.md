# Keep-Alive Windows

<div align="center">

![Keep-Alive Logo](logo.svg)

**A lightweight, portable Windows utility to prevent your system from sleeping and keep Microsoft Teams/Slack showing "Active"**

[![GitHub Release](https://img.shields.io/badge/Release-v2.0.0-blue)](https://github.com/praveenkay/keep-alive-windows/releases)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.7+-blue)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Windows-7%2B-blue)](https://www.microsoft.com/windows)
[![Status](https://img.shields.io/badge/Status-Stable-brightgreen)](https://github.com/praveenkay/keep-alive-windows)
[![Versions](https://img.shields.io/badge/Versions-v1.0%20|%20v1.1%20|%20v1.2%20|%20v2.0-blue)](https://github.com/praveenkay/keep-alive-windows/releases)

[🚀 Quick Start](#-quick-start) • [📚 Documentation](#-documentation) • [🔧 Installation](#-installation) • [💻 Usage](#-usage) • [🤝 Contributing](#-contributing)

</div>

---

## 📖 Overview

**Keep-Alive** is a powerful, portable Windows application that:

- ✅ **Prevents system sleep** - Keep your PC awake indefinitely or for specified durations
- ✅ **Keeps Teams/Slack "Active"** - Never show "Away" status due to inactivity
- ✅ **Optional activity simulation** - Realistic mouse movements and keyboard presses
- ✅ **Completely portable** - No installation, no registry changes, copy and run anywhere
- ✅ **Two versions** - Python version or standalone .EXE (no dependencies needed)
- ✅ **Professional logging** - Detailed activity logs for troubleshooting
- ✅ **Open source** - MIT licensed, fully transparent code

### Use Cases

- 🏢 **Remote Work** - Stay "Active" in Teams all day
- 📥 **Long Downloads** - Prevent sleep during transfers
- 🎨 **Rendering Tasks** - Keep system awake during processing
- 📞 **Video Meetings** - Maintain active status during calls
- 🔄 **Data Syncing** - Ensure backups complete without interruption
- 🖥️ **Server Maintenance** - Keep connections alive

---

## 🌟 Features

### Multiple Interface Options

#### 🖥️ Graphical User Interface (v1.1.0+)
- Professional tkinter-based GUI window
- Real-time progress display
- Duration controls with dropdown
- Activity simulation toggle
- One-click operation
- Live activity counter

#### 🔔 System Tray Integration (v1.2.0+)
- Quick access from taskbar
- Right-click context menu
- Visual status indicator
- Duration quick-selection
- Settings dialog
- Log file access

#### 🌐 Remote Control API (v2.0.0+)
- REST API for remote control
- HTTP endpoints for all operations
- API key authentication
- Real-time status monitoring
- Configuration management
- Built-in documentation

#### 💻 Command-Line Interface (v1.0.0+)
- Interactive menu mode
- Powerful command-line flags
- Batch script integration
- Automation support

### Core Functionality
- **System Sleep Prevention** - Uses Windows API for native integration
- **Duration Control** - Run for 30 minutes, 8 hours, or indefinitely
- **Deadline Scheduling** - Keep active until specific time (e.g., 5:00 PM)
- **Real-time Monitoring** - Watch remaining time and activities performed

### Activity Simulation (Optional)
- **Natural Mouse Movement** - Bézier curves that look organic
- **Keyboard Presses** - Discrete Shift key presses
- **Configurable Intervals** - Adjust frequency (30-300 seconds)
- **Intelligent Patterns** - Randomized to avoid detection

### Distribution
- **Portable Application** - Copy and run anywhere, no installation
- **Python Version** - Requires Python 3.7+ and pyautogui
- **.EXE Version** - Standalone executable, no dependencies
- **Build Tools** - One-click .EXE creation with build_exe.bat

---

## 🚀 Quick Start

### ⚠️ Windows 11 Users - Important!

This app requires **Python 3.7+** installed on your system.

**If you're getting an error:** "This app can't run on your PC" or "Unable to validate publisher"

**Quick Fix:**
1. Install Python: https://www.python.org/downloads/
2. During installation, **CHECK "Add Python to PATH"**
3. Restart your computer
4. Run the launcher again

Python is FREE and takes just a few minutes to install.

### 30-Second Setup

```bash
# 1. Make sure Python is installed (see above for Windows 11)
# 2. Extract the KeepAlive-Portable folder
# 3. Double-click: KeepAlivePortable/launcher.bat
# 4. Choose your interface (CLI, GUI, Tray, or API)
# 5. Done! Your PC is now active 🎉
```

### Command Examples

```bash
# Keep active for 1 hour with Teams activity
start.bat -d 1h -a

# Until 5 PM with activity simulation
start.bat -c 17:00 -a

# 8-hour work day (just sleep prevention)
start.bat -d 8h

# Interactive mode (choose options)
start.bat

# Prevent sleep indefinitely
start.bat
```

---

## 📦 Installation

### ⭐ Option 1: Portable App (Recommended)

**Best for:** Most users, especially Windows 11

**Requirements:**
- Windows 7 or later
- Python 3.7+ (free, from python.org)
- 30 MB disk space

**Steps:**
1. **Install Python** (if not already installed)
   - Download: https://www.python.org/downloads/
   - During installation, CHECK "Add Python to PATH"
   - Restart your computer

2. **Download Portable App**
   - Go to: https://github.com/praveenkay/keep-alive-windows/releases
   - Download: `KeepAlive-Portable-v2.0.0.zip`
   - Extract to any folder

3. **Run the Launcher**
   - Double-click: `KeepAlivePortable/launcher.bat`
   - Choose your interface
   - That's it!

**Includes:** CLI, GUI, System Tray, and REST API

### Option 2: Source Code (Python Scripts)

**Best for:** Developers, advanced users

**Requirements:**
- Windows 7 or later
- Python 3.7+
- Git (optional)

**Steps:**
```bash
# Clone the repository
git clone https://github.com/praveenkay/keep-alive-windows.git
cd keep-alive-windows

# Run directly with Python
python keepalive.py -d 1h -a
# Or use GUI
python keepalive_gui.py
# Or use System Tray
python keepalive_tray.py
# Or use REST API
python keepalive_api.py
```

### Option 3: Build Your Own .EXE

**Best for:** Users who want standalone executables

**Requirements:**
- Windows 7 or later
- Python 3.7+
- 10-15 minutes build time

**Steps:**
1. Clone the repository (see Option 2)
2. Read: `BUILD_FOR_WINDOWS.md`
3. Run: `python build_executables.py`
4. Use the .EXE files from the `dist/` folder

**Benefits:** Standalone .exe files, no Python needed after building

### Troubleshooting Installation

**"Python is not found"**
- Install from: https://www.python.org/downloads/
- Make sure to check "Add Python to PATH"
- Restart your computer after installing
- Verify: Open Command Prompt and type `python --version`

**"This app can't run on your PC" (Windows 11)**
- This means you need to install Python first
- See "Install Python" step above
- The launcher will automatically use Python scripts instead

**"SmartScreen blocked this app"**
- Click "More info" → "Run anyway"
- Or install Python and use the Python version instead

---

## 💻 Usage

### Interactive Mode (Beginner-Friendly)

```bash
start.bat
```

Then choose:
```
1. Keep awake for specific duration
   Enter: 1h, 30m, 2h30m, 8h, etc.

2. Keep awake until specific time
   Enter: 17:00 or 5:30pm

3. Keep awake indefinitely
   Runs until you press Ctrl+C

4. With or without activity simulation
   Yes = Teams shows Active
   No = Just prevents sleep
```

### Command-Line Mode (Advanced)

#### Duration-Based
```bash
# 1 hour with activity
start.bat -d 1h -a

# 30 minutes without activity
start.bat -d 30m

# Complex duration
start.bat -d 2h30m -a
```

#### Time-Based
```bash
# Until 5:00 PM
start.bat -c 17:00 -a

# Until 5:30 PM
start.bat -c 17:30 -a
```

#### Options
```bash
-d <duration>     Duration: 1h, 30m, 2h30m, etc.
-c <time>         Until time: 17:00, 5:30pm
-a                Enable activity simulation (mouse/keyboard)
-i <seconds>      Activity interval: 30-300 seconds
--log <path>      Custom log file location
--version         Show version
```

### Integration Examples

#### Windows Shortcut
1. Right-click `start.bat` → Create Shortcut
2. Right-click shortcut → Properties
3. Set Target: `C:\path\to\start.bat -d 8h -a`
4. Click OK
5. Double-click to run with pre-configured settings

#### Windows Task Scheduler
```batch
# Create scheduled task (run as Administrator)
schtasks /create /tn "KeepAlive\WorkDay" ^
  /tr "C:\path\to\start.bat -d 9h -a" ^
  /sc daily /st 09:00
```

#### PowerShell Automation
```powershell
# Run Keep-Alive before starting Teams
Start-Process "C:\path\to\start.bat" -ArgumentList "-d 8h -a"
Start-Sleep -Seconds 5
Start-Process "C:\Program Files\Microsoft\Teams\current\Teams.exe"
```

---

## 📚 Documentation

Comprehensive documentation is included:

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [00_START_HERE.txt](00_START_HERE.txt) | Quick overview & setup | 3 min |
| [GETTING_STARTED.md](GETTING_STARTED.md) | Beginner's guide | 5 min |
| [QUICK_START.md](QUICK_START.md) | Common scenarios & examples | 5 min |
| [README.md](README.md) | Complete reference | 30 min |
| [ADVANCED_SETUP.md](ADVANCED_SETUP.md) | Automation & scheduling | 1 hour |
| [REPO_ANALYSIS.md](REPO_ANALYSIS.md) | Technical deep dive | 30 min |

---

## 🔧 Installation & Uninstallation

### Installation

**Method 1: Direct Download**
```bash
# Download ZIP from GitHub
# Extract to desired location
# Double-click start.bat
```

**Method 2: Git Clone**
```bash
git clone https://github.com/praveenkay/keep-alive-windows.git
cd keep-alive-windows
start.bat
```

**Method 3: Portable via USB**
```bash
# Copy the folder to USB drive
# Plug into any Windows PC
# Double-click start.bat
# No installation needed!
```

### Uninstallation

Keep-Alive is completely portable with **zero installation footprint**:

```bash
# Simply delete the folder!
# That's it - completely clean!
```

**Optional: Remove log files**
```bash
# Log files stored in: %USERPROFILE%\.keepalive\
# Delete if you want (optional)
rmdir /s %USERPROFILE%\.keepalive\
```

**No registry changes | No system files modified | No cleanup needed**

---

## 🎯 Common Issues & Solutions

### "Python is not installed"
```bash
# Install from: https://www.python.org/downloads/
# Check "Add Python to PATH" during installation
# Restart and try again
```

### "pyautogui failed to install"
```bash
# Run this command:
python -m pip install pyautogui
```

### "Teams still shows Away"
```bash
# Make sure to use the -a flag:
start.bat -d 1h -a
# Without -a, activity simulation is disabled
```

### "PC still sleeps"
```bash
# Verify Keep-Alive window is open and shows "ACTIVE"
# Check you didn't press Ctrl+C
# Try: start.bat -d 1h
```

See [ADVANCED_SETUP.md](ADVANCED_SETUP.md) for more troubleshooting.

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| **Startup Time** | <1 second |
| **Memory Usage** | 20-40 MB (Python), 5-10 MB (.EXE) |
| **CPU Usage** | <1% when idle |
| **Network** | None (completely local) |
| **Disk I/O** | Minimal (logging only) |
| **Power Impact** | Prevents sleep (intentional) |

---

## 🔐 Security & Privacy

✅ **Security Features**
- Open source code - fully transparent
- No internet connection required (except first setup)
- No data collection or telemetry
- No malware, trojans, or spyware
- Uses only standard Windows APIs
- MIT licensed

✅ **Privacy**
- All operations are local
- Log file stored in user directory
- No cloud synchronization
- No account creation needed
- No tracking or analytics

✅ **Reversibility**
- No system file modifications
- No registry changes
- No permanent installation
- Simply delete to remove completely

---

## 📜 Attribution & Credits

This project is a **Python port** of the excellent [keep-alive](https://github.com/stigoleg/keep-alive) project by **Stig Ole Grønn**.

### Original Project
- **Author:** Stig Ole Grønn
- **Repository:** https://github.com/stigoleg/keep-alive
- **License:** MIT
- **Language:** Go

### This Windows Edition
- **Port to:** Python
- **Enhancements:** Windows-specific optimizations, .EXE building, comprehensive documentation
- **License:** MIT (same as original)

---

## 📝 License

This project is licensed under the **MIT License** - see [LICENSE](LICENSE) file for details.

You are free to:
- ✅ Use for personal or commercial purposes
- ✅ Modify and distribute
- ✅ Fork and create variations
- ✅ Include in your own projects

You must:
- ✅ Include original license notice
- ✅ Include copyright notice

---

## 🤝 Contributing

Contributions are welcome! Whether it's bug reports, feature requests, or code improvements.

### How to Contribute

1. **Report Issues**
   ```bash
   # GitHub Issues page
   # Describe the problem with steps to reproduce
   ```

2. **Suggest Features**
   ```bash
   # GitHub Discussions
   # Share your ideas
   ```

3. **Submit Code**
   ```bash
   # Fork the repository
   # Create a feature branch
   # Submit a pull request
   ```

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

---

## 🗣️ Community

- **Issues:** Report bugs and problems
- **Discussions:** Share ideas and feedback
- **Releases:** Download pre-built .EXE files
- **Sponsorship:** Support the development

---

## 📞 Support

**For Issues:**
1. Check [README.md](README.md) Troubleshooting section
2. Check [ADVANCED_SETUP.md](ADVANCED_SETUP.md)
3. Review [GETTING_STARTED.md](GETTING_STARTED.md)
4. Open a GitHub Issue
5. Check the log file: `%USERPROFILE%\.keepalive\keepalive.log`

**External Resources:**
- [Original keep-alive project](https://github.com/stigoleg/keep-alive)
- [Python Documentation](https://docs.python.org/)
- [Windows Task Scheduler Guide](https://docs.microsoft.com/en-us/windows/desktop/taskschd/task-scheduler-start-page)

---

## 🎯 Roadmap

- [x] Core keep-alive functionality (v1.0.0)
- [x] Activity simulation (v1.0.0)
- [x] Command-line interface (v1.0.0)
- [x] Logging system (v1.0.0)
- [x] Build .EXE tool (v1.0.0)
- [x] GUI interface (v1.1.0)
- [x] System tray integration (v1.2.0)
- [x] Remote control API (v2.0.0)
- [ ] Webhook support (v2.1.0 - planned)
- [ ] Docker support (v2.2.0 - planned)
- [ ] Mobile app (v3.0.0 - planned)
- [ ] Web dashboard (v3.1.0 - planned)

---

## 📈 Statistics

- **Lines of Code:** ~600 (Python)
- **Files:** 14 total
- **Documentation:** 7,000+ words
- **Package Size:** 116 KB (portable)
- **Binary Size:** 5-10 MB (.EXE)
- **Installation Size:** 0 MB (portable, no install)

---

## ⭐ Star History

If you find this useful, please consider giving it a ⭐ to help others discover it!

---

## 📧 Contact

For questions or feedback:
- 🐛 [Report Issues](https://github.com/praveenkay/keep-alive-windows/issues)
- 💬 [Discussions](https://github.com/praveenkay/keep-alive-windows/discussions)
- 📝 [Pull Requests](https://github.com/praveenkay/keep-alive-windows/pulls)

---

<div align="center">

### Made with ❤️ for the Windows community

**[Back to Top](#keep-alive-windows)**

</div>

---

**Version:** 1.0.0
**Last Updated:** 2026-03-18
**Status:** Stable ✅
**License:** MIT
**Original Creator Credit:** Stig Ole Grønn ([keep-alive](https://github.com/stigoleg/keep-alive))
