# Keep-Alive Portable Windows App - Complete Index

A comprehensive index of all files and documentation.

## 📦 Package Contents

### Executable & Core Files

| File | Purpose | When to Use |
|------|---------|------------|
| **start.bat** | Main launcher | Always! Double-click to start |
| **keepalive.py** | Main application | For viewing/editing the code |
| **requirements.txt** | Python dependencies | For manual setup |
| **install_dependencies.bat** | Auto-install dependencies | If setup fails |
| **build_exe.bat** | Build standalone .exe | To create standalone executable |

### Documentation Files

| File | Length | Best For | Read If |
|------|--------|----------|---------|
| **GETTING_STARTED.md** | Beginner | Your first time using Keep-Alive | You're new to the tool |
| **QUICK_START.md** | 5 min read | Common scenarios & quick commands | You want fast examples |
| **README.md** | Complete | Full feature reference & help | You need complete documentation |
| **ADVANCED_SETUP.md** | 20+ min | Automation & scheduling | You want to automate running |
| **REPO_ANALYSIS.md** | Technical | GitHub repo breakdown & code analysis | You're curious about the code |
| **examples.bat** | Interactive | Common usage examples | You want interactive menu |
| **LICENSE** | Legal | Copyright & permissions | You need licensing info |

### Helper Scripts

| File | Purpose |
|------|---------|
| **examples.bat** | Interactive menu of common scenarios |
| **install_dependencies.bat** | Auto-install Python packages |

---

## 🗺️ Navigation Guide

### "I'm brand new, where do I start?"
1. Read: **GETTING_STARTED.md** (5 min)
2. Run: Double-click **start.bat**
3. Done! You're using Keep-Alive

### "Show me examples of how to use this"
1. Read: **QUICK_START.md** (5 min)
2. Run: **examples.bat** (interactive menu)
3. Choose a scenario and run it

### "I want the full documentation"
→ Read: **README.md** (comprehensive, 30 min)

### "I want to automate this"
→ Read: **ADVANCED_SETUP.md** (scheduling, automation, integration)

### "I'm curious about the code"
→ Read: **REPO_ANALYSIS.md** (technical deep dive)

### "I just want to run it"
→ Double-click: **start.bat**

---

## 📊 File Summary

### Total Files: 12
- **Batch Scripts:** 5 (start.bat, build_exe.bat, install_dependencies.bat, examples.bat, etc.)
- **Python Code:** 1 (keepalive.py ~600 lines)
- **Documentation:** 6 (guides, analysis, README)
- **Config:** 2 (requirements.txt, LICENSE)

### Total Documentation: ~15,000+ words
- README.md: ~3,500 words
- ADVANCED_SETUP.md: ~4,000 words
- GETTING_STARTED.md: ~2,000 words
- QUICK_START.md: ~1,500 words
- REPO_ANALYSIS.md: ~3,500 words

---

## 🎯 Quick Decision Tree

```
Do you want to...

START USING IT NOW?
└─→ Double-click start.bat

LEARN HOW TO USE IT?
├─→ 5 min intro? → Read GETTING_STARTED.md
├─→ Examples? → Read QUICK_START.md or run examples.bat
└─→ Full guide? → Read README.md

AUTOMATE IT?
└─→ Read ADVANCED_SETUP.md

BUILD A STANDALONE .EXE?
└─→ Double-click build_exe.bat

UNDERSTAND THE CODE?
└─→ Read REPO_ANALYSIS.md
└─→ Open keepalive.py in text editor

TROUBLESHOOT ISSUES?
├─→ Check README.md → Troubleshooting section
├─→ Check log file: %USERPROFILE%\.keepalive\keepalive.log
└─→ Run install_dependencies.bat

CREATE A CUSTOM VERSION?
└─→ Edit keepalive.py
└─→ Change values like ACTIVITY_INTERVAL
└─→ Run build_exe.bat to create new .exe
```

---

## 📚 Documentation Levels

### Level 1: Beginner (5-10 minutes)
- **Files:** GETTING_STARTED.md, QUICK_START.md
- **Goal:** Get it running
- **Outcome:** You can use Keep-Alive for your needs

### Level 2: Intermediate (30 minutes)
- **Files:** README.md, examples.bat
- **Goal:** Master all features
- **Outcome:** You understand all options and features

### Level 3: Advanced (1-2 hours)
- **Files:** ADVANCED_SETUP.md
- **Goal:** Automate and integrate
- **Outcome:** Keep-Alive runs automatically for your workflow

### Level 4: Expert (2+ hours)
- **Files:** REPO_ANALYSIS.md, keepalive.py
- **Goal:** Customize and extend
- **Outcome:** Custom version built for specific needs

---

## 🔑 Key Concepts

### Basic Usage
```
start.bat                    # Interactive mode
start.bat -d 1h -a          # 1 hour with activity
start.bat -c 17:00 -a       # Until 5 PM with activity
```

