import threading
import time
import subprocess
import sys

from scanner import start_scan, networks
from analyzer import assess_network
from ui import display


BANNER = """
\033[38;5;45m██╗    ██╗ █████╗ ██╗   ██╗███████╗\033[0m
\033[38;5;45m██║    ██║██╔══██╗██║   ██║██╔════╝\033[0m
\033[38;5;51m██║ █╗ ██║███████║██║   ██║█████╗  \033[0m
\033[38;5;39m██║███╗██║██╔══██║╚██╗ ██╔╝██╔══╝  \033[0m
\033[38;5;33m╚███╔███╔╝██║  ██║ ╚████╔╝ ███████╗\033[0m
\033[38;5;27m ╚══╝╚══╝ ╚═╝  ╚═╝  ╚═══╝  ╚══════╝\033[0m

\033[38;5;81m        🌊  WaveScout  🌊\033[0m
\033[38;5;75m  Passive Wi-Fi Reconnaissance Tool\033[0m
\033[38;5;69m      Monitor • Analyze • Defend\033[0m
\033[38;5;245m────────────────────────────────────\033[0m
"""

ERROR_BANNER = """
\033[38;5;196m
[!] ERROR: No Wi-Fi monitor interface detected!
------------------------------------------------
• No wireless adapter found OR
• Monitor mode is not enabled

Fix:
  sudo airmon-ng start wlan0
\033[0m
"""

def get_monitor_interface():
    try:
        output = subprocess.check_output(["iw", "dev"], stderr=subprocess.DEVNULL).decode()
        interfaces = []

        for line in output.splitlines():
            if line.strip().startswith("Interface"):
                interfaces.append(line.split()[1])

        for iface in interfaces:
            if iface.endswith("mon"):
                return iface

        return None
    except Exception:
        return None



print(BANNER)

interface = get_monitor_interface()

if not interface:
    print(ERROR_BANNER)
    sys.exit(1)

print(f"\033[38;5;82m[+] Using interface: {interface}\033[0m")
print(f"\033[38;5;82m[+] Starting WaveScout scan...\033[0m")

# Start scanner thread
scan_thread = threading.Thread(target=start_scan, args=(interface,))
scan_thread.daemon = True
scan_thread.start()

try:
    while True:
        time.sleep(5)
        display(networks, assess_network)
except KeyboardInterrupt:
    print("\n\033[38;5;214m[!] Scan stopped by user.\033[0m")
