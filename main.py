from threading import Thread
from cli.menu import show_menu
from capture.packet_capture import capture_packets
from analysis.traffic_analyzer import analyze_packet
from analysis.stats import Stats
from dashboard.app import run_dashboard
from utils.logger import log
from utils.controller import MonitorController
monitoring = False
capture_thread_started = False

def packet_handler(packet):
    if not MonitorController.is_active():
        return

    if not packet.haslayer("IP"):
        return

    src_ip = packet["IP"].src
    protocol, _ = analyze_packet(packet)
    Stats.update(protocol, src_ip)

def start_monitoring():
    MonitorController.start()
    log("Packet monitoring started")
    capture_packets(packet_handler)


def start_capture():
    capture_packets(packet_handler)

if __name__ == "__main__":
    Thread(target=run_dashboard, daemon=True).start()

    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            if not capture_thread_started:
                Thread(target=start_capture, daemon=True).start()
                capture_thread_started = True
            MonitorController.start()
            log("Monitoring started")

        elif choice == "2":
            MonitorController.pause()
            log("Monitoring paused")

        elif choice == "3":
            MonitorController.start()
            log("Monitoring resumed")

        elif choice == "4":
            print(Stats.summary())

        elif choice == "5":
            print("Exiting system...")
            break

        else:
            print("Invalid choice")
