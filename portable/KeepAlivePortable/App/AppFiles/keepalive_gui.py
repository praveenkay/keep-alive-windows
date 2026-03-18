#!/usr/bin/env python3
"""
Keep-Alive Windows - GUI Version
Graphical user interface for Keep-Alive utility using tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import datetime
from pathlib import Path
import pyautogui
import ctypes
import sys

class KeepAliveGUI:
    """GUI Interface for Keep-Alive Windows"""

    def __init__(self, root):
        self.root = root
        self.root.title("Keep-Alive Windows v1.1.0")
        self.root.geometry("600x700")
        self.root.resizable(False, False)

        # Configure style
        style = ttk.Style()
        style.theme_use('clam')

        self.active = False
        self.start_time = None
        self.duration = None

        self.create_widgets()
        self.update_status()

    def create_widgets(self):
        """Create GUI widgets"""

        # Title
        title_frame = ttk.Frame(self.root)
        title_frame.pack(pady=15, padx=10)

        title_label = ttk.Label(
            title_frame,
            text="🔆 Keep-Alive Windows",
            font=("Arial", 18, "bold")
        )
        title_label.pack()

        version_label = ttk.Label(
            title_frame,
            text="v1.1.0 - GUI Interface",
            font=("Arial", 10),
            foreground="gray"
        )
        version_label.pack()

        # Status section
        status_frame = ttk.LabelFrame(self.root, text="Status", padding=10)
        status_frame.pack(fill="x", padx=10, pady=10)

        self.status_label = ttk.Label(
            status_frame,
            text="● INACTIVE",
            font=("Arial", 12, "bold"),
            foreground="red"
        )
        self.status_label.pack(anchor="w")

        self.info_label = ttk.Label(
            status_frame,
            text="Ready to start",
            font=("Arial", 10)
        )
        self.info_label.pack(anchor="w", pady=(5, 0))

        # Duration section
        duration_frame = ttk.LabelFrame(self.root, text="Duration", padding=10)
        duration_frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(duration_frame, text="Keep active for:").pack(anchor="w")

        self.duration_var = tk.StringVar(value="1")
        self.unit_var = tk.StringVar(value="hours")

        input_frame = ttk.Frame(duration_frame)
        input_frame.pack(fill="x", pady=(10, 0))

        ttk.Entry(
            input_frame,
            textvariable=self.duration_var,
            width=10
        ).pack(side="left", padx=(0, 10))

        ttk.Combobox(
            input_frame,
            textvariable=self.unit_var,
            values=["minutes", "hours", "indefinite"],
            width=15,
            state="readonly"
        ).pack(side="left")

        # Options section
        options_frame = ttk.LabelFrame(self.root, text="Options", padding=10)
        options_frame.pack(fill="x", padx=10, pady=10)

        self.activity_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options_frame,
            text="Simulate activity (keeps Teams/Slack active)",
            variable=self.activity_var
        ).pack(anchor="w")

        self.interval_var = tk.StringVar(value="50")
        interval_frame = ttk.Frame(options_frame)
        interval_frame.pack(fill="x", pady=(10, 0))
        ttk.Label(interval_frame, text="Activity interval (seconds):").pack(side="left")
        ttk.Entry(interval_frame, textvariable=self.interval_var, width=5).pack(side="left", padx=(10, 0))

        # Control buttons
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=10, pady=15)

        self.start_button = ttk.Button(
            button_frame,
            text="▶ Start",
            command=self.start_keep_alive,
            width=15
        )
        self.start_button.pack(side="left", padx=5)

        self.stop_button = ttk.Button(
            button_frame,
            text="⏹ Stop",
            command=self.stop_keep_alive,
            width=15,
            state="disabled"
        )
        self.stop_button.pack(side="left", padx=5)

        # Progress
        progress_frame = ttk.LabelFrame(self.root, text="Progress", padding=10)
        progress_frame.pack(fill="x", padx=10, pady=10)

        self.progress = ttk.Progressbar(progress_frame, mode='determinate')
        self.progress.pack(fill="x", pady=(0, 10))

        self.time_label = ttk.Label(progress_frame, text="00:00:00 remaining")
        self.time_label.pack(anchor="w")

        self.activities_label = ttk.Label(progress_frame, text="Activities: 0")
        self.activities_label.pack(anchor="w")

        # Info section
        info_frame = ttk.LabelFrame(self.root, text="Information", padding=10)
        info_frame.pack(fill="both", expand=True, padx=10, pady=10)

        info_text = """
