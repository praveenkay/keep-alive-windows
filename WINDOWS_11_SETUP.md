# Keep-Alive Windows - Windows 11 Setup Guide

If you're getting errors like:
- "This app can't run on your PC"
- "Unable to validate the publisher"

This guide will fix it! 🎯

## The Problem

Windows 11 has stricter security checks that may block the app. **The solution is simple: Install Python.**

## Solution: Install Python (5 minutes)

### Step 1: Download Python

1. Go to: https://www.python.org/downloads/
2. Click the big yellow "Download Python 3.12.x" button
3. Save the installer to your Downloads folder

### Step 2: Install Python

1. **Open** the downloaded installer (python-3.12.x.exe)
2. **IMPORTANT:** Check the box that says "Add Python to PATH"
   ```
   ☑️ Add Python 3.12 to PATH
   ```
3. Click "Install Now"
4. Wait for installation to complete (2-3 minutes)
5. Click "Close" when done

### Step 3: Restart Your Computer

This is important! Python won't work until you restart.

1. Restart Windows
2. Wait for it to fully boot

## Step 4: Run Keep-Alive

### Using Portable App

1. Download: `KeepAlive-Portable-v2.0.0.zip` from releases
2. Extract the ZIP file
3. **Double-click:** `KeepAlivePortable/launcher.bat`
4. Select your interface and press Enter
5. Done! ✅

### Or Using Python Scripts Directly

1. Download the repository from GitHub
2. Open Command Prompt (Windows key + R, type `cmd`)
3. Navigate to the folder:
   ```bash
   cd C:\Users\YourName\Downloads\keep-alive-windows
   ```
4. Run:
   ```bash
   python keepalive.py -d 1h -a
   ```

## Verify Python Is Installed

Not sure if Python is installed? Check:

1. Open Command Prompt (Windows key + R, type `cmd`)
2. Type: `python --version`
3. Press Enter

**Expected output:**
```
Python 3.12.0
```

If you see the version number, Python is installed! ✅

If you get "python is not recognized", go back to Step 2 and make sure you checked "Add Python to PATH".

## Interfaces

Once Python is installed, you can use any interface:

### 1. CLI (Command-Line)
```bash
python keepalive.py -d 1h -a
```

### 2. GUI (Graphical Interface)
```bash
python keepalive_gui.py
```

### 3. System Tray
```bash
python keepalive_tray.py
```

### 4. REST API
```bash
python keepalive_api.py
```

## Troubleshooting

### "Still getting the error"

**Solution:** Try these steps:

1. Completely uninstall Python
   - Open Settings → Apps → Apps & features
   - Search for "Python"
   - Click and "Uninstall"

2. Restart your computer

3. Install Python again using the steps above
   - **Make absolutely sure** to check "Add Python to PATH"

4. Restart again

5. Try running the launcher again

### "python command not found in Command Prompt"

This means Python wasn't added to PATH.

1. Uninstall Python (see above)
2. Reinstall and **CHECK "Add Python to PATH"**
3. Restart
4. Try again

### "ModuleNotFoundError: No module named 'pyautogui'"

The launcher.bat should auto-install this. If not:

1. Open Command Prompt
2. Run:
   ```bash
   pip install -r requirements.txt
   ```

### "Port 5000 is already in use" (REST API)

Another app is using that port:

1. Either stop the other app
2. Or edit `keepalive_api.py` and change the port number

## Need More Help?

- **GitHub Issues:** https://github.com/praveenkay/keep-alive-windows/issues
- **GitHub Discussions:** https://github.com/praveenkay/keep-alive-windows/discussions
- **Main README:** README.md

## Quick Reference

| Issue | Solution |
|-------|----------|
| "This app can't run" | Install Python from python.org |
| SmartScreen warning | Click "More info" → "Run anyway" |
| "python not found" | Reinstall Python, check "Add to PATH" |
| Missing packages | Run `pip install -r requirements.txt` |
| GUI doesn't open | Make sure Python is installed and restarted |
| Tray icon doesn't appear | Install Pillow: `pip install pystray Pillow` |
| API won't start | Check port 5000 isn't already used |

## Summary

1. ✅ Install Python from https://www.python.org/downloads/
2. ✅ Check "Add Python to PATH" during installation
3. ✅ Restart your computer
4. ✅ Run launcher.bat or Python script
5. ✅ Keep-Alive is working!

That's it! Enjoy! 🚀
