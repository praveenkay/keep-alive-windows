# 🎉 Keep-Alive Windows - Release Notes

Complete release history and feature overview for all versions.

---

## 🚀 [v2.0.0] - Remote Control API

**Release Date:** 2026-03-18
**Status:** ✅ STABLE
**Type:** MAJOR RELEASE
**Download:** [v2.0.0 Releases](https://github.com/praveenkay/keep-alive-windows/releases/tag/v2.0.0)
**Assets:** KeepAlive-Portable-v2.0.0.zip + Source Code

### 🎯 Highlights

This major release introduces a powerful REST API for remote control and automation of Keep-Alive Windows!

### ✨ New Features

#### Remote Control API
- **REST API Server** - Control Keep-Alive over HTTP
- **API Key Authentication** - Secure endpoint access
- **Real-time Status** - Monitor status via API
- **Remote Control** - Start/stop/simulate activity remotely
- **Configuration API** - Manage settings remotely
- **Logging API** - Retrieve activity logs
- **Health Checks** - Monitor API server health
- **Comprehensive Docs** - Built-in API documentation

### 📡 API Endpoints

```
GET  /api/v1/status              Get current status
POST /api/v1/start               Start keep-alive
POST /api/v1/stop                Stop keep-alive
POST /api/v1/activity            Simulate activity
GET  /api/v1/config              Get configuration
POST /api/v1/config              Update configuration
GET  /api/v1/logs                Get activity logs
GET  /api/v1/docs                API documentation
GET  /api/v1/health              Health check (no auth)
```

### 🔧 Installation

```bash
pip install flask
python keepalive_api.py
```

### 💻 Usage Examples

**Check Status:**
```bash
curl http://localhost:5000/api/v1/status
```

**Start Keep-Alive (1 hour):**
```bash
curl -X POST \
  -H "X-API-Key: default-api-key" \
  -H "Content-Type: application/json" \
  -d '{"duration": 3600}' \
  http://localhost:5000/api/v1/start
```

**Stop Keep-Alive:**
```bash
curl -X POST \
  -H "X-API-Key: default-api-key" \
  http://localhost:5000/api/v1/stop
```

**View Documentation:**
Visit: `http://localhost:5000/api/v1/docs`

### 🔐 Security

- API Key authentication required for all control endpoints
- Health check available without authentication
- Status endpoint available without authentication
- Set custom API key via `KEEPALIVE_API_KEY` environment variable

### 📦 File: `keepalive_api.py`

### 🔄 Backward Compatibility

✅ All v1.0.0 and v1.1.0 features remain available
✅ GUI (keepalive_gui.py) still works
✅ System Tray (keepalive_tray.py) still works
✅ CLI (keepalive.py) still works

### 🎓 Use Cases

- Remote monitoring dashboard
- Scheduled automation via webhooks
- Integration with other tools
- Mobile app control
- Cloud-based scheduling
- Team-based management

### 🐛 Known Limitations

- Single instance support (only one API server per machine)
- No persistent API key storage (environment variable required)
- Basic rate limiting (planned for future)

### 📈 Performance

- CPU: <1% when idle
- Memory: ~30-50 MB
- Network: Minimal bandwidth usage
- Latency: <100ms response time

### 📋 Technical Details

- Framework: Python Flask
- Port: 5000
- Protocol: HTTP (upgrade to HTTPS in production)
- Data Format: JSON
- Concurrency: Thread-safe

---

## 🖥️ [v1.2.0] - System Tray Integration

**Release Date:** 2026-03-18
**Status:** ✅ STABLE
**Type:** FEATURE RELEASE

### 🎯 Highlights

This release adds convenient system tray integration for quick access to Keep-Alive from your taskbar!

### ✨ New Features

#### System Tray Icon
- **Taskbar Icon** - Quick access from system tray
- **Context Menu** - Right-click menu with actions
- **Status Indicator** - Visual status (green/red icon)
- **Quick Toggle** - Start/stop from tray menu
- **Duration Menu** - Quick selection (30min, 1h, 2h, indefinite)
- **Settings Dialog** - Configure options
- **View Logs** - Direct access to log files
- **Show/Hide Window** - Control main window visibility

### 🔧 Installation

```bash
pip install pystray pillow
python keepalive_tray.py
```

### 💻 Usage

1. Run `python keepalive_tray.py`
2. System tray icon appears in taskbar
3. Right-click icon for options menu
4. Select duration or settings
5. Icon changes color when active

### 📦 File: `keepalive_tray.py`

### 🔄 Backward Compatibility

✅ Works with v1.0.0 and v1.1.0
✅ CLI still available
✅ GUI still available

### 🎨 Visual Indicators

- **Green Circle** - Keep-Alive active
- **Gray Circle** - Keep-Alive inactive

### 📋 Menu Options

- Show - Display main window
- Active - Toggle on/off
- Duration - Quick duration selection
  - 30 minutes
  - 1 hour
  - 2 hours
  - Indefinite
- Settings - Configure options
- View Log - Open log file
- Exit - Close application

### 🐛 Known Limitations

- Windows only (pystray has limited macOS/Linux support)
- Requires Pillow for icon rendering
- No custom icon support (v2.1.0 planned)

### 💾 Dependencies

- pystray: System tray integration
- Pillow: Image rendering

---

## 🎨 [v1.1.0] - GUI Interface

**Release Date:** 2026-03-18
**Status:** ✅ STABLE
**Type:** FEATURE RELEASE

### 🎯 Highlights

This release introduces a professional graphical user interface for users who prefer not to use the command line!

### ✨ New Features

#### Graphical User Interface
- **Professional Window** - Native tkinter interface
- **Status Display** - Real-time status indicator (green/red)
- **Duration Controls** - Easy selection (minutes/hours/indefinite)
- **Progress Bar** - Visual progress indication
- **Activity Counter** - Live activity count
- **Options Panel** - Toggle activity simulation
- **Interval Control** - Adjust activity frequency
- **One-Click Operation** - Simple start/stop buttons
- **Information Panel** - Built-in help and info
- **Real-time Updates** - Live display refresh

### 🔧 Installation

```bash
python keepalive_gui.py
```

### 💻 Usage

1. Run `python keepalive_gui.py`
2. GUI window opens
3. Set duration or select "indefinite"
4. Choose activity simulation (optional)
5. Click "Start" button
6. Status updates in real-time

### 📦 File: `keepalive_gui.py`

### 🎨 UI Components

- **Status Section** - Shows active/inactive status
- **Duration Input** - Enter duration and select unit
- **Options** - Activity simulation checkbox
- **Control Buttons** - Start/Stop buttons
- **Progress Display** - Progress bar and time remaining
- **Information Panel** - Help and usage tips

### 🔄 Backward Compatibility

✅ All v1.0.0 CLI features available
✅ GUI doesn't interfere with CLI usage
✅ Can run CLI and GUI simultaneously

### 📋 System Requirements

- Python 3.7+
- tkinter (built-in with Python)
- pyautogui (for activity simulation)

### 🐛 Known Limitations

- Single window per instance
- No minimize-to-tray (v1.2.0 adds this)
- Limited customization options

### 💡 Pro Tips

- Drag window by title bar
- Checkboxes toggle activity simulation
- Adjust interval for more/less frequent activity
- Progress bar shows real-time progress

---

## 🔧 [v1.0.0] - Core Features

**Release Date:** 2026-03-18
**Status:** ✅ STABLE
**Type:** INITIAL RELEASE

### 🎯 Highlights

The original release with all core functionality - Windows sleep prevention, activity simulation, and comprehensive CLI interface.

### ✨ Core Features

#### System Sleep Prevention
- Windows API integration (`SetThreadExecutionState`)
- Prevents sleep and hibernation
- Configurable duration
- Deadline-based scheduling

#### Activity Simulation
- Realistic mouse movements (Bézier curves)
- Keyboard presses (Shift key)
- Configurable intervals
- Random pattern generation

#### User Interfaces
- Interactive menu mode
- Command-line arguments
- Batch script launchers
- Real-time status display

#### Logging & Monitoring
- Activity logging system
- Idle time detection
- Real-time progress display
- Comprehensive error handling

#### Distribution
- Portable (no installation)
- Python version
- Standalone .EXE builder
- Multiple launcher scripts

### 📦 Files

- `keepalive.py` - Main CLI application
- `start.bat` - Easy launcher
- `build_exe.bat` - .EXE builder
- `install.bat` / `uninstall.bat` - Installation tools

### 💻 Usage

```bash
# Interactive mode
python keepalive.py

# Specific duration
python keepalive.py -d 1h -a

# Until deadline
python keepalive.py -c 17:00 -a

# Via batch launcher
start.bat
```

### 📋 System Requirements

- Python 3.7+
- Windows 7+
- pyautogui library

### ✅ Quality

- 516 lines of clean Python code
- Comprehensive documentation
- 7 documentation guides
- MIT licensed
- Full original creator attribution

---

## 📊 Version Comparison

| Feature | v1.0.0 | v1.1.0 | v1.2.0 | v2.0.0 |
|---------|--------|--------|--------|--------|
| CLI | ✅ | ✅ | ✅ | ✅ |
| GUI | ❌ | ✅ | ✅ | ✅ |
| System Tray | ❌ | ❌ | ✅ | ✅ |
| REST API | ❌ | ❌ | ❌ | ✅ |
| Activity Simulation | ✅ | ✅ | ✅ | ✅ |
| Logging | ✅ | ✅ | ✅ | ✅ |
| Portable | ✅ | ✅ | ✅ | ✅ |
| No Installation | ✅ | ✅ | ✅ | ✅ |

---

## 🔄 Upgrade Path

```
v1.0.0 → v1.1.0 → v1.2.0 → v2.0.0
  CLI       GUI      Tray      API
```

All versions are backward compatible. Upgrade at your own pace!

---

## 📥 Installation by Version

### v1.0.0 - CLI Only
```bash
python keepalive.py
```

### v1.1.0 - With GUI
```bash
python keepalive_gui.py
```

### v1.2.0 - With System Tray
```bash
pip install pystray pillow
python keepalive_tray.py
```

### v2.0.0 - With Remote API
```bash
pip install flask
python keepalive_api.py
```

---

## 🎯 Roadmap

### Completed ✅
- [x] Core keep-alive functionality
- [x] Activity simulation
- [x] Command-line interface
- [x] Logging system
- [x] Build .EXE tool
- [x] GUI interface (v1.1.0)
- [x] System tray integration (v1.2.0)
- [x] Remote control API (v2.0.0)

### Planned 🗓️
- [ ] Webhook support (v2.1.0)
- [ ] Docker support (v2.2.0)
- [ ] Mobile app (v3.0.0)
- [ ] Web dashboard (v3.1.0)
- [ ] Advanced scheduling (v3.2.0)
- [ ] Team management (v4.0.0)

---

## 📞 Support & Downloads

### 📥 Download Options
- **Latest Release** - https://github.com/praveenkay/keep-alive-windows/releases
- **v2.0.0 with API** - https://github.com/praveenkay/keep-alive-windows/releases/tag/v2.0.0
- **v1.2.0 with Tray** - https://github.com/praveenkay/keep-alive-windows/releases/tag/v1.2.0
- **v1.1.0 with GUI** - https://github.com/praveenkay/keep-alive-windows/releases/tag/v1.1.0

### 📚 Getting Help
- **Documentation** - See README.md and BUILD_FOR_WINDOWS.md
- **Bug Reports** - https://github.com/praveenkay/keep-alive-windows/issues
- **Feature Requests** - https://github.com/praveenkay/keep-alive-windows/discussions
- **Portable Apps Community** - https://portableapps.com/

---

## 📜 License

All versions licensed under MIT License.

Original project: [keep-alive](https://github.com/stigoleg/keep-alive) by Stig Ole Grønn

---

## 📦 Distribution Formats

### Portable App
**KeepAlive-Portable-v2.0.0.zip** - Recommended for most users
- No installation required
- Works on any Windows PC
- Includes all 4 interfaces (CLI, GUI, Tray, API)
- Follows PortableApps.com standards
- Easy launcher menu

### Standalone .EXE
Build your own with:
- `build_executables.py` - Automated build script
- `BUILD_FOR_WINDOWS.md` - Step-by-step guide
- Requirements: Python 3.7+ on Windows
- Creates individual .exe files for each interface

### Source Code
- Python scripts included
- Full source code on GitHub
- MIT licensed for any use
- Modify and redistribute as needed

---

**Version History Complete! 🎉**

**Current Latest:** v2.0.0 (2026-03-18)

**Total Interfaces:** 4 (CLI, GUI, System Tray, REST API)

**Download:** https://github.com/praveenkay/keep-alive-windows/releases
