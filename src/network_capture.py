from datetime import datetime, timezone
from scapy.all import sniff, IP, TCP, UDP

def packet_summary(packet):
    if IP not in packet:
        return None
    proto = "TCP" if TCP in packet else "UDP" if UDP in packet else str(packet[IP].proto)
    src_port = packet[TCP].sport if TCP in packet else packet[UDP].sport if UDP in packet else None
    dst_port = packet[TCP].dport if TCP in packet else packet[UDP].dport if UDP in packet else None
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source_ip": packet[IP].src,
        "destination_ip": packet[IP].dst,
        "protocol": proto,
        "source_port": src_port,
        "destination_port": dst_port,
        "packet_bytes": len(packet),
    }

def capture_packets(count=30, timeout=10, interface=None):
    """Capture a bounded number of packets. Use only on networks you own/are authorised to monitor."""
    captured = []
    def handle(packet):
        item = packet_summary(packet)
        if item:
            captured.append(item)
    sniff(prn=handle, store=False, count=count, timeout=timeout, iface=interface)
    return captured
