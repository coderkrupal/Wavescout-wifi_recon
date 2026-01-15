from rich.table import Table
from rich.console import Console

console = Console()

def display(networks, analyzer):
    table = Table(title="Wi-Fi Recon Scan Results")

    table.add_column("SSID")
    table.add_column("BSSID")
    table.add_column("CH")
    table.add_column("Signal")
    table.add_column("Encryption")
    table.add_column("Risk")

    for bssid, data in networks.items():
        risks = analyzer(data)
        table.add_row(
            data["ssid"],
            bssid,
            str(data["channel"]),
            str(data["signal"]),
            ", ".join(data["encryption"]) if data["encryption"] else "OPEN",
            ", ".join(risks) if risks else "OK"
        )

    console.print(table)
