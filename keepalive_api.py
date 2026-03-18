#!/usr/bin/env python3
"""
Keep-Alive Windows - Remote Control API
REST API for controlling Keep-Alive from remote sources
Requires: pip install flask
"""

from flask import Flask, jsonify, request
import threading
import time
import sys
import ctypes
import pyautogui
from datetime import datetime, timedelta
from functools import wraps
import json
import os

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Global state
class KeepAliveState:
    def __init__(self):
        self.active = False
        self.start_time = None
        self.duration = None
        self.activities_count = 0
        self.activity_thread = None
        self.api_key = os.environ.get('KEEPALIVE_API_KEY', 'default-api-key')

state = KeepAliveState()


def require_api_key(f):
    """Decorator to require API key"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key or api_key != state.api_key:
            return jsonify({'error': 'Invalid or missing API key'}), 401
        return f(*args, **kwargs)
    return decorated_function


# ======================== API ENDPOINTS ========================

@app.route('/api/v1/status', methods=['GET'])
def get_status():
    """Get current Keep-Alive status"""
    response = {
        'version': '2.0.0',
        'active': state.active,
        'activities_count': state.activities_count,
    }

    if state.active and state.start_time:
        elapsed = time.time() - state.start_time
        response['elapsed_seconds'] = int(elapsed)

        if state.duration:
            remaining = state.duration - elapsed
            response['remaining_seconds'] = max(0, int(remaining))
            response['total_seconds'] = int(state.duration)
        else:
            response['remaining_seconds'] = None
            response['total_seconds'] = None

    return jsonify(response), 200


@app.route('/api/v1/start', methods=['POST'])
@require_api_key
def start_keep_alive():
    """Start Keep-Alive"""
    try:
        data = request.get_json() or {}
        duration = data.get('duration')  # seconds, or None for indefinite

        state.active = True
        state.start_time = time.time()
        state.duration = duration
        state.activities_count = 0

        # Enable Windows stay awake
        if sys.platform == "win32":
            ES_CONTINUOUS = 0x80000000
            ES_SYSTEM_REQUIRED = 0x00000001
            ES_DISPLAY_REQUIRED = 0x00000002
            ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
            )

        # Start activity thread
        if not state.activity_thread or not state.activity_thread.is_alive():
            state.activity_thread = threading.Thread(
                target=_activity_loop,
                daemon=True
            )
            state.activity_thread.start()

        return jsonify({
            'status': 'started',
            'duration': duration,
            'timestamp': datetime.now().isoformat()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/stop', methods=['POST'])
@require_api_key
def stop_keep_alive():
    """Stop Keep-Alive"""
    state.active = False

    return jsonify({
        'status': 'stopped',
        'activities_performed': state.activities_count,
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/v1/activity', methods=['POST'])
@require_api_key
def simulate_activity():
    """Manually simulate activity"""
    try:
        data = request.get_json() or {}
        activity_type = data.get('type', 'random')  # 'mouse', 'keyboard', 'random'

        import random
        if activity_type == 'random':
            activity_type = random.choice(['mouse', 'keyboard'])

        if activity_type == 'mouse':
            current = pyautogui.position()
            pyautogui.moveTo(current[0] + 2, current[1], duration=0.1)
            pyautogui.moveTo(current[0], current[1], duration=0.1)
        elif activity_type == 'keyboard':
            pyautogui.press('shift')

        return jsonify({
            'status': 'activity_simulated',
            'type': activity_type,
            'timestamp': datetime.now().isoformat()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/config', methods=['GET', 'POST'])
@require_api_key
def config():
    """Get or set configuration"""
    if request.method == 'GET':
        return jsonify({
            'api_version': '1.0',
            'app_version': '2.0.0',
            'features': ['keep-alive', 'activity-simulation', 'api-control']
        }), 200

    elif request.method == 'POST':
        data = request.get_json() or {}

        # Update settings
        if 'api_key' in data:
            state.api_key = data['api_key']

        return jsonify({
            'status': 'updated',
            'timestamp': datetime.now().isoformat()
        }), 200


@app.route('/api/v1/logs', methods=['GET'])
@require_api_key
def get_logs():
    """Get activity logs"""
    log_file = os.path.expanduser('~/.keepalive/keepalive.log')

    try:
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                logs = f.readlines()[-100:]  # Last 100 lines
                return jsonify({
                    'logs': logs,
                    'count': len(logs)
                }), 200
        else:
            return jsonify({'error': 'Log file not found'}), 404

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/health', methods=['GET'])
def health_check():
    """Health check endpoint (no auth required)"""
    return jsonify({
        'status': 'healthy',
        'version': '2.0.0',
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/v1/docs', methods=['GET'])
def api_docs():
    """API documentation"""
    docs = {
        'title': 'Keep-Alive Windows Remote Control API',
        'version': '1.0.0',
        'base_url': 'http://localhost:5000/api/v1',
        'authentication': 'Header: X-API-Key',
        'endpoints': {
            'GET /status': 'Get current status (no auth)',
            'POST /start': 'Start keep-alive (requires auth)',
            'POST /stop': 'Stop keep-alive (requires auth)',
            'POST /activity': 'Simulate activity (requires auth)',
            'GET /config': 'Get configuration (requires auth)',
            'POST /config': 'Update configuration (requires auth)',
            'GET /logs': 'Get activity logs (requires auth)',
            'GET /health': 'Health check (no auth)',
            'GET /docs': 'This documentation (no auth)'
        },
        'examples': {
            'start': {
                'method': 'POST',
                'url': 'http://localhost:5000/api/v1/start',
                'headers': {'X-API-Key': 'your-api-key'},
                'body': {'duration': 3600}
            },
            'status': {
                'method': 'GET',
                'url': 'http://localhost:5000/api/v1/status'
            }
        }
    }
    return jsonify(docs), 200


# ======================== HELPER FUNCTIONS ========================

def _activity_loop():
    """Activity simulation loop"""
    interval = 50
    while state.active:
        try:
            import random
            activity = random.choice(['mouse', 'keyboard'])

            if activity == 'mouse':
                current = pyautogui.position()
                pyautogui.moveTo(current[0] + 2, current[1], duration=0.1)
                pyautogui.moveTo(current[0], current[1], duration=0.1)
            else:
                pyautogui.press('shift')

            state.activities_count += 1

            # Check duration
            if state.duration and state.start_time:
                elapsed = time.time() - state.start_time
                if elapsed >= state.duration:
                    state.active = False
                    break

            time.sleep(interval)

        except Exception as e:
            print(f"Activity error: {e}")


# ======================== ERROR HANDLERS ========================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


# ======================== MAIN ========================

def main():
    """Main entry point"""
    print("""
╔════════════════════════════════════════════════════════════╗
║   Keep-Alive Windows - Remote Control API v2.0.0           ║
╚════════════════════════════════════════════════════════════╝

Starting API server on http://localhost:5000

API Key: {}

Documentation: http://localhost:5000/api/v1/docs
Health Check: http://localhost:5000/api/v1/health

Examples:
  • curl http://localhost:5000/api/v1/status
  • curl -X POST http://localhost:5000/api/v1/start \\
      -H "X-API-Key: {}" \\
      -H "Content-Type: application/json" \\
      -d '{{"duration": 3600}}'
    """.format(state.api_key, state.api_key))

    app.run(host='0.0.0.0', port=5000, debug=False)


if __name__ == '__main__':
    main()
