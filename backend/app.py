"""
app.py
Flask backend serving sensor data via REST API and SSE stream.
"""

from flask import Flask, jsonify, Response, send_from_directory
from flask_cors import CORS
import json
import time
import threading
import collections
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from simulator import SensorSimulator

app = Flask(__name__, static_folder="../frontend/static")
CORS(app)

# In-memory ring buffer: last 100 readings
HISTORY_SIZE = 100
history = collections.deque(maxlen=HISTORY_SIZE)
latest = {}
simulator = SensorSimulator()
lock = threading.Lock()


def background_sampler():
    """Reads sensor every 2 seconds and stores in history."""
    global latest
    while True:
        reading = simulator.read()
        with lock:
            history.append(reading)
            latest = reading
        time.sleep(2)


# Start background thread
sampler_thread = threading.Thread(target=background_sampler, daemon=True)
sampler_thread.start()


@app.route("/")
def index():
    return send_from_directory("../frontend", "index.html")


@app.route("/api/latest")
def api_latest():
    with lock:
        return jsonify(latest)


@app.route("/api/history")
def api_history():
    with lock:
        return jsonify(list(history))


@app.route("/api/stream")
def api_stream():
    """Server-Sent Events: pushes new readings to the browser in real time."""
    def generate():
        last_seen = None
        while True:
            with lock:
                current = latest.copy()
            if current and current != last_seen:
                last_seen = current
                yield f"data: {json.dumps(current)}\n\n"
            time.sleep(2)

    return Response(generate(), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@app.route("/api/status")
def api_status():
    return jsonify({"status": "online", "buffer_size": len(history)})


if __name__ == "__main__":
    print("Starting IoT Dashboard backend on http://localhost:5000")
    app.run(debug=False, threaded=True, port=5000)
