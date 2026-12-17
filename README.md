# Multi-Branch Network Lab & Automation Toolkit

A comprehensive networking project combining a simulated multi-branch corporate network with lightweight Python network automation scripts.


---

## 1. Multi-Branch Network Lab (Cisco Packet Tracer)

Designed and configured a multi-branch network (**HQ and Branch**) in Cisco Packet Tracer with automated IP addressing, internal services, and secure remote management.

### Key Features
* **Routing & DHCP**: Connected `192.168.1.0/24` and `192.168.3.0/24` subnets with automatic IP and DNS distribution via DHCP.
* **Internal Web & DNS**: Hosted an intranet site (`www.company.local` on `192.168.1.5`) accessible across branches.
* **Security**: Enabled encrypted SSH (RSA 2048) on routers and disabled insecure Telnet.

### Topology
![Topology](Topology.png)

### Verification (Intranet & SSH)
![Intranet Browser](Intranet-browser.png)
![SSH Test](ssh-test.webp)



---

## 2. Network Automation Toolkit (Python Scripts)

Lightweight Python scripts built for network diagnostics, reachability monitoring, and port scanning.

### Tools Included
* **`host_monitor.py`**: Pings target hosts (`127.0.0.1`, `1.1.1.1`, `8.8.8.8`), measures round-trip latency, and appends timestamped logs to `monitor_log.txt`.
* **`port_scanner.py`**: Resolves an IP/hostname and scans common TCP ports (`21`, `22`, `23`, `25`, `53`, `80`, `110`, `143`, `443`, `445`, `3389`).

### Execution Screenshot
![Automation Toolkit Execution](image.png)

### Usage
```bash
python host_monitor.py
python port_scanner.py
