# 🎯 แผนเร่งสอบ CCNA ภายในสิ้นเดือน ธ.ค. 2569 (6–31 ธ.ค.)

> **เวลาเรียน:** วันธรรมดา 3–4 ชม. · เสาร์–อาทิตย์ทั้งวัน (~8 ชม.) → รวมประมาณ **120 ชม. ใน 26 วัน**
> **วันสอบที่แนะนำ:** **พุธ 30 ธ.ค.** (สำรอง พฤ. 31 ธ.ค. — วันส่งท้ายปี ศูนย์สอบบางแห่งอาจปิด ให้เช็คตอนจอง)

> ⚠️ **ตรงไปตรงมา:** ปกติ Roadmap นี้ใช้ 5–7 เดือนกว่าจะพร้อม CCNA (Tier 1–6) แผนนี้บีบเหลือ ~4 สัปดาห์ จึงเลือก **เฉพาะ Level ที่ตรงกับหัวข้อสอบ** และตัดส่วนที่ไม่ออกสอบ (เช่น BGP, EIGRP, เครื่องมือ Linux เชิงลึก)
> เหมาะถ้ามีพื้นฐานมาบ้าง ถ้าเริ่มจากศูนย์จะหนักมาก — ใช้ **กฎ Go/No-go** ท้ายไฟล์ตัดสินใจก่อนสอบจริง

---

## หัวข้อสอบ CCNA 200-301 (v1.1) ↔ บทเรียนในคลังนี้

| หมวด (น้ำหนักโดยประมาณ) | Level ที่ใช้ |
|---|---|
| Network Fundamentals (20%) | 1–5, 6–10, 11–14, 18–19, 40, 73, 75 (+ ส่วน concept ของ 78) |
| Network Access (20%) | 29, 31–39, 51–52 |
| IP Connectivity (25%) | 41–43, 45, 50 |
| IP Services (10%) | 15–17, 54–55 |
| Security Fundamentals (15%) | 38, 53, 56, 58–59 (concept), 61, 63, 66 |
| Automation & Programmability (10%) | 82, 83, 85 (concept), 88 |

> ตรวจรายการหัวข้อสอบล่าสุดที่หน้า *CCNA Exam Topics* ของ Cisco ก่อนเริ่ม — น้ำหนักและหัวข้ออาจปรับ

## 🪜 4 ระดับความสามารถ (ใช้วัดทุกหัวข้อ)

| ระดับ | ชื่อ | วัดผลอย่างไร | ต้องถึงเมื่อไร |
|---|---|---|---|
| **1** | รู้จัก (Concept) | อธิบายให้คนอื่นฟังได้ ตอบแบบทดสอบท้ายบท ≥ 8/10 | ทุกหัวข้อ ภายในวันที่เรียน |
| **2** | ตั้งค่าได้ (Configure) | ตั้งค่าใน Packet Tracer ได้เองโดยไม่เปิดโน้ต และตรวจด้วยคำสั่ง `show` ได้ | ทุกหัวข้อที่มี config ภายในวันที่เรียน |
| **3** | แก้ปัญหาได้ (Troubleshoot) — **ระดับสอบ CCNA** | มีคนทำ lab พัง (หรือใช้ lab แก้ปัญหา) แล้วหาสาเหตุได้ภายใน 10 นาที อ่าน output แล้วบอกได้ว่าผิดตรงไหน | ทุกหัวข้อ ภายใน 27 ธ.ค. |
| **4** | ใช้งานจริง (Advanced / Work-ready) | ออกแบบ + ทำ config มาตรฐาน + เอกสาร + แผน rollback ให้สำนักงานจริงได้ ทำหลายยี่ห้อ/อัตโนมัติได้ | หลังสอบ ตาม **แผน Advanced ม.ค.** ท้ายไฟล์ |

### เป้าหมายแต่ละระดับตามหมวด