### What "Activity Simulation" Means
- With `-a`: Mouse moves and keyboard presses (Teams sees activity)
- Without `-a`: Just prevents sleep (clean, no visible activity)

### Duration Formats
- `1h` = 1 hour
- `30m` = 30 minutes
- `2h30m` = 2 hours 30 minutes
- No limit = runs until you press Ctrl+C

### Time Format
- `17:00` = 5:00 PM (24-hour format)
- `5:30pm` = 5:30 PM (12-hour format with am/pm)

---

## 🚀 Recommended Reading Order

**For most users:**
1. GETTING_STARTED.md (5 min)
2. QUICK_START.md (5 min)
3. Then use it!

**For power users:**
1. GETTING_STARTED.md
2. QUICK_START.md
3. README.md
4. ADVANCED_SETUP.md

**For developers:**
1. GETTING_STARTED.md
2. README.md
3. REPO_ANALYSIS.md
4. Read keepalive.py
5. Build custom version

---

## 📊 Features by Category

### Basic Features
- ✓ Prevent system sleep
- ✓ Run for specific duration
- ✓ Run until specific time
- ✓ Interactive mode
- ✓ Command-line arguments

### Activity Simulation
- ✓ Mouse movement (Bézier curves)
- ✓ Mouse jitter (tiny movements)
- ✓ Keyboard presses (Shift key)
- ✓ Configurable interval
- ✓ Realistic pattern generation

### Advanced Features
- ✓ Idle time detection
- ✓ Detailed logging
- ✓ Real-time status display
- ✓ Windows API integration
- ✓ Cross-platform compatible

### Automation Features
- ✓ Command-line options
- ✓ Scheduled task integration
- ✓ Windows Scheduler support
- ✓ PowerShell automation
- ✓ Batch script integration

### Distribution
- ✓ Python version (requires Python 3.7+)
- ✓ Standalone .EXE (no dependencies)
- ✓ Portable (no installation)
- ✓ No registry changes

---

## 🎓 Learning Outcomes

After using Keep-Alive, you'll know:
- [ ] How to prevent Windows sleep
- [ ] How to simulate user activity
- [ ] How to use command-line tools
- [ ] How to create batch scripts
- [ ] How to automate Windows tasks
- [ ] How to schedule tasks
- [ ] How Python systems work
- [ ] How Windows APIs work

---

## 🔧 Customization Points

Easy modifications to keepalive.py:
```python
ACTIVITY_INTERVAL = 50          # Change activity frequency
MOUSE_MOVE_DISTANCE = 3         # Change mouse movement distance
VERSION = "1.0.0"               # Update version
```

More complex modifications:
- Add new activity simulation methods
- Change logging behavior
- Add configuration file support
- Integrate with external services

---

## 📞 Support Resources

**For Questions About:**
- **Usage** → Check README.md Troubleshooting
- **Features** → Check QUICK_START.md Examples
- **Automation** → Check ADVANCED_SETUP.md
- **Code** → Check REPO_ANALYSIS.md
- **Getting Started** → Check GETTING_STARTED.md

**External Resources:**
- Original project: https://github.com/stigoleg/keep-alive
- Python docs: https://www.python.org/
- Windows Task Scheduler: Press Win+R, type taskschd.msc

---

## 📦 Distribution

This entire folder is portable:
- Copy to USB drive
- Email to colleague
- Share with team
- Works anywhere without installation

To create standalone .EXE:
- Run `build_exe.bat`
- Copy `dist/keepalive.exe` anywhere
- No Python required!

---

## ⭐ Top Tips

1. **First time?** → Read GETTING_STARTED.md
2. **Need examples?** → Run examples.bat
3. **Want automation?** → Follow ADVANCED_SETUP.md
4. **Build .EXE?** → Double-click build_exe.bat
5. **Curious about code?** → Read REPO_ANALYSIS.md
6. **Check status?** → Look at keepalive.log
7. **Share with others?** → Copy entire folder
8. **Customize?** → Edit keepalive.py and rebuild

---

## 📋 Checklist for First Use

- [ ] Extract the zip file
- [ ] Open the folder
- [ ] Double-click start.bat
- [ ] Choose your scenario (duration or time)
- [ ] Choose activity simulation (y/n)
- [ ] See "KEEP-ALIVE ACTIVE" message
- [ ] Verify PC doesn't sleep
- [ ] Check Teams/Slack for "Active" status
- [ ] Press Ctrl+C when done
- [ ] Read QUICK_START.md for more options

---

## 🎉 You're All Set!

Everything you need is here. Pick a document and start:
- Want to use it? → GETTING_STARTED.md
- Want examples? → QUICK_START.md
- Want everything? → README.md
- Want automation? → ADVANCED_SETUP.md
- Want technical details? → REPO_ANALYSIS.md

Good luck! 🚀

---

**Keep-Alive v1.0.0** | Portable Windows Edition
**Repository:** https://github.com/stigoleg/keep-alive
**Last Updated:** 2026-03-18
