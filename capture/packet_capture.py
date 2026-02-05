from scapy.all import sniff
from datetime import datetime

def capture_packets(packet_handler):
    sniff(prn=packet_handler, store=False)