| หมวด | ระดับ 1–2 (รู้ + ตั้งค่า) | ระดับ 3 (แก้ปัญหา = สอบ) | ระดับ 4 (ใช้ในงานจริง) |
|---|---|---|---|
| IP / Subnetting / IPv6 | แบ่ง subnet, ตั้ง IP/gateway, IPv6 address | หา IP ผิดวง/ซ้ำ/gateway ผิดจากอาการ | ทำ **IP plan ทั้งองค์กร** (สาขา, VLAN, summarization, IPv6) ลง NetBox/Excel |
| Switching (VLAN, Trunk, STP, EtherChannel) | ตั้ง VLAN/trunk/LACP/root bridge | trunk ไม่ขึ้น, native VLAN mismatch, STP block ผิดเส้น, Po suspended | **มาตรฐาน config switch** ทั้งตึก (template, port description, BPDU guard, storm control) + แผนผัง L2 |
| Wireless | สร้าง WLAN บน WLC, WPA2/WPA3 | client ต่อไม่ได้/หลุดบ่อย (channel, auth, VLAN) | site survey, แยก SSID พนักงาน/แขก + 802.1X จริง |
| Routing (Static, OSPF, FHRP) | static/default/floating, OSPF single area, HSRP | neighbor ไม่ขึ้น, route ไม่เข้า table, เส้นทางผิด | OSPF multi-area + authentication, BGP กับ ISP 2 ราย, failover test |
| IP Services (DHCP, DNS, NAT, NTP, Syslog, SNMP, QoS) | ตั้ง DHCP/relay, PAT, NTP, syslog | ได้ IP 169.254, NAT ไม่แปลง, เวลาไม่ตรง | Monitoring จริง (SNMPv3 + Grafana/Zabbix), QoS ให้ VoIP |
| Security (ACL, Port security, L2 security, AAA) | ACL standard/extended, port security, SSH-only | ACL บล็อกผิด/ลำดับผิด, err-disabled | **hardening checklist** ทุกเครื่อง, TACACS+/RADIUS, firewall policy บน FortiGate/Palo Alto |
| Automation | อ่าน JSON, รู้จัก REST/SDN/Ansible | อ่านผล API แล้วตีความได้ | **เก็บข้อมูลทุกเครื่องด้วย Python** ([netcollect](tools/netcollect/README.md)), backup config อัตโนมัติ |

> วิธีใช้: ในตารางรายวันด้านล่าง ทำแต่ละบทให้ถึง **ระดับ 2** ในวันนั้น · ใช้วันเสาร์–อาทิตย์ดันหัวข้อของสัปดาห์ให้ถึง **ระดับ 3** · ระดับ 4 เก็บไว้หลังสอบ (ถ้ามีเวลาเหลือในวันไหน ให้ทำข้อระดับ 4 ของหมวดนั้นล่วงหน้าได้)

## สิ่งที่ต้องเตรียมวันแรก

- [ ] เปิด **[ห้องแล็บวง LAN](tools/lan-lab/README.md)** ไว้ทำโจทย์ Easy → Medium → Hard ระหว่างสัปดาห์ 1 (ฝึกระดับ 1–3 เรื่อง IP, DHCP, ARP, สวิตช์/ฮับ, ไฟร์วอลล์)
- [ ] ติดตั้ง **Cisco Packet Tracer** (ฟรีผ่าน Cisco Networking Academy) — ดู [L28](lessons/L28-network-labs.md)
- [ ] หา **ข้อสอบเสมือน (practice exam)** อย่างน้อย 2 ชุดเต็ม สำหรับ 26–27 ธ.ค.
- [ ] **จองสอบ** ผ่าน Pearson VUE (สอบที่ศูนย์หรือออนไลน์) — อ่านเงื่อนไขเลื่อน/ยกเลิกก่อนจ่ายเงิน
- [ ] เตรียมสมุด/flashcard ไว้จด: ตาราง subnet, port สำคัญ, ค่า AD, STP port states/roles, OSPF neighbor states

## กิจวัตรทุกวัน (รวมอยู่ในเวลาเรียนแล้ว)

