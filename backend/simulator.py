"""
sensor_simulator.py
Simulates three IoT sensors: temperature, humidity, air quality.
Adds realistic noise, drift, and occasional spikes.
"""

import random
import math
import time
from datetime import datetime


class SensorSimulator:
    def __init__(self):
        self.t = 0  # time step
        self.temp_base = 22.0
        self.humidity_base = 55.0
        self.aqi_base = 42.0

    def _noise(self, scale=1.0):
        return random.gauss(0, scale)

    def _drift(self, period=200):
        return math.sin(self.t / period * 2 * math.pi)

    def read(self):
        self.t += 1

        # Temperature: 18–30°C with daily cycle drift
        temp = self.temp_base + 4 * self._drift(300) + self._noise(0.3)
        temp = round(max(15.0, min(35.0, temp)), 2)

        # Humidity: 40–75% inversely correlated with temp
        humidity = self.humidity_base - 0.5 * (temp - self.temp_base) + self._noise(1.0)
        humidity = round(max(20.0, min(95.0, humidity)), 2)

        # Air Quality Index: 0–150, occasional pollution spikes
        spike = 25 if random.random() < 0.03 else 0
        aqi = self.aqi_base + 10 * self._drift(150) + self._noise(2) + spike
        aqi = round(max(0, min(200, aqi)), 1)

        return {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "temperature": temp,
            "humidity": humidity,
            "aqi": aqi,
        }
