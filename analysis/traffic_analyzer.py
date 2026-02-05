def analyze_packet(packet):
    protocol = "OTHER"

    if packet.haslayer("TCP"):
        protocol = "TCP"
    elif packet.haslayer("UDP"):
        protocol = "UDP"
    elif packet.haslayer("ICMP"):
        protocol = "ICMP"

    return protocol, len(packet)
