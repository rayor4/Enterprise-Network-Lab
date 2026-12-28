Multi-Branch Network Lab & Automation Toolkit

A networking portfolio project combining a multi-branch corporate network in Cisco Packet Tracer with lightweight Python diagnostic scripts.

1. Multi-Branch Network Lab (Cisco Packet Tracer)

Designed and verified a multi-site network connecting HQ and Branch using VLANs, Router-on-a-Stick, DHCP, DNS, Static Routing, and Extended ACLs.

Addressing & Highlights

- HQ: VLAN 10 ("192.168.10.0/24"), VLAN 20 ("192.168.20.0/24"), VLAN 99 ("192.168.99.0/24" — "www.company.local" at "192.168.99.10").
- Inter-Router Link: "192.168.2.0/24" ("R0-HQ": ".1" | "R1-BR": ".2").
- Branch: "192.168.3.0/24" ("POOL-BR-30") after cleaning "R1-BR" and switch conflicts.
- Security: "ACL-LAN-10" isolating management traffic (legacy reference lab: SSH/RSA 2048, Telnet disabled).

### Verification Screenshots

![Network Topology](https://raw.githubusercontent.com/rayor4/Enterprise-Network-Lab/main/%E2%80%8B01-topology.png)

![HQ VLANs and Trunking](https://raw.githubusercontent.com/rayor4/Enterprise-Network-Lab/main/%E2%80%8B02-hq-vlans-trunk.webp)

![HQ Routing and Interfaces](https://raw.githubusercontent.com/rayor4/Enterprise-Network-Lab/main/%E2%80%8B03-hq-routing-interfaces.webp)

![Branch Routing, DHCP, and ACL](https://raw.githubusercontent.com/rayor4/Enterprise-Network-Lab/main/%E2%80%8B04-branch-acl-dhcp-routing.webp)

![Branch DNS and Ping](https://raw.githubusercontent.com/rayor4/Enterprise-Network-Lab/main/%E2%80%8B05-branch-dns-ping.webp)

Direct Screenshot Links

- "01-topology.png" (https://github.com/rayor4/Enterprise-Network-Lab/blob/main/%E2%80%8B01-topology.png)
- "02-hq-vlans-trunk.webp" (https://github.com/rayor4/Enterprise-Network-Lab/blob/main/%E2%80%8B02-hq-vlans-trunk.webp)
- "03-hq-routing-interfaces.webp" (https://github.com/rayor4/Enterprise-Network-Lab/blob/main/%E2%80%8B03-hq-routing-interfaces.webp)
- "04-branch-acl-dhcp-routing.webp" (https://github.com/rayor4/Enterprise-Network-Lab/blob/main/%E2%80%8B04-branch-acl-dhcp-routing.webp)
- "05-branch-dns-ping.webp" (https://github.com/rayor4/Enterprise-Network-Lab/blob/main/%E2%80%8B05-branch-dns-ping.webp)

Lab & Reference Files

- "v2-enterprise-vlans-acl.pkt" — Final Packet Tracer lab.
- "R0-HQ-config.txt" / "R1-Branch-config.txt" — Reference router configs.
- "Topology.png" / "Intranet-browser.png" (https://github.com/rayor4/Enterprise-Network-Lab/blob/main/Intranet-browser.png) / "ssh-test.webp" / "first real project.pkt" — Legacy reference files.

2. Network Automation Toolkit (Python)

- "host_monitor.py": Pings "127.0.0.1", "1.1.1.1", and "8.8.8.8", measures latency, and logs timestamps to "monitor_log.txt".
- "port_scanner.py": Resolves a host/IP and scans common TCP ports ("21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389").

Usage

python host_monitor.py
python port_scanner.py
