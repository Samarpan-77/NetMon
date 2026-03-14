import os
import sys
import tkinter as tk
from tkinter import ttk
from threading import Thread

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
from utils.controller import MonitorController
from analysis.stats import Stats
from capture.packet_capture import capture_packets
from analysis.traffic_analyzer import analyze_packet
from analysis.anomaly_detector import AnomalyDetector
capture_started = False


def packet_handler(packet):
    if not MonitorController.is_active():
        return

    if not packet.haslayer("IP"):
        return

    src_ip = packet["IP"].src
    dst_ip = packet["IP"].dst
    protocol, _ = analyze_packet(packet)

    src_port = packet.sport if hasattr(packet, "sport") else "-"
    dst_port = packet.dport if hasattr(packet, "dport") else "-"

    Stats.update(protocol, src_ip)

    Stats.add_packet({
        "src": src_ip,
        "dst": dst_ip,
        "proto": protocol,
        "sport": src_port,
        "dport": dst_port
    })

def start_capture():
    capture_packets(packet_handler)

def start_monitoring():
    global capture_started
    if not capture_started:
        Thread(target=start_capture, daemon=True).start()
        capture_started = True
    MonitorController.start()
    status_label.config(text="Monitoring: ACTIVE", fg="green")

def pause_monitoring():
    MonitorController.pause()
    status_label.config(text="Monitoring: PAUSED", fg="orange")

def resume_monitoring():
    MonitorController.start()
    status_label.config(text="Monitoring: ACTIVE", fg="green")

def update_stats_realtime():
    stats = Stats.summary()

    stats_text.set(
        f"Total Packets: {stats['total_packets']}\n"
        f"TCP: {stats['protocols']['TCP']}\n"
        f"UDP: {stats['protocols']['UDP']}\n"
        f"ICMP: {stats['protocols']['ICMP']}\n"
        f"OTHER: {stats['protocols']['OTHER']}"
    )

    anomaly = AnomalyDetector.anomaly_message

    if anomaly == "Normal":
        anomaly_label.config(text="Status: Normal", fg="green")
    else:
        anomaly_label.config(text=f"Warning: {anomaly}", fg="red")

    # Update packet table with latest packets
    for row in packet_table.get_children():
        packet_table.delete(row)

    for pkt in Stats.get_packets():
        packet_table.insert(
            "", "end",
            values=(pkt["src"], pkt["dst"], pkt["proto"], pkt["sport"], pkt["dport"])
        )

    root.after(1000, update_stats_realtime)


# ---------------- GUI WINDOW ----------------
root = tk.Tk()
root.title("Network Traffic Monitoring System")
root.geometry("400x350")

tk.Label(root, text="Network Traffic Monitor", font=("Arial", 16, "bold")).pack(pady=10)

status_label = tk.Label(root, text="Monitoring: STOPPED", fg="red", font=("Arial", 12))
status_label.pack(pady=5)
anomaly_label = tk.Label(
    root,
    text="Status: Normal",
    font=("Arial", 12, "bold"),
    fg="green"
)
anomaly_label.pack(pady=5)
columns = ("src", "dst", "proto", "sport", "dport")

packet_table = ttk.Treeview(root, columns=columns, show="headings", height=8)

packet_table.heading("src", text="Source IP")
packet_table.heading("dst", text="Destination IP")
packet_table.heading("proto", text="Protocol")
packet_table.heading("sport", text="Src Port")
packet_table.heading("dport", text="Dst Port")

packet_table.column("src", width=100)
packet_table.column("dst", width=100)
packet_table.column("proto", width=70)
packet_table.column("sport", width=60)
packet_table.column("dport", width=60)

packet_table.pack(pady=10)



tk.Button(root, text="Start Monitoring", width=25, command=start_monitoring).pack(pady=5)
tk.Button(root, text="Pause Monitoring", width=25, command=pause_monitoring).pack(pady=5)
tk.Button(root, text="Resume Monitoring", width=25, command=resume_monitoring).pack(pady=5)

stats_text = tk.StringVar()
tk.Label(root, textvariable=stats_text, font=("Arial", 10), justify="left").pack(pady=10)

tk.Button(root, text="Exit", width=25, command=root.destroy).pack(pady=5)

update_stats_realtime()
root.mainloop()
