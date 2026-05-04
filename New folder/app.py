from flask import Flask, render_template, jsonify
import csv
import time
import threading

app = Flask(__name__)

packets = []
logs = []
monitoring = False

def get_service(port):
    mapping = {
        80: "HTTP",
        443: "HTTPS",
        53: "DNS",
        21: "FTP",
        22: "SSH"
    }
    try:
        return mapping.get(int(port), "Unknown")
    except:
        return "Unknown"

#MONITOR FUNCTION
def monitor_packets():
    global monitoring, packets, logs

    try:
        with open('dataset_large.csv', 'r') as file:
            reader = csv.DictReader(file)

            for row in reader:
                if not monitoring:
                    break

                packet = {
                    "time": row["Time"],
                    "src": row["SourceIP"],
                    "dst": row["DestinationIP"],
                    "protocol": row["Protocol"],
                    "size": int(row["PacketSize"]),
                    "service": get_service(row["DstPort"])
                }

                packets.append(packet)
                logs.append(f"Packet: {packet['src']} → {packet['dst']} ({packet['protocol']})")

                time.sleep(1)  # simulate real-time delay

        logs.append("Monitoring Finished")

    except Exception as e:
        logs.append(f"Error: {str(e)}")

#ROUTES 
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start')
def start():
    global monitoring, packets, logs

    if not monitoring:
        monitoring = True
        packets = []
        logs = ["Monitoring Started"]

        thread = threading.Thread(target=monitor_packets)
        thread.start()

    return "Started"

@app.route('/stop')
def stop():
    global monitoring
    monitoring = False
    logs.append("Monitoring Stopped")
    return "Stopped"

@app.route('/packets')
def get_packets():
    return jsonify(packets)

@app.route('/logs')
def get_logs():
    return jsonify(logs)

@app.route('/stats')
def get_stats():
    total = len(packets)
    tcp = sum(1 for p in packets if p["protocol"] == "TCP")
    udp = sum(1 for p in packets if p["protocol"] == "UDP")
    icmp = sum(1 for p in packets if p["protocol"] == "ICMP")
    avg = sum(p["size"] for p in packets)/total if total > 0 else 0

    return jsonify({
        "total": total,
        "tcp": tcp,
        "udp": udp,
        "icmp": icmp,
        "avg": round(avg, 2)
    })


if __name__ == '__main__':
    app.run(debug=True)
