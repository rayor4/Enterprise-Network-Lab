import socket
from datetime import datetime

# قاموس بأهم المنافذ والخدمات المرتبطة بها في الشبكات
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP",
}


def scan_target(target_ip):
    print("-" * 50)
    print(f"Scanning Target: {target_ip}")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    open_ports = 0

    for port, service in COMMON_PORTS.items():
        # إنشاء اتصال TCP عبر IPv4
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)  # مهلة نصف ثانية لكل منفذ لتسريع الفحص

        result = sock.connect_ex((target_ip, port))
        if result == 0:
            print(f"[+] Port {port:<5} ({service:<7}) -> OPEN")
            open_ports += 1
        sock.close()

    print("-" * 50)
    print(f"Scan completed. Total open ports found: {open_ports}")
    print("-" * 50)


if __name__ == "__main__":
    target = input("Enter target IP or hostname (e.g., 127.0.0.1): ").strip()
    try:
        resolved_ip = socket.gethostbyname(target)
        scan_target(resolved_ip)
    except socket.gaierror:
        print("[!] Error: Unable to resolve hostname.")