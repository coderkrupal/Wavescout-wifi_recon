from scapy.all import sniff
from scapy.layers.dot11 import Dot11, Dot11Beacon, Dot11Elt

networks = {}

def parse_beacon(packet):
    if packet.haslayer(Dot11Beacon):
        bssid = packet[Dot11].addr2

        if bssid not in networks:
            ssid = packet[Dot11Elt].info.decode(errors="ignore")
            stats = packet[Dot11Beacon].network_stats()

            networks[bssid] = {
                "ssid": ssid if ssid else "<Hidden>",
                "channel": stats.get("channel"),
                "encryption": stats.get("crypto"),
                "signal": packet.dBm_AntSignal if hasattr(packet, "dBm_AntSignal") else "N/A"
            }

def start_scan(interface):
    sniff(iface=interface, prn=parse_beacon, store=False)