- 15–20 นาที **ฝึก subnetting** จับเวลา (เป้า: ข้อละ < 30 วินาที ภายในสัปดาห์ที่ 2)
- ทำ **แบบทดสอบ 10 ข้อท้ายบท** ก่อนเปิดเฉลย — ผิดข้อไหนจดลง flashcard
- ทุกบทที่มี config → **ทำ lab ใน Packet Tracer จริง** (อ่านอย่างเดียวไม่พอสำหรับข้อสอบ simulation)
- ก่อนนอน 10 นาที ทบทวน flashcard ของวันก่อน

---

## สัปดาห์ 1 — พื้นฐาน + Subnetting + IPv6 (6–11 ธ.ค.)

- [ ] **อา. 6 (~8 ชม.)** ติดตั้ง lab · อ่านเร็ว [L01](lessons/L01-network-basics.md)–[L05](lessons/L05-network-devices.md) (Network, OSI, TCP/IP, สาย/สื่อ, อุปกรณ์) · [L07 MAC & Ethernet](lessons/L07-mac-ethernet.md)
- [ ] **จ. 7 (3–4 ชม.)** [L06 เลขฐาน 2/16](lessons/L06-binary-hex.md) · [L08 IPv4](lessons/L08-ipv4-addressing.md)
- [ ] **อ. 8** [L09 Subnetting](lessons/L09-subnetting.md) ⭐ หัวใจของข้อสอบ — ทำโจทย์ให้มากที่สุด
- [ ] **พ. 9** [L10 VLSM/CIDR/Summarization](lessons/L10-vlsm-cidr-summarization.md) + subnetting drill 1 ชม.
- [ ] **พฤ. 10** [L11 ARP](lessons/L11-arp.md) · [L12 ICMP](lessons/L12-icmp-ping-traceroute.md) · [L13 TCP](lessons/L13-tcp.md) · [L14 UDP/Ports](lessons/L14-udp-ports.md)
- [ ] **ศ. 11** [L18 IPv6](lessons/L18-ipv6-basics.md) · [L19 SLAAC/NDP](lessons/L19-ipv6-slaac-ndp.md) (ชนิด address, EUI-64, ย่อ address)

## สัปดาห์ 2 — Switching, Wireless, สถาปัตยกรรม, Static routing (12–18 ธ.ค.)

- [ ] **ส. 12 (~8 ชม.)** [L29 Cisco IOS](lessons/L29-cisco-ios-basics.md) (โหมด, ตั้งค่าพื้นฐาน, SSH) · [L31 MAC table](lessons/L31-switch-mac-table.md) · [L32 VLAN](lessons/L32-vlan.md) · [L33 Trunk](lessons/L33-trunk-8021q.md) + lab
- [ ] **อา. 13 (~8 ชม.)** [L34 Inter-VLAN](lessons/L34-inter-vlan-routing.md) · [L35 STP](lessons/L35-stp.md) · [L36 RSTP](lessons/L36-rstp-mst-stp-toolkit.md) · [L37 EtherChannel/LACP](lessons/L37-etherchannel-lacp.md) + lab
- [ ] **จ. 14** [L38 Port security](lessons/L38-port-security.md) · [L39 CDP/LLDP](lessons/L39-cdp-lldp-documentation.md)
- [ ] **อ. 15** [L51 Wireless](lessons/L51-wireless-basics.md) · [L52 WLAN องค์กร](lessons/L52-wlan-enterprise.md) (AP modes, WLC, ตั้งค่า WLAN ผ่าน GUI)
- [ ] **พ. 16** [L40 Campus design](lessons/L40-campus-design.md) · [L73 Spine-Leaf](lessons/L73-dc-spine-leaf.md) · [L75 Virtualization](lessons/L75-virtualization-networking.md) (VM, container, VRF) · concept cloud จาก [L78](lessons/L78-cloud-aws-vpc.md)
- [ ] **พฤ. 17** [L41 Routing table & Static](lessons/L41-routing-table-static.md) (IPv4 + IPv6, อ่าน `show ip route` ให้คล่อง)
- [ ] **ศ. 18** [L42 Default/Floating static](lessons/L42-default-floating-ipsla.md) · [L43 Dynamic routing concepts](lessons/L43-dynamic-routing-concepts.md) (AD, metric, longest prefix match)

