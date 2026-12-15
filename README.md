# Multi-Branch Network Lab

Designed and configured a multi-branch network (`HQ` and `Branch`) in Cisco Packet Tracer with automated IP addressing, internal services, and secure remote management.

* **Routing & DHCP:** Connected `192.168.1.0/24` and `192.168.3.0/24` subnets with automatic IP and DNS distribution (`192.168.1.5`) via `DHCP`.
* **Internal Web & DNS:** Hosted an intranet site (`www.company.local`) on `192.168.1.5` (`HTTP` & `DNS`) accessible across branches.
* **Security:** Enabled encrypted `SSH` (`RSA 2048`) on routers and disabled insecure `Telnet`.

### Verification
* **Topology:**
  ![Topology](Topology.png)
* **Encrypted SSH Access:**
  ![SSH Test](ssh-test.webp)
* **Internal Web & DNS:**
  ![Intranet Browser](Intranet-browser.png)

### Files
* `first real project.pkt` — Packet Tracer topology file
* `R0-HQ-config.txt` & `R1-Branch-config.txt` — Router `running-config` files

---

## شبكة مؤسسية متعددة الفروع

تصميم وتطبيق شبكة تربط بين المقر الرئيسي (`HQ`) والفرع الثاني (`Branch`) على Cisco Packet Tracer مع أتمتة العناوين وتأمين الإدارة عن بُعد.

* **الربط والعناوين:** ربط شبكتي `192.168.1.0/24` و`192.168.3.0/24` وتوزيع IP وDNS تلقائياً عبر `DHCP`.
* **الخدمات الداخلية:** استضافة موقع داخلي (`www.company.local`) على سيرفر `192.168.1.5` (`HTTP` + `DNS`) والوصول إليه من الفروع.
* **الأمان:** تفعيل `SSH` المشفر (`RSA 2048`) على الراوترات بدل `Telnet`.
* 
