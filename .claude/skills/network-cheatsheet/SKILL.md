---
name: network-cheatsheet
description: Add or update the network troubleshooting command cheat sheets in Network-Roadmap/cheatsheets (ping/traceroute/route, Cisco, FortiGate, Palo Alto, Check Point, troubleshooting flow) and their detailed "explained" versions. Use for "รวมคำสั่ง", "คำสั่งตรวจเช็ค", a new vendor/OS, or explaining command output line by line.
---

# Command cheat sheets

`Network-Roadmap/cheatsheets/`:
| File | Content |
|---|---|
| `01-ping-traceroute-route.md` | ping, traceroute/tracert/mtr, route, DNS, port tests, iperf3, tcpdump on Windows/Linux/macOS |
| `02-cisco.md` | IOS/IOS-XE/NX-OS: system, interface, VLAN/STP/MAC, OSPF/BGP/HSRP, ACL/NAT/VPN, capture |
| `03-fortigate.md` | system, interface, routing, ping from source, policy/session, debug flow, sniffer, IPsec, SD-WAN, HA, logs |
| `04-paloalto-checkpoint.md` | Palo Alto, Check Point, Linux firewall + cross-vendor comparison table |
| `05-troubleshooting-flow.md` | step order + command sets per common incident |
| `README.md` | index + shortest troubleshooting sequence + safety note |
| `explained/NN-…-explained.md` + `explained/README.md` | same topics, in depth: principle, sample output explained line by line, case studies |

## Format
- Short cheat sheet: grouped tables `| คำสั่ง | ใช้ทำอะไร |` or ``` blocks with `# comment` in Thai; include "how to read the result" (good vs bad output, key fields).
- Explained version: for each command — หลักการ → ตัวอย่างผลลัพธ์จริง (```) → อธิบายทีละบรรทัด → อาการผิดปกติที่ควรสังเกต → กรณีศึกษา. Beginner-friendly Thai, terms in English.
- Keep the safety note: show/get/ping are safe; debug/clear/reboot/config changes on production follow change process, always turn debug off. Commands vary by OS version — check with `?` / vendor docs.
- Blank lines around every table. Cross-link: cheat sheet ↔ explained ↔ related lessons (`../lessons/LNN-…`) ↔ `tools/netcollect` (automating the same commands).
- When a cheat-sheet command is automated in netcollect, keep the mapping table in `tools/netcollect/README.md` in sync.

After adding a file: update both READMEs (cheatsheets + explained) and the link in `Network-Roadmap/README.md` if it's a new topic; commit + push.
