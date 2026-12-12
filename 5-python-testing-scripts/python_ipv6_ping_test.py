import os
import platform
import time

# Endpoints matched to your CIT Network Project 2 topology
TARGETS = {
    "R-WESTLANDS Loopback0": "2001:DB8:ACDC:FFFF::1",
    "R-EASTERN Loopback0": "2001:DB8:CAFE:FFFF::1",
    "DC-ANDOR (Westlands Root DC)": "2001:DB8:ACDC:1020::2",
    "DC-TWORIVERS (Branch RODC)": "2001:DB8:ACDC:2020::2",
    "DC-TOMAN (Eastern Tree DC)": "2001:DB8:CAFE:1020::2",
    "LibreNMS Server (NMS/SYSLOG)": "2001:DB8:CAFE:1020::20",
    "NextCloud Server (EntComms)": "2001:DB8:ACDC:1020::20",
    "FS-EASTERN (File Server)": "2001:DB8:CAFE:1020::15",
    "Cyberdyne DMZ Server": "2001:DB8:CAFE:0003::2"
}

def ping(host):
    is_win = platform.system().lower() == "windows"
    param = "-n 1" if is_win else "-c 1"
    timeout = "-w 1000" if is_win else "-W 1"
    null_dev = "NUL" if is_win else "/dev/null"
    return os.system(f"ping {param} {timeout} {host} > {null_dev} 2>&1") == 0

def display_status():
    os.system("cls" if platform.system().lower() == "windows" else "clear")
    print("=" * 56)
    print("        CIT NETWORK PROJECT - LIVE SLA MONITOR")
    print("=" * 56)
    for name, ip in TARGETS.items():
        status = "\033[92m[ ONLINE ]\033[0m" if ping(ip) else "\033[91m[ OFFLINE ]\033[0m"
        print(f"{name:<32} {ip:<15} {status}")
    print("=" * 56)
    print("Refreshing every 5s... Press Ctrl+C to stop.")

if __name__ == "__main__":
    try:
        while True:
            display_status()
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nMonitor stopped.")