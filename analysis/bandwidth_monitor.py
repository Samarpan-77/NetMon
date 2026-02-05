from collections import defaultdict
import time

class BandwidthMonitor:
    def __init__(self):
        self.data = defaultdict(int)
        self.start_time = time.time()

    def add_packet(self, ip, size):
        self.data[ip] += size * 8  # bytes → bits

    def get_bandwidth(self):
        elapsed = time.time() - self.start_time
        return {ip: bits / elapsed for ip, bits in self.data.items()}
