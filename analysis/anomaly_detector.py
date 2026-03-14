import time
from collections import defaultdict

class AnomalyDetector:
    WINDOW_SIZE = 5          # seconds
    PACKET_RATE_THRESHOLD = 100
    IP_PACKET_THRESHOLD = 50

    packet_count = 0
    ip_counter = defaultdict(int)
    window_start = time.time()
    anomaly_message = "Normal"

    @classmethod
    def update(cls, src_ip):
        cls.packet_count += 1
        cls.ip_counter[src_ip] += 1
        cls.check_anomaly()

    @classmethod
    def check_anomaly(cls):
        current_time = time.time()
        elapsed = current_time - cls.window_start

        if elapsed >= cls.WINDOW_SIZE:
            rate = cls.packet_count / elapsed
            suspicious_ip = None
            for ip, count in cls.ip_counter.items():
                if count > cls.IP_PACKET_THRESHOLD:
                    suspicious_ip = ip
                    break

            # Reset window
            cls.packet_count = 0
            cls.ip_counter.clear()
            cls.window_start = current_time

            if suspicious_ip is not None:
                cls.anomaly_message = f"Suspicious IP Flooding: {suspicious_ip}"
            elif rate > cls.PACKET_RATE_THRESHOLD:
                cls.anomaly_message = f"High Traffic Detected ({int(rate)} pkt/sec)"
            else:
                cls.anomaly_message = "Normal"

    @classmethod
    def ip_check(cls):
        for ip, count in cls.ip_counter.items():
            if count > cls.IP_PACKET_THRESHOLD:
                cls.anomaly_message = f"Suspicious IP Flooding: {ip}"