## สัปดาห์ 3 — OSPF, Services, Security, Automation (19–25 ธ.ค.)

- [ ] **ส. 19 (~8 ชม.)** [L45 OSPF single area](lessons/L45-ospf-single-area.md) ⭐ ทำ lab หลายรอบ (neighbor, DR/BDR, cost, passive) · [L30 Troubleshooting](lessons/L30-troubleshooting-methodology.md)
- [ ] **อา. 20 (~8 ชม.)** [L50 FHRP](lessons/L50-fhrp-hsrp-vrrp.md) · [L15 DHCP](lessons/L15-dhcp.md) (+ relay) · [L16 DNS](lessons/L16-dns.md) · [L17 NAT/PAT](lessons/L17-nat-pat.md) + lab
- [ ] **จ. 21** [L55 NTP/Syslog/SNMP](lessons/L55-ntp-syslog-snmp.md) · [L54 QoS](lessons/L54-qos.md) (concept)
- [ ] **อ. 22** [L61 Security fundamentals](lessons/L61-security-fundamentals.md) · [L56 AAA/RADIUS/TACACS+](lessons/L56-aaa-radius-tacacs.md)
- [ ] **พ. 23** [L53 ACL](lessons/L53-acl.md) ⭐ standard/extended/named + lab
- [ ] **พฤ. 24** [L63 Layer 2 security](lessons/L63-layer2-security.md) (DHCP snooping, DAI) · [L66 802.1X/WPA](lessons/L66-8021x-nac-zero-trust.md) · VPN concept จาก [L58](lessons/L58-ipsec-site-to-site.md)/[L59](lessons/L59-remote-access-vpn.md)
- [ ] **ศ. 25** [L88 SDN/Controller](lessons/L88-sdn-intent-based.md) · [L83 REST API/JSON](lessons/L83-network-apis.md) · concept [L82 Ansible](lessons/L82-ansible-network.md) · [L85 Terraform](lessons/L85-terraform.md) (+ อ่านเรื่อง AI ในงาน network ops ตามหัวข้อสอบ v1.1)

## สัปดาห์ 4 — ข้อสอบเสมือน + สอบจริง (26–31 ธ.ค.)

- [ ] **ส. 26 (~8 ชม.)** ข้อสอบเสมือนชุดที่ 1 (จับเวลาเหมือนจริง) → ทบทวนทุกข้อที่ผิด → lab รวม (VLAN + trunk + inter-VLAN + OSPF + DHCP + NAT + ACL) — คะแนน: ____ %
- [ ] **อา. 27 (~8 ชม.)** ข้อสอบเสมือนชุดที่ 2 → ทบทวนหมวดที่อ่อน · subnetting ความเร็ว — คะแนน: ____ %
- [ ] **จ. 28** ปิดจุดอ่อน + อ่าน Cheat Sheet ท้ายบทของ L09, L32–L37, L41–L45, L53 + [Cisco cheat sheet](cheatsheets/02-cisco.md)
- [ ] **อ. 29** ทบทวนเบา ๆ flashcard · เตรียมเอกสาร/บัตร/อุปกรณ์สอบ · **นอนเร็ว**
- [ ] **พ. 30 — วันสอบ CCNA** 🎯 (สำรอง 31 ธ.ค.)

---

## ✅ กฎ Go / No-go (ตัดสินเย็นวันที่ 27 ธ.ค.)

| ผลข้อสอบเสมือน 2 ชุด | ทำอะไร |
|---|---|
| ได้ **≥ 85%** ทั้งสองชุด และทำ lab รวมได้เองไม่ต้องดูโน้ต | ✅ สอบตามนัด |
| 70–84% | ทบทวนหมวดที่อ่อนอีก 1–2 สัปดาห์ แล้วเลื่อนสอบไปกลาง ม.ค. (ตามเงื่อนไขการเลื่อนของ Pearson VUE) |
| < 70% | เลื่อนไปปลาย ม.ค.–ก.พ. แล้วเรียนตาม Roadmap ปกติให้ครบ Tier 4–6 |

