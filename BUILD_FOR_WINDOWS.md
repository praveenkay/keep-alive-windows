# Building Keep-Alive Windows .EXE Files

This guide explains how to build Windows .exe files from the Python source code.

## Prerequisites

You need to have these installed on your **Windows PC**:

1. **Python 3.7+**
   - Download from: https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"
   - Verify: Open Command Prompt and run `python --version`

2. **PyInstaller** (will be installed automatically)
   - OR install manually: `pip install pyinstaller`

3. **Required Python packages** (will be installed automatically)
   - pyautogui (for activity simulation)
   - flask (for API server)
   - pystray (for system tray)
   - Pillow (for tray icon)

## Building the .EXE Files

### Method 1: Using the Build Script (Easiest)

1. **Open Command Prompt** (Windows key + R, type `cmd`)
2. **Navigate to project directory:**
   ```bash
   cd C:\path\to\keep-alive-windows
   ```

3. **Run the build script:**
   ```bash
   python build_executables.py
   ```

4. **Wait for completion** (2-5 minutes depending on your PC)
   - Files will be created in: `dist/` directory
   - `dist/keepalive.exe` - CLI version
   - `dist/keepalive-gui.exe` - GUI version
   - `dist/keepalive-tray.exe` - System Tray version
   - `dist/keepalive-api.exe` - REST API version

### Method 2: Manual Build with PyInstaller

If you want to build individual executables:

```bash
# Install dependencies first
pip install pyinstaller pyautogui flask pystray Pillow

# Build each executable
pyinstaller --onefile --console --name keepalive keepalive.py
pyinstaller --onefile --windowed --name keepalive-gui keepalive_gui.py
pyinstaller --onefile --windowed --name keepalive-tray keepalive_tray.py
pyinstaller --onefile --console --name keepalive-api keepalive_api.py
```

## What Gets Built

Each .exe file is a complete, standalone executable that includes:
- Python runtime (built-in)
- All required dependencies
- Your script
- Required assets (logo.svg, etc.)

**File Sizes:**
- `keepalive.exe`: ~10-15 MB
- `keepalive-gui.exe`: ~12-17 MB
- `keepalive-tray.exe`: ~12-17 MB
- `keepalive-api.exe`: ~20-25 MB

## Troubleshooting

### "Python is not installed"
- Download from: https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation
- Restart Command Prompt after installing Python

### "pyinstaller: command not found"
```bash
pip install pyinstaller
```

### "Module not found" errors
```bash
# Install all required modules
pip install pyautogui flask pystray Pillow
```

### Build takes too long
- This is normal - first build can take 5-10 minutes
- Subsequent builds are faster (cached)

### Built .exe doesn't run
- Try running from Command Prompt to see error messages:
  ```bash
  cd dist
  keepalive.exe --version
  ```
- Check that all dependencies are installed:
  ```bash
  pip install pyautogui flask pystray Pillow
  ```

## Next Steps

1. **Test the built .exe files:**
   ```bash
   dist\keepalive.exe --version
   dist\keepalive-gui.exe
   dist\keepalive-tray.exe
   dist\keepalive-api.exe
   ```

2. **Create distributions:**
   - ZIP files for portable apps
   - Installer packages
   - Release packages

3. **Upload to GitHub:**
   - Put .exe files in releases
   - Create portable app packages
   - Add to PortableApps.com directory

## Additional Resources

- PyInstaller Documentation: https://pyinstaller.org/
- Python Packaging Guide: https://packaging.python.org/
- GitHub Releases: https://github.com/praveenkay/keep-alive-windows/releases

## Advanced Customization

You can customize the build by editing `build_executables.py`:

```python
# Add icon
cmd.extend(["--icon", "logo.ico"])

# Include additional data files
cmd.extend(["--add-data", "path/to/file:destination"])

# Set version information
cmd.extend(["--version-file", "version.txt"])
```

## For PortableApps.com Submission

1. Build the .exe files using this guide
2. Place in: `portable/KeepAlivePortable/App/AppFiles/`
3. Ensure `AppInfo.ini` is properly configured
4. Create a ZIP file: `KeepAlivePortable.paf.exe`
5. Submit to: https://portableapps.com/submit

---

**Questions?** Open an issue at: https://github.com/praveenkay/keep-alive-windows/issues
