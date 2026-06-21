# IoT Sensor Dashboard

A real-time environmental monitoring dashboard built with Python (Flask) and vanilla JavaScript.

Simulates three IoT sensors — temperature, humidity, and air quality — streaming live data to a browser dashboard using Server-Sent Events (SSE).

![Dashboard Preview](preview.png)

## Features

- **Live data stream** via Server-Sent Events — no page refresh needed
- **Three simulated sensors** with realistic noise, drift, and occasional spikes
- **Dual-axis time-series chart** for temperature and humidity
- **Bar chart** for Air Quality Index with colour-coded status (Good / Moderate / Poor)
- **Recent readings log** table with inline status indicators
- **REST API** (`/api/latest`, `/api/history`) — easily swappable for real hardware

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3, Flask, threading |
| Sensor simulation | Custom noise + sinusoidal drift model |
| Live streaming | Server-Sent Events (SSE) |
| Frontend | Vanilla JS, Chart.js 4 |
| Styling | CSS custom properties, dark theme |

## Project Structure

```
iot-dashboard/
├── backend/
│   ├── app.py          # Flask server + SSE endpoint
│   └── simulator.py    # Sensor simulation logic
├── frontend/
│   └── index.html      # Dashboard UI (single file)
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/iot-dashboard.git
cd iot-dashboard
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the backend

```bash
python backend/app.py
```

### 4. Open the dashboard

Visit [http://localhost:5000](http://localhost:5000) in your browser.

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/latest` | Most recent sensor reading (JSON) |
| `GET /api/history` | Last 100 readings (JSON array) |
| `GET /api/stream` | SSE stream of live readings |
| `GET /api/status` | Server health check |

### Example response — `/api/latest`

```json
{
  "timestamp": "2025-08-14T12:34:56.789Z",
  "temperature": 23.41,
  "humidity": 58.7,
  "aqi": 38.2
}
```

## Extending to Real Hardware

To swap simulated data for a real Raspberry Pi sensor (e.g. DHT22 + MQ-135):

1. Replace `SensorSimulator.read()` in `backend/simulator.py` with actual GPIO reads using `Adafruit_DHT` or `RPi.GPIO`
2. No other code changes needed — the API and frontend stay identical

```python
# Example real sensor swap
import Adafruit_DHT

def read(self):
    humidity, temperature = Adafruit_DHT.read_retry(Adafruit_DHT.DHT22, pin=4)
    return {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "temperature": round(temperature, 2),
        "humidity": round(humidity, 2),
        "aqi": self._read_aqi_sensor()  # MQ-135 via ADC
    }
```

## Sensor Model

The simulator uses a combination of:
- **Sinusoidal drift** to model daily environmental cycles
- **Gaussian noise** for realistic sensor variance
- **Random pollution spikes** on the AQI channel (3% probability per reading)

## Licence

MIT