> เลื่อนสอบไม่ได้แปลว่าล้มเหลว — ค่าสอบแพงและต้องรอสอบซ่อมหลายวัน การสอบตอนพร้อมจริงคุ้มกว่า

---

## 🚀 แผน Advanced — ระดับ 4 ใช้งานจริง (ม.ค. 2570, 4 สัปดาห์)

> เวลาเท่าเดิม (วันธรรมดา 3–4 ชม., เสาร์–อาทิตย์ทั้งวัน) · ทุกสัปดาห์จบด้วย **ผลงานที่เอาไปใช้/โชว์ในที่ทำงานได้** เก็บลง Git เป็น portfolio
> ถ้าเลื่อนสอบ CCNA ไป ม.ค. ให้ทำแผนนี้หลังสอบผ่าน

### สัปดาห์ A — ออกแบบและเอกสารเครือข่ายสำนักงาน
- [ ] วันธรรมดา: [L92 Design methodology](lessons/L92-network-design-methodology.md) · [L95 Change/ITIL/Documentation](lessons/L95-change-itil-documentation.md) · [L89 NetBox](lessons/L89-netbox-source-of-truth.md)
- [ ] เสาร์–อาทิตย์ — **ผลงาน:** ออกแบบสำนักงาน 3 ชั้น + 1 สาขา: IP plan, VLAN plan, แผนผัง L2/L3 (draw.io), config template switch/router, เอกสาร HLD/LLD สั้น ๆ

### สัปดาห์ B — Routing ระดับองค์กร + Firewall
- [ ] วันธรรมดา: [L46 OSPF multi-area](lessons/L46-ospf-multi-area.md) · [L48 BGP](lessons/L48-bgp-basics.md) · [L49 BGP policy](lessons/L49-bgp-path-selection-policy.md) · [L62 Firewall/NGFW](lessons/L62-firewall-ngfw.md)
- [ ] เสาร์–อาทิตย์ — **ผลงาน:** lab (GNS3/EVE-NG/Containerlab) สำนักงานใหญ่ต่อ ISP 2 ราย ด้วย BGP + failover, OSPF ภายใน, firewall policy ตามโซน (ใช้ [FortiGate cheat sheet](cheatsheets/03-fortigate.md)) พร้อมผลทดสอบ failover

### สัปดาห์ C — VPN, Security hardening, Monitoring
- [ ] วันธรรมดา: [L58 IPsec site-to-site](lessons/L58-ipsec-site-to-site.md) (ทำจริง) · [L67 Segmentation/DMZ](lessons/L67-segmentation-dmz.md) · [L86 Monitoring](lessons/L86-monitoring-observability.md) · [L91 Advanced troubleshooting](lessons/L91-advanced-troubleshooting.md)
- [ ] เสาร์–อาทิตย์ — **ผลงาน:** VPN สาขา↔สำนักงานใหญ่, hardening checklist (SSH-only, AAA, SNMPv3, NTP, syslog, banner, ปิด service ที่ไม่ใช้) + dashboard monitoring ของ lab

### สัปดาห์ D — Automation สำหรับงานประจำวัน
- [ ] วันธรรมดา: [L81 Python](lessons/L81-python-for-network.md) · [L83 APIs](lessons/L83-network-apis.md) · [L82 Ansible](lessons/L82-ansible-network.md) · [L84 Git/CI](lessons/L84-git-cicd-netdevops.md)
- [ ] เสาร์–อาทิตย์ — **ผลงาน:** ใช้ [netcollect](tools/netcollect/README.md) กับ lab จำลอง (`python -m netcollect lab selftest`) → ทำรายงาน inventory/serial + health check อัตโนมัติ, Ansible backup config ทุกเครื่องรายวัน

> 📌 จบเดือนนี้ = ทำงานระดับ Network Engineer ได้จริง และเป็นฐานต่อ **CCNP ENCOR** หรือ **ใบรับรอง Firewall (Fortinet/Palo Alto)** ตามสายงาน

⬅️ กลับ [README หลัก](README.md) · [สารบัญบทเรียน](lessons/README.md) · [PDF สำหรับพิมพ์](print/README.md)
