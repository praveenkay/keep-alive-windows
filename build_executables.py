#!/usr/bin/env python3
"""
Build script to create standalone .exe files for all Keep-Alive components
Note: Run this on Windows to build actual .exe files
"""

import subprocess
from pathlib import Path

def build_exe(script_name, exe_name, console=True):
    """Build a single executable"""
    print(f"\n{'='*60}")
    print(f"Building {exe_name}...")
    print('='*60)
    
    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed" if not console else "--console",
        "--name", exe_name.replace(".exe", ""),
        "--distpath", "./dist",
        "--workpath", "./build",
        "--specpath", "./build",
        "-y",
    ]
    
    cmd.append(script_name)
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"✓ Successfully built {exe_name}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to build {exe_name}")
        if e.stderr:
            print(e.stderr)
        return False

def main():
    # Ensure we're in the right directory
    if not Path("keepalive.py").exists():
        print("Error: keepalive.py not found. Run from project root.")
        return
    
    # Create dist directory if it doesn't exist
    Path("dist").mkdir(exist_ok=True)
    
    builds = [
        ("keepalive.py", "keepalive.exe", True),
        ("keepalive_gui.py", "keepalive-gui.exe", False),
        ("keepalive_tray.py", "keepalive-tray.exe", False),
        ("keepalive_api.py", "keepalive-api.exe", True),
    ]
    
    results = {}
    for script, exe, console in builds:
        results[exe] = build_exe(script, exe, console=console)
    
    print(f"\n{'='*60}")
    print("Build Summary:")
    print('='*60)
    for exe, success in results.items():
        status = "✓ SUCCESS" if success else "✗ FAILED"
        print(f"{status}: {exe}")
    
    # List generated files
    print(f"\n{'='*60}")
    print("Generated Executables:")
    print('='*60)
    if Path("dist").exists():
        for file in sorted(Path("dist").glob("*.exe")):
            size_mb = file.stat().st_size / (1024 * 1024)
            print(f"  • {file.name} ({size_mb:.1f} MB)")

if __name__ == "__main__":
    main()
