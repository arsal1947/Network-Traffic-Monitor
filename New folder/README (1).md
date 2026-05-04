# Network Traffic Monitoring System

A web-based network traffic monitoring tool built with Flask and  JavaScript. It simulates real-time packet monitoring by reading from a CSV dataset and displays live statistics, packet data, and logs through an interactive browser interface.

---

## Features

- **Real-time packet simulation** — reads packets from a CSV dataset one by one with a 1-second delay to mimic live traffic
- **Live statistics** — displays total packet count, protocol breakdown (TCP / UDP / ICMP), and average packet size
- **Packet table** — shows a live-updating table with time, source IP, destination IP, protocol, size, and detected service
- **Service detection** — automatically identifies services based on destination port (HTTP, HTTPS, DNS, FTP, SSH)
- **Filtering** — filter packets by protocol, source IP, or destination IP
- **Activity logs** — real-time log panel showing monitoring events and packet flow
- **Start / Stop control** — start and stop monitoring at any time from the UI

---

## Project Structure

```
Final-CN-Project/
├── app.py                  # Flask backend — routes and monitoring logic
├── dataset_large.csv       # Simulated packet dataset
├── templates/
│   └── index.html          # Main UI page
└── static/
    ├── script.js           # Frontend logic (fetch, filter, display)
    └── style.css           # Styling
```

---

## Dataset Format

The `dataset_large.csv` file contains simulated network packets with the following columns:

| Column          | Description                        |
|-----------------|------------------------------------|
| `Time`          | Timestamp of the packet            |
| `SourceIP`      | Source IP address                  |
| `DestinationIP` | Destination IP address             |
| `Protocol`      | Protocol used (TCP, UDP, ICMP)     |
| `PacketSize`    | Size of the packet in bytes        |
| `SrcPort`       | Source port number                 |
| `DstPort`       | Destination port number            |

---

## API Endpoints

| Endpoint    | Method | Description                              |
|-------------|--------|------------------------------------------|
| `/`         | GET    | Renders the main monitoring dashboard    |
| `/start`    | GET    | Starts the monitoring thread             |
| `/stop`     | GET    | Stops the monitoring thread              |
| `/packets`  | GET    | Returns all captured packets as JSON     |
| `/stats`    | GET    | Returns packet statistics as JSON        |
| `/logs`     | GET    | Returns activity logs as JSON            |

---

## Requirements

- Python 3.x
- Flask

Install dependencies:

```bash
pip install flask
```

---

## How to Run

1. Clone or extract the project folder.
2. Make sure `dataset_large.csv` is in the same directory as `app.py`.
3. Run the Flask app:

```bash
python app.py
```

4. Open your browser and go to:

```
http://127.0.0.1:5000
```

5. Click **Start Monitoring** to begin. Use the filters to narrow down packets. Click **Stop Monitoring** to halt.

---