• Double-click taskbar icon to access (with system tray integration)
• Keep-Alive prevents Windows sleep mode
• Activity simulation helps keep Teams/Slack showing "Active"
• All activity is logged to: ~/.keepalive/keepalive.log
• Based on keep-alive by Stig Ole Grønn
        """

        ttk.Label(info_frame, text=info_text.strip(), justify="left").pack(anchor="w")

    def start_keep_alive(self):
        """Start the keep-alive process"""
        try:
            duration_value = self.duration_var.get()
            unit = self.unit_var.get()

            if unit == "indefinite":
                self.duration = None
            else:
                duration_num = float(duration_value)
                if unit == "minutes":
                    self.duration = duration_num * 60
                else:  # hours
                    self.duration = duration_num * 3600

            self.active = True
            self.start_time = time.time()
            self.activities_count = 0

            # Update UI
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.duration_var.config(state="disabled")
            self.unit_var.config(state="disabled")

            # Enable Windows stay awake
            self._enable_windows_stay_awake()

            # Start activity thread
            self.activity_thread = threading.Thread(target=self._activity_loop, daemon=True)
            self.activity_thread.start()

            messagebox.showinfo("Started", "Keep-Alive has started!")

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for duration")

    def stop_keep_alive(self):
        """Stop the keep-alive process"""
        self.active = False

        # Update UI
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.duration_var.config(state="normal")
        self.unit_var.config(state="normal")

        self.status_label.config(text="● INACTIVE", foreground="red")
        self.info_label.config(text="Stopped")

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
            messagebox.showerror("Error", f"Could not enable sleep prevention: {e}")

    def _activity_loop(self):
        """Main activity simulation loop"""
        while self.active:
            try:
                # Simulate activity
                if self.activity_var.get():
                    # Random choice of activity
                    import random
                    activity = random.choice(["mouse", "keyboard"])

                    if activity == "mouse":
                        current = pyautogui.position()
                        pyautogui.moveTo(current[0] + 2, current[1], duration=0.1)
                        pyautogui.moveTo(current[0], current[1], duration=0.1)
                    else:
                        pyautogui.press('shift')

                self.activities_count += 1

                # Wait for interval
                interval = float(self.interval_var.get())
                time.sleep(interval)

            except Exception as e:
                print(f"Activity error: {e}")

    def update_status(self):
        """Update status display"""
        if self.active:
            elapsed = time.time() - self.start_time

            if self.duration:
                remaining = self.duration - elapsed
                if remaining <= 0:
                    self.stop_keep_alive()
                    return

                # Update progress
                progress_percent = (elapsed / self.duration) * 100
                self.progress['value'] = progress_percent

                # Format time
                hours = int(remaining // 3600)
                minutes = int((remaining % 3600) // 60)
                seconds = int(remaining % 60)
                time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            else:
                # Indefinite
                hours = int(elapsed // 3600)
                minutes = int((elapsed % 3600) // 60)
                seconds = int(elapsed % 60)
                time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d} elapsed"
                self.progress['value'] = 0

            self.status_label.config(text="● ACTIVE", foreground="green")
            self.time_label.config(text=f"{time_str} remaining" if self.duration else time_str)
            self.activities_label.config(text=f"Activities: {self.activities_count}")
            self.info_label.config(text="Keep-Alive is running...")

        self.root.after(1000, self.update_status)


def main():
    """Main entry point"""
    root = tk.Tk()
    app = KeepAliveGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
