from analysis.anomaly_detector import AnomalyDetector
from collections import deque


class Stats:
    total_packets = 0
    protocol_count = {
        "TCP": 0,
        "UDP": 0,
        "ICMP": 0,
        "OTHER": 0
    }

    @classmethod
    def update(cls, protocol, src_ip=None):
        cls.total_packets += 1
        cls.protocol_count[protocol] += 1
        if src_ip is not None:
            AnomalyDetector.update(src_ip)

    @classmethod
    def summary(cls):
        return {
            "total_packets": cls.total_packets,
            "protocols": cls.protocol_count
        }
    recent_packets = deque(maxlen=20)  # last 20 packets

    @classmethod
    def add_packet(cls, packet_info):
        cls.recent_packets.append(packet_info)

    @classmethod
    def get_packets(cls):
        return list(cls.recent_packets)
