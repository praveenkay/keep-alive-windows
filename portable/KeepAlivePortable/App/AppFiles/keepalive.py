#!/usr/bin/env python3
"""
Keep-Alive Portable Windows App
Based on: https://github.com/stigoleg/keep-alive
A lightweight utility to prevent your system from going to sleep
and keep Teams/Slack from showing Away status due to inactivity
"""

import pyautogui
import time
import datetime
import signal
import sys
import os
import ctypes
import threading
import argparse
import math
import random
from pathlib import Path

# ======================== CONFIGURATION ========================
ACTIVITY_INTERVAL = 50  # Keep active every 50 seconds (Teams detects inactivity after ~1-2 min)
MOUSE_MOVE_DISTANCE = 3  # Minimal movement
VERSION = "1.0.0"

# ======================== LOGGING ========================
class Logger:
    """Simple logging system with file output"""
    def __init__(self, log_file=None):
        if log_file:
            self.log_file = log_file
        else:
            log_dir = Path(os.path.expanduser("~/.keepalive"))
            log_dir.mkdir(exist_ok=True)
            self.log_file = log_dir / "keepalive.log"
        self.log_lock = threading.Lock()

    def log(self, msg, level="INFO"):
        """Log message to console and file"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        formatted_msg = f"[{timestamp}] [{level}] {msg}"

        with self.log_lock:
            print(formatted_msg)
            try:
                with open(self.log_file, "a") as f:
                    f.write(formatted_msg + "\n")
            except Exception as e:
                print(f"Warning: Could not write to log file: {e}")

    def info(self, msg):
        self.log(msg, "INFO")

    def error(self, msg):
        self.log(msg, "ERROR")

    def debug(self, msg):
        self.log(msg, "DEBUG")

logger = Logger()

# ======================== WINDOWS API FUNCTIONS ========================
def enable_windows_stay_awake():
    """Prevent Windows from entering sleep mode"""
    try:
        if sys.platform != "win32":
            return False

        # ES_CONTINUOUS = 0x80000000
        # ES_SYSTEM_REQUIRED = 0x00000001
        # ES_DISPLAY_REQUIRED = 0x00000002
        ES_CONTINUOUS = 0x80000000
        ES_SYSTEM_REQUIRED = 0x00000001
        ES_DISPLAY_REQUIRED = 0x00000002

        result = ctypes.windll.kernel32.SetThreadExecutionState(
            ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
        )

        if result:
            logger.info("✓ Windows sleep prevention enabled (SetThreadExecutionState)")
            return True
        else:
            logger.error("Failed to set thread execution state")
            return False
    except Exception as e:
        logger.error(f"Windows API error: {e}")
        return False

def get_idle_time_windows():
    """Get system idle time in milliseconds"""
    try:
        class LASTINPUTINFO(ctypes.Structure):
            _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]

        lii = LASTINPUTINFO()
        lii.cbSize = ctypes.sizeof(LASTINPUTINFO)

        ctypes.windll.user32.GetLastInputInfo(ctypes.byref(lii))

        millis = ctypes.windll.kernel32.GetTickCount()
        idle_time = millis - lii.dwTime

        return max(0, idle_time)  # Handle overflow
    except Exception as e:
        logger.debug(f"Could not get idle time: {e}")
        return 0

# ======================== MOUSE ACTIVITY PATTERNS ========================
class MousePattern:
    """Generate natural-looking mouse movement patterns"""

    @staticmethod
    def random_bezier_curve():
        """Generate a smooth Bézier curve for mouse movement"""
        start = pyautogui.position()

        # Random target within a box
        offset_x = random.randint(-100, 100)
        offset_y = random.randint(-50, 50)

        end = (
            max(0, min(1920, start[0] + offset_x)),
            max(0, min(1080, start[1] + offset_y))
        )

        # Control points for Bézier curve
        cp1 = (
            start[0] + random.randint(-50, 50),
            start[1] + random.randint(-100, 100)
        )
        cp2 = (
            end[0] + random.randint(-50, 50),
            end[1] + random.randint(-100, 100)
        )

        return start, end, cp1, cp2

    @staticmethod
    def bezier_point(p0, p1, p2, p3, t):
        """Calculate point on cubic Bézier curve"""
        mt = 1 - t
        mt2 = mt * mt
        mt3 = mt2 * mt
        t2 = t * t
        t3 = t2 * t

        x = mt3*p0[0] + 3*mt2*t*p1[0] + 3*mt*t2*p2[0] + t3*p3[0]
        y = mt3*p0[1] + 3*mt2*t*p1[1] + 3*mt*t2*p2[1] + t3*p3[1]

        return int(x), int(y)

    @staticmethod
    def smooth_move():
        """Move mouse along a smooth curve"""
        try:
            start, end, cp1, cp2 = MousePattern.random_bezier_curve()

            # Move along curve with 10 steps
            for i in range(10):
                t = i / 10.0
                pos = MousePattern.bezier_point(start, cp1, cp2, end, t)
                pyautogui.moveTo(pos[0], pos[1], duration=0.05)
                time.sleep(0.02)

            logger.debug("Mouse moved (smooth curve)")
            return True
        except Exception as e:
            logger.error(f"Mouse movement error: {e}")
            return False

    @staticmethod
    def tiny_jitter():
        """Tiny mouse movement to simulate presence"""
        try:
            current = pyautogui.position()
            jitter_x = random.randint(-2, 2)
            jitter_y = random.randint(-2, 2)

            new_pos = (current[0] + jitter_x, current[1] + jitter_y)
            pyautogui.moveTo(new_pos[0], new_pos[1], duration=0.1)

            logger.debug("Mouse jitter applied")
            return True
        except Exception as e:
            logger.error(f"Jitter error: {e}")
            return False

# ======================== ACTIVITY SIMULATION ========================
def simulate_activity(activity_type="auto"):
    """Simulate user activity to keep Teams/Slack active"""
    try:
        if activity_type == "auto":
            activity_type = random.choice(["mouse_smooth", "mouse_jitter", "keyboard"])

        if activity_type == "mouse_smooth":
            MousePattern.smooth_move()
        elif activity_type == "mouse_jitter":
            MousePattern.tiny_jitter()
        elif activity_type == "keyboard":
            # Shift key is least disruptive
            pyautogui.press('shift')
            logger.info("↻ Activity: Shift key pressed")
            return

        logger.info("↻ Activity: " + activity_type.replace("_", " "))
    except Exception as e:
        logger.error(f"Activity simulation error: {e}")

# ======================== MAIN APPLICATION ========================
class KeepAlive:
    """Main keep-alive application"""

    def __init__(self, duration=None, deadline=None, simulate_activity=False, interval=ACTIVITY_INTERVAL):
        self.duration = duration
        self.deadline = deadline
        self.simulate_activity = simulate_activity
        self.interval = interval
        self.active = False
        self.start_time = None
        self.activity_count = 0
        self._stop_event = threading.Event()

    def parse_duration(self, duration_str):
        """Parse duration string like '1h', '30m', '2h30m'"""
        total_seconds = 0

        import re
        # Match patterns like '1h', '30m', '2h30m'
        hours = re.search(r'(\d+)h', duration_str)
        minutes = re.search(r'(\d+)m', duration_str)

        if hours:
            total_seconds += int(hours.group(1)) * 3600
        if minutes:
            total_seconds += int(minutes.group(1)) * 60

        if total_seconds == 0:
            raise ValueError(f"Invalid duration format: {duration_str}")

        return total_seconds

    def calculate_remaining(self):
        """Calculate remaining time"""
        if not self.start_time:
            return None

        if self.duration:
            elapsed = time.time() - self.start_time
            remaining = self.duration - elapsed
            return max(0, remaining)

        if self.deadline:
            now = datetime.datetime.now()
            remaining = (self.deadline - now).total_seconds()
            return max(0, remaining)

        return None

    def format_time(self, seconds):
        """Format seconds to HH:MM:SS"""
        if seconds is None:
            return "∞"

        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)

        if hours > 0:
            return f"{hours}h {minutes}m {secs}s"
        elif minutes > 0:
            return f"{minutes}m {secs}s"
        else:
            return f"{secs}s"

    def show_status(self):
        """Show current status"""
        if not self.active:
            return

        remaining = self.calculate_remaining()

        print("\n" + "="*60)
        print(f"⏱  Keep-Alive Active")
        print(f"├─ Time Remaining: {self.format_time(remaining)}")
        print(f"├─ Activities Simulated: {self.activity_count}")
        print(f"├─ Simulate Activity: {'✓ Yes' if self.simulate_activity else '✗ No'}")
        print(f"├─ Idle Time: {self.format_time(get_idle_time_windows() / 1000)}")
        print(f"└─ Status: Running")
        print("="*60)
        print("Press Ctrl+C to stop\n")

    def run(self):
        """Run the keep-alive loop"""
        logger.info(f"Keep-Alive v{VERSION} starting...")
        logger.info(f"Activity interval: {self.interval} seconds")

        # Enable Windows stay awake
        if sys.platform == "win32":
            enable_windows_stay_awake()

        self.active = True
        self.start_time = time.time()

        print("\n" + "="*60)
        print("🔆 KEEP-ALIVE ACTIVE")
        print("="*60)

        if self.duration:
            print(f"Duration: {self.format_time(self.duration)}")
        elif self.deadline:
            print(f"Until: {self.deadline.strftime('%H:%M:%S')}")
        else:
            print("Duration: ∞ (until stopped)")

        print(f"Simulate Activity: {'✓ Yes' if self.simulate_activity else '✗ No'}")
        print("="*60)
        print("Press Ctrl+C to stop\n")

        activity_types = ["mouse_smooth", "mouse_jitter", "keyboard"]
        activity_index = 0

        try:
            while not self._stop_event.is_set():
                remaining = self.calculate_remaining()

                # Check if time limit reached
                if remaining is not None and remaining <= 0:
                    logger.info("Duration complete. Stopping keep-alive.")
                    break

                # Show status periodically
                if self.activity_count % 6 == 0:
                    self.show_status()

                # Simulate activity
                if self.simulate_activity:
                    activity_type = activity_types[activity_index % len(activity_types)]
                    simulate_activity(activity_type)
                    activity_index += 1
                else:
                    # At minimum, keep system awake even without visible activity
                    logger.debug("System keep-alive: checking idle time")

                self.activity_count += 1

                # Wait for next interval
                time.sleep(self.interval)

        except KeyboardInterrupt:
            logger.info("Keyboard interrupt received")

        except Exception as e:
            logger.error(f"Unexpected error: {e}")

        finally:
            self.stop()

    def stop(self):
        """Stop keep-alive"""
        self._stop_event.set()
        self.active = False

        logger.info(f"Keep-Alive stopped after {self.activity_count} activities")
        logger.info(f"Total runtime: {self.format_time(time.time() - self.start_time)}")

        print("\n" + "="*60)
        print("✓ Keep-Alive Stopped")
        print(f"Activities Performed: {self.activity_count}")
        print(f"Total Runtime: {self.format_time(time.time() - self.start_time)}")
        print("="*60 + "\n")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Keep your system awake and prevent Teams/Slack from showing Away",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  keepalive                    # Interactive mode
  keepalive -d 1h              # Keep awake for 1 hour
  keepalive -d 2h30m           # Keep awake for 2.5 hours
  keepalive -c 17:00 -a        # Until 5 PM with activity simulation
  keepalive -d 30m -a          # 30 minutes with mouse/keyboard activity
        """
    )

    parser.add_argument("-d", "--duration",
                       help="Duration (e.g., '1h', '30m', '2h30m')")
    parser.add_argument("-c", "--until",
                       help="Run until specific time (e.g., '17:00', '5:30pm')")
    parser.add_argument("-a", "--active", action="store_true",
                       help="Simulate user activity (mouse/keyboard)")
    parser.add_argument("-i", "--interval", type=int, default=ACTIVITY_INTERVAL,
                       help=f"Activity interval in seconds (default: {ACTIVITY_INTERVAL})")
    parser.add_argument("--log", help="Log file path")
    parser.add_argument("--version", action="store_true", help="Show version")

    args = parser.parse_args()

    if args.version:
        print(f"Keep-Alive v{VERSION}")
        return

    # Validate pyautogui availability if simulating activity
    if args.active:
        try:
            import pyautogui
            pyautogui.FAILSAFE = False
        except ImportError:
            print("Error: pyautogui is required for activity simulation")
            print("Install with: pip install pyautogui")
            sys.exit(1)

    # Parse duration or deadline
    duration = None
    deadline = None

    if args.duration:
        try:
            app = KeepAlive()
            duration = app.parse_duration(args.duration)
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    if args.until:
        try:
            time_parts = args.until.replace("pm", "").replace("am", "").split(":")
            hour = int(time_parts[0])
            minute = int(time_parts[1]) if len(time_parts) > 1 else 0

            # Handle AM/PM
            if "pm" in args.until and hour != 12:
                hour += 12
            elif "am" in args.until and hour == 12:
                hour = 0

            deadline = datetime.datetime.now().replace(hour=hour, minute=minute, second=0, microsecond=0)

            # If deadline is in the past, assume next day
            if deadline < datetime.datetime.now():
                deadline += datetime.timedelta(days=1)
        except ValueError:
            print(f"Error: Invalid time format. Use HH:MM or H:MM (24-hour format)")
            sys.exit(1)

    # If no duration or deadline specified, use interactive mode
    if not duration and not deadline:
        print("\n" + "="*60)
        print("Keep-Alive - Interactive Mode")
        print("="*60)
        print("\n1. Keep awake for specific duration")
        print("2. Keep awake until specific time")
        print("3. Keep awake indefinitely")
        print("0. Exit")
        print()

        choice = input("Select option (0-3): ").strip()

        if choice == "1":
            duration_input = input("Enter duration (e.g., 1h, 30m, 2h30m): ").strip()
            try:
                app = KeepAlive()
                duration = app.parse_duration(duration_input)
            except ValueError as e:
                print(f"Error: {e}")
                sys.exit(1)
        elif choice == "2":
            time_input = input("Enter time (e.g., 17:00, 5:30pm): ").strip()
            try:
                time_parts = time_input.replace("pm", "").replace("am", "").split(":")
                hour = int(time_parts[0])
                minute = int(time_parts[1]) if len(time_parts) > 1 else 0

                if "pm" in time_input and hour != 12:
                    hour += 12
                elif "am" in time_input and hour == 12:
                    hour = 0

                deadline = datetime.datetime.now().replace(hour=hour, minute=minute, second=0, microsecond=0)

                if deadline < datetime.datetime.now():
                    deadline += datetime.timedelta(days=1)
            except ValueError:
                print("Error: Invalid time format")
                sys.exit(1)
        elif choice == "3":
            pass  # Keep awake indefinitely
        else:
            sys.exit(0)

        simulate_active = input("Simulate user activity (y/n)? [y]: ").strip().lower() != 'n'
        args.active = simulate_active

    # Create and run keep-alive
    app = KeepAlive(
        duration=duration,
        deadline=deadline,
        simulate_activity=args.active,
        interval=args.interval
    )

    # Setup signal handler
    def signal_handler(sig, frame):
        app.stop()
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)

    # Run
    app.run()

if __name__ == "__main__":
    main()
