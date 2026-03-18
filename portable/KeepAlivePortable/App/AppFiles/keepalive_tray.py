#!/usr/bin/env python3
"""
Keep-Alive Windows - System Tray Version
System tray integration for Keep-Alive utility
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import sys
import ctypes
from pathlib import Path
import pyautogui

# Try to import pystray for system tray (optional)
try:
    from pystray import Icon, Menu, MenuItem
    from PIL import Image, ImageDraw
    HAS_PYSTRAY = True
except ImportError:
    HAS_PYSTRAY = False
    print("Note: pystray not installed. System tray features limited.")
    print("Install with: pip install pystray pillow")


class KeepAliveWithTray:
    """Keep-Alive with system tray integration"""

    def __init__(self):
        self.active = False
        self.start_time = None
        self.duration = None
        self.activities_count = 0
        self.activity_thread = None

        # Create main window (hidden by default)
        self.root = tk.Tk()
        self.root.withdraw()
        self.root.title("Keep-Alive Windows - System Tray")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # Setup system tray if available
        if HAS_PYSTRAY:
            self.setup_tray()

        # Start update loop
        self.update_status()

    def create_tray_icon(self):
        """Create a simple tray icon"""
        if not HAS_PYSTRAY:
            return None

        # Create image
        size = (64, 64)
        image = Image.new('RGB', size, color='white')
        draw = ImageDraw.Draw(image)

        # Draw icon
        if self.active:
            # Green circle for active
            draw.ellipse([10, 10, 54, 54], fill='green', outline='darkgreen')
            draw.text((20, 20), "KA", fill='white')
        else:
            # Gray circle for inactive
            draw.ellipse([10, 10, 54, 54], fill='gray', outline='darkgray')
            draw.text((20, 20), "KA", fill='white')

        return image

    def setup_tray(self):
        """Setup system tray integration"""
        if not HAS_PYSTRAY:
            return

        menu = Menu(
            MenuItem("Show", self.show_window),
            MenuItem("Active: OFF", self.toggle_active),
            MenuItem("-", None),
            MenuItem("Duration", Menu(
                MenuItem("30 minutes", lambda: self.set_duration(30 * 60)),
                MenuItem("1 hour", lambda: self.set_duration(60 * 60)),
                MenuItem("2 hours", lambda: self.set_duration(2 * 60 * 60)),
                MenuItem("Indefinite", lambda: self.set_duration(None)),
            )),
            MenuItem("-", None),
            MenuItem("Settings", self.show_settings),
            MenuItem("View Log", self.view_log),
            MenuItem("-", None),
            MenuItem("Exit", self.on_closing),
        )

        self.tray_icon = Icon(
            "keep-alive-windows",
            self.create_tray_icon(),
            "Keep-Alive Windows",
            menu
        )

        # Run tray in separate thread
        tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
        tray_thread.start()

    def toggle_active(self):
        """Toggle keep-alive on/off"""
        if self.active:
            self.stop_keep_alive()
        else:
            self.start_keep_alive()

    def set_duration(self, duration):
        """Set duration and start"""
        self.duration = duration
        self.start_keep_alive()

    def start_keep_alive(self):
        """Start keep-alive"""
        self.active = True
        self.start_time = time.time()
        self.activities_count = 0

        # Enable Windows stay awake
        self._enable_windows_stay_awake()

        # Start activity thread
        if not self.activity_thread or not self.activity_thread.is_alive():
            self.activity_thread = threading.Thread(target=self._activity_loop, daemon=True)
            self.activity_thread.start()

        messagebox.showinfo("Started", "Keep-Alive has started!")

    def stop_keep_alive(self):
        """Stop keep-alive"""
        self.active = False
        messagebox.showinfo("Stopped", "Keep-Alive has stopped")

    def _enable_windows_stay_awake(self):
        """Enable Windows sleep prevention"""
        try:
            if sys.platform == "win32":
                ES_CONTINUOUS = 0x80000000
                ES_SYSTEM_REQUIRED = 0x00000001
                ES_DISPLAY_REQUIRED = 0x00000002

                ctypes.windll.kernel32.SetThreadExecutionState(
                    ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
                )
        except Exception as e:
            print(f"Error enabling sleep prevention: {e}")

    def _activity_loop(self):
        """Activity simulation loop"""
        interval = 50
        while self.active:
            try:
                # Simulate activity
                import random
                activity = random.choice(["mouse", "keyboard"])

                if activity == "mouse":
                    current = pyautogui.position()
                    pyautogui.moveTo(current[0] + 2, current[1], duration=0.1)
                    pyautogui.moveTo(current[0], current[1], duration=0.1)
                else:
                    pyautogui.press('shift')

                self.activities_count += 1
                time.sleep(interval)

            except Exception as e:
                print(f"Activity error: {e}")

    def show_window(self):
        """Show main window"""
        self.root.deiconify()
        self.root.attributes('-topmost', True)

    def show_settings(self):
        """Show settings dialog"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Keep-Alive Settings")
        settings_window.geometry("300x200")

        ttk.Label(settings_window, text="Duration:").pack(padx=10, pady=(10, 0), anchor="w")

        duration_var = tk.StringVar(value="1")
        ttk.Entry(settings_window, textvariable=duration_var).pack(padx=10, pady=(0, 10), fill="x")

        ttk.Checkbutton(settings_window, text="Enable activity simulation").pack(padx=10, anchor="w")

        def save_settings():
            try:
                duration = int(duration_var.get()) * 3600
                self.set_duration(duration)
                settings_window.destroy()
            except ValueError:
                messagebox.showerror("Error", "Invalid duration")

        ttk.Button(settings_window, text="Start", command=save_settings).pack(padx=10, pady=10, fill="x")

    def view_log(self):
        """View activity log"""
        log_file = Path.home() / ".keepalive" / "keepalive.log"
        if log_file.exists():
            import subprocess
            if sys.platform == "win32":
                subprocess.Popen(['notepad', str(log_file)])
            else:
                subprocess.Popen(['open', str(log_file)])
        else:
            messagebox.showinfo("No Log", "No activity log found yet")

    def update_status(self):
        """Update status and tray icon"""
        if self.active and self.duration:
            elapsed = time.time() - self.start_time
            remaining = self.duration - elapsed

            if remaining <= 0:
                self.stop_keep_alive()

        # Update tray icon
        if HAS_PYSTRAY:
            try:
                self.tray_icon.icon = self.create_tray_icon()
            except Exception as e:
                print(f"Tray update error: {e}")

        self.root.after(1000, self.update_status)

    def on_closing(self):
        """Handle window closing"""
        if messagebox.askokcancel("Quit", "Do you want to exit Keep-Alive?"):
            self.active = False
            self.root.quit()


def main():
    """Main entry point"""
    app = KeepAliveWithTray()
    app.root.mainloop()


if __name__ == "__main__":
    main()
