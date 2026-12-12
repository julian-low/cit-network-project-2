import os
import platform
import time

# Endpoints matched to CIT Network Project 2 topology
TARGETS = {
    "R-WESTLANDS Loopback0": "10.127.255.1",
    "R-EASTERN Loopback0": "10.191.255.1",
    "DC-ANDOR (Westlands Root DC)": "10.64.1.2",
    "DC-TWORIVERS (Branch RODC)": "10.80.1.2",
    "DC-TOMAN (Eastern Tree DC)": "10.128.1.2",
    "LibreNMS Server (NMS/SYSLOG)": "10.128.1.20",
    "NextCloud Server (EntComms)": "10.64.1.20",
    "FS-EASTERN (File Server)": "10.128.1.15",
    "Cyberdyne DMZ Server": "10.144.0.2"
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
    print("        CIT NETWORK PROJECT - LIVE IPV4 MONITOR")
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