# Multi-Branch Network Lab & Automation Toolkit

مشروع شبكات يجمع بين محاكاة شبكة مؤسسية متعددة الفروع في **Cisco Packet Tracer** وأدوات تشخيص وأتمتة خفيفة بلغة **Python**.

## 1. Multi-Branch Network Lab (Cisco Packet Tracer)
تصميم وتنفيذ شبكة تربط بين **HQ** و**Branch** باستخدام **VLANs**، **Router-on-a-Stick**، **DHCP**، **DNS**، **Static Routing**، و**Extended ACL**.

### Addressing & Highlights
- **HQ:** VLAN 10 (`192.168.10.0/24`), VLAN 20 (`192.168.20.0/24`), VLAN 99 (`192.168.99.0/24` — `www.company.local` على `192.168.99.10`).
- **Inter-Router Link:** `192.168.2.0/24` (`R0-HQ`: `.1` | `R1-BR`: `.2`).
- **Branch:** `192.168.3.0/24` (`POOL-BR-30`) بعد تنظيف تعارضات `R1-BR` والسويتشات.
- **Security:** تفعيل `ACL-LAN-10` لعزل الإدارة (وفي النسخة المرجعية السابقة: SSH/RSA 2048 وتعطيل Telnet).

### Screenshots (Current Lab)
- `01-topology.png` — المخطط الكامل للشبكة.
- `02-hq-vlans-trunk.webp` — `VLANs` و`Trunking` على `SW-HQ-LAN`.
- `03-hq-routing-interfaces.webp` — واجهات وتوجيه `R0-HQ`.
- `04-branch-acl-dhcp-routing.webp` — توجيه `R1-BR`، `DHCP Pools`، `ACL-LAN-10`، واختبار العزل.
- `05-branch-dns-ping.webp` — اختبار الاتصال ونجاح `ping www.company.local` من `PC4`.

### Lab & Reference Files
- `v2-enterprise-vlans-acl.pkt` — ملف المحاكاة النهائي.
- `R0-HQ-config.txt` / `R1-Branch-config.txt` — نسخ إعدادات مرجعية.
- `Topology.png` / `Intranet-browser.png` / `ssh-test.webp` / `first real project.pkt` — لقطات وملفات النسخة المرجعية السابقة.

## 2. Network Automation Toolkit (Python)
- `host_monitor.py`: فحص الوصول إلى `127.0.0.1` و`1.1.1.1` و`8.8.8.8` وتسجيل النتائج مع الطابع الزمني في `monitor_log.txt`.
- `port_scanner.py`: تحليل المضيف/العنوان وفحص منافذ TCP الشائعة (`21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389`).

### Usage
```bash
python host_monitor.py
python port_scanner.py
