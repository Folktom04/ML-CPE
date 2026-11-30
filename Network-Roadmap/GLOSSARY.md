# 📚 อภิธานศัพท์ A–Z (Glossary)

> ศัพท์เฉพาะ 447 คำที่ใช้ในบทเรียน Level 1–100 พร้อมชื่อเต็ม ความหมายสั้น ๆ และบทที่พบ
> (บทแรกที่พบเป็นลิงก์) · ไฟล์นี้สร้างอัตโนมัติจาก [`glossary.yaml`](glossary.yaml) ด้วย `python3 scripts/glossary.py` — แก้คำอธิบายที่ glossary.yaml แล้วรันใหม่

[#](#ตัวเลข) · [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [X](#x) · [Y](#y) · [Z](#z)

## ตัวเลข

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **802.1Q** | — | มาตรฐานการติด tag VLAN บน trunk | [L02](lessons/L02-osi-model.md), L03, L07, L26, L32, L33 …(+2) |
| **802.1X** | — | มาตรฐานยืนยันตัวตนก่อนให้เข้าเครือข่าย (สาย/Wi-Fi) | [L03](lessons/L03-tcp-ip-model.md), L07, L11, L27, L32, L38 …(+11) |

## A

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **AAA** | Authentication, Authorization, Accounting | ยืนยันตัวตน กำหนดสิทธิ์ และบันทึกการใช้งาน | [L40](lessons/L40-campus-design.md), L55, L56, L61, L69, L92 …(+1) |
| **ABR** | Area Border Router | router OSPF ที่อยู่ระหว่าง area | [L46](lessons/L46-ospf-multi-area.md) |
| **Access port** | — | พอร์ต switch ที่อยู่ใน VLAN เดียว (ต่อเครื่องผู้ใช้) | [L31](lessons/L31-switch-mac-table.md), L32, L36, L38, L63, L75 |
| **ACK** | — | แฟล็ก TCP ยืนยันว่าได้รับข้อมูลแล้ว | [L01](lessons/L01-network-basics.md), L13, L14, L23, L24, L70 …(+3) |
| **ACL** | Access Control List | รายการกฎอนุญาต/ปฏิเสธ traffic | [L05](lessons/L05-network-devices.md), L29, L34, L40, L45, L50 …(+18) |
| **Administrative Distance** | — | ค่าความน่าเชื่อถือของแหล่ง route ยิ่งน้อยยิ่งเชื่อ | [L41](lessons/L41-routing-table-static.md) |
| **ADR** | Architecture Decision Record | บันทึกการตัดสินใจทางสถาปัตยกรรมพร้อมเหตุผล | [L92](lessons/L92-network-design-methodology.md), L100 |
| **AES** | Advanced Encryption Standard | อัลกอริทึมเข้ารหัสมาตรฐาน | [L20](lessons/L20-http-https-tls.md), L55, L65 |
| **Ansible** | — | เครื่องมือ automation ที่เขียนขั้นตอนเป็นไฟล์ YAML | [L33](lessons/L33-trunk-8021q.md), L39, L81, L82, L85, L89 …(+1) |
| **Anycast** | — | IP เดียวกันอยู่หลายที่ ผู้ใช้ไปถึงจุดที่ใกล้ที่สุด | [L08](lessons/L08-ipv4-addressing.md), L16, L18, L40, L50, L70 …(+5) |
| **AP** | Access Point | อุปกรณ์ปล่อยสัญญาณ Wi-Fi ให้เครื่องเชื่อมต่อ | [L01](lessons/L01-network-basics.md), L04, L05, L15, L31, L32 …(+16) |
| **API** | Application Programming Interface | ช่องทางให้โปรแกรมสั่งงาน/ดึงข้อมูลจากระบบ | [L20](lessons/L20-http-https-tls.md), L25, L29, L65, L66, L71 …(+12) |
| **APIPA** | Automatic Private IP Addressing | IP 169.254.x.x ที่ Windows ตั้งเองเมื่อขอ DHCP ไม่ได้ | [L08](lessons/L08-ipv4-addressing.md), L15 |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน | [L02](lessons/L02-osi-model.md), L03, L05, L06, L07, L08 …(+26) |
| **AS-path prepend** | — | เพิ่ม AS ซ้ำใน BGP ให้เส้นทางดูไกลขึ้น | [L49](lessons/L49-bgp-path-selection-policy.md), L79 |
| **ASBR** | Autonomous System Boundary Router | router OSPF ที่นำ route จากภายนอกเข้ามา | [L46](lessons/L46-ospf-multi-area.md) |
| **ASIC** | Application-Specific Integrated Circuit | ชิปเฉพาะที่ประมวลผล packet ได้เร็วมาก | [L34](lessons/L34-inter-vlan-routing.md), L43, L87, L88, L97 |
| **ASN** | Autonomous System Number | หมายเลของค์กรในระบบ BGP | [L43](lessons/L43-dynamic-routing-concepts.md), L48, L49, L73, L79, L92 |
| **Authoritative** | — | DNS server ที่เป็นเจ้าของข้อมูลของโดเมนนั้น | [L16](lessons/L16-dns.md), L25 |
| **AWS** | Amazon Web Services | ผู้ให้บริการ cloud ของ Amazon | [L48](lessons/L48-bgp-basics.md), L67, L68, L70, L71, L72 …(+9) |
| **AZ** | Availability Zone | ศูนย์ข้อมูลแยกกันภายในภูมิภาคเดียวของ cloud | [L71](lessons/L71-load-balancing.md), L78, L79, L93 |
| **Azure** | — | ผู้ให้บริการ cloud ของ Microsoft | [L48](lessons/L48-bgp-basics.md), L67, L68, L70, L71, L72 …(+8) |

## B

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **Bandwidth** | — | ความจุสูงสุดของลิงก์ที่ส่งข้อมูลได้ต่อวินาที | [L01](lessons/L01-network-basics.md), L25, L26, L30, L35, L36 …(+27) |
| **Batfish** | — | เครื่องมือวิเคราะห์ config เครือข่ายแบบออฟไลน์ | [L84](lessons/L84-git-cicd-netdevops.md), L88, L100 |
| **BDP** | Bandwidth-Delay Product | ปริมาณข้อมูลที่อยู่ระหว่างทางได้ = bandwidth × RTT | [L13](lessons/L13-tcp.md), L90 |
| **BDR** | Backup Designated Router | router สำรองของ DR ใน OSPF | [L45](lessons/L45-ospf-single-area.md) |
| **BFD** | Bidirectional Forwarding Detection | ตรวจลิงก์เสียในระดับมิลลิวินาที | [L28](lessons/L28-network-labs.md), L40, L43, L46, L79, L93 …(+1) |
| **BGP** | Border Gateway Protocol | routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้ | [L02](lessons/L02-osi-model.md), L03, L14, L28, L41, L42 …(+26) |
| **BIA** | Business Impact Analysis | การวิเคราะห์ผลกระทบต่อธุรกิจเมื่อระบบหยุด | [L07](lessons/L07-mac-ethernet.md), L93 |
| **Botnet** | — | เครือข่ายเครื่องที่ถูกยึดและสั่งการโดยผู้โจมตี | [L70](lessons/L70-incident-response-ddos.md) |
| **BPDU** | Bridge Protocol Data Unit | ข้อความที่ switch แลกกันใน STP | [L35](lessons/L35-stp.md), L36, L63 |
| **BPDU Guard** | — | ปิดพอร์ตทันทีถ้าเจอ switch แปลกปลอม | [L29](lessons/L29-cisco-ios-basics.md), L35, L36, L40, L63 |
| **Broadcast** | — | การส่งถึงทุกเครื่องในวงเดียวกัน | [L05](lessons/L05-network-devices.md), L07, L08, L09, L10, L11 …(+21) |
| **Broadcast domain** | — | บริเวณที่ broadcast ไปถึง (ปกติเท่ากับ VLAN) | [L05](lessons/L05-network-devices.md), L11, L32, L34, L97, L99 |
| **Broadcast storm** | — | broadcast วนไม่หยุดจน network ล่ม (มักเกิดจาก loop) | [L31](lessons/L31-switch-mac-table.md), L35 |
| **BSSID** | — | MAC address ของคลื่น Wi-Fi แต่ละตัวบน AP | [L51](lessons/L51-wireless-basics.md) |
| **Bufferbloat** | — | buffer ใหญ่เกินจน latency พุ่งเมื่อลิงก์เต็ม | [L90](lessons/L90-performance-testing.md) |

## C

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **C2** | Command and Control | เครื่องสั่งการของผู้โจมตีที่มัลแวร์ติดต่อกลับ | [L61](lessons/L61-security-fundamentals.md), L64, L68, L70, L87 |
| **CA** | Certificate Authority | หน่วยงานออกใบรับรอง (certificate) | [L16](lessons/L16-dns.md), L20, L59, L65, L76, L83 |
| **CAB** | Change Advisory Board | คณะพิจารณาอนุมัติการเปลี่ยนแปลงระบบ | [L95](lessons/L95-change-itil-documentation.md) |
| **CAPEX** | Capital Expenditure | เงินลงทุนซื้อสินทรัพย์ | [L92](lessons/L92-network-design-methodology.md), L94, L100 |
| **CAPWAP** | — | protocol ระหว่าง AP กับ controller | [L52](lessons/L52-wlan-enterprise.md) |
| **CASB** | Cloud Access Security Broker | ตัวควบคุมการใช้ SaaS/cloud | [L60](lessons/L60-sdwan-sase.md), L72 |
| **CCNA** | — | ใบรับรองวิชาชีพเครือข่ายระดับต้นของ Cisco | [L28](lessons/L28-network-labs.md), L29, L99 |
| **CCNP** | — | ใบรับรองวิชาชีพเครือข่ายระดับกลางของ Cisco | [L28](lessons/L28-network-labs.md), L99 |
| **CDN** | Content Delivery Network | เครือข่าย server กระจายทั่วโลก cache เนื้อหาใกล้ผู้ใช้ | [L08](lessons/L08-ipv4-addressing.md), L61, L70, L71, L72, L78 …(+1) |
| **CDP** | Cisco Discovery Protocol | protocol ของ Cisco บอกข้อมูลอุปกรณ์ข้างเคียง | [L32](lessons/L32-vlan.md), L33, L38, L39, L63 |
| **CE** | Customer Edge | router ของลูกค้าที่ต่อกับผู้ให้บริการ | [L57](lessons/L57-wan-technologies.md), L97 |
| **Certificate** | — | ใบรับรองดิจิทัลยืนยันตัวตนของเว็บ/เครื่อง | [L02](lessons/L02-osi-model.md), L20, L25, L52, L55, L56 …(+10) |
| **CGNAT** | Carrier-Grade NAT | NAT ระดับผู้ให้บริการ ลูกค้าหลายรายใช้ IP สาธารณะร่วมกัน | [L08](lessons/L08-ipv4-addressing.md), L17, L57 |
| **CI/CD** | Continuous Integration / Continuous Delivery | การทดสอบและนำขึ้นระบบอัตโนมัติ | [L83](lessons/L83-network-apis.md), L84 |
| **CIA** | Confidentiality, Integrity, Availability | หลักความปลอดภัย 3 ด้าน: ลับ ถูกต้อง พร้อมใช้ | [L61](lessons/L61-security-fundamentals.md) |
| **CIDR** | Classless Inter-Domain Routing | การเขียนขนาดวงแบบ /24 แทน subnet mask | [L06](lessons/L06-binary-hex.md), L08, L09, L10, L18, L53 …(+4) |
| **CLI** | Command Line Interface | การสั่งงานด้วยการพิมพ์คำสั่ง | [L22](lessons/L22-wireshark.md), L23, L28, L29, L54, L60 …(+5) |
| **Client-Server** | — | รูปแบบที่เครื่องลูกข่ายขอบริการจากเครื่องแม่ข่าย | [L01](lessons/L01-network-basics.md) |
| **Cloud** | — | บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้ | [L01](lessons/L01-network-basics.md), L05, L12, L26, L28, L40 …(+35) |
| **CMDB** | Configuration Management Database | ฐานข้อมูลรายการอุปกรณ์/ระบบและความสัมพันธ์ | [L89](lessons/L89-netbox-source-of-truth.md), L95 |
| **CNAME** | — | DNS record ที่ชี้ชื่อหนึ่งไปอีกชื่อ | [L16](lessons/L16-dns.md), L77 |
| **CNI** | Container Network Interface | ปลั๊กอินที่ทำ network ให้ container/Kubernetes | [L75](lessons/L75-virtualization-networking.md), L77, L80, L88 |
| **Collision domain** | — | บริเวณที่สัญญาณชนกันได้ | [L05](lessons/L05-network-devices.md) |
| **Container** | — | การรันแอปแบบแยกส่วนเบากว่า VM (ใช้ kernel ร่วม) | [L23](lessons/L23-tcpdump.md), L26, L28, L67, L75, L76 …(+4) |
| **Containerlab** | — | เครื่องมือสร้าง lab เครือข่ายด้วย container | [L27](lessons/L27-windows-networking.md), L28, L81, L84, L93, L97 |
| **Control plane** | — | ส่วนที่คิดและตัดสินใจ (routing protocol) | [L37](lessons/L37-etherchannel-lacp.md), L40, L43, L60, L74, L77 …(+6) |
| **Convergence** | — | เวลาที่ทุก router รู้เส้นทางใหม่ตรงกันหลังมีการเปลี่ยนแปลง | [L43](lessons/L43-dynamic-routing-concepts.md), L47, L74, L93 |
| **CoS** | Class of Service | ค่าความสำคัญใน VLAN tag (L2) | [L07](lessons/L07-mac-ethernet.md), L32, L33, L54 |
| **CPE** | Customer Premises Equipment | อุปกรณ์ของผู้ให้บริการที่ติดตั้งฝั่งลูกค้า | [L57](lessons/L57-wan-technologies.md) |
| **CRC** | Cyclic Redundancy Check | การตรวจความเสียหายของ frame | [L02](lessons/L02-osi-model.md), L04, L07, L29, L31, L90 …(+1) |
| **CVE** | Common Vulnerabilities and Exposures | รหัสอ้างอิงช่องโหว่ที่เปิดเผยแล้ว | [L24](lessons/L24-nmap-discovery.md), L61, L64, L69 |
| **CVSS** | — | คะแนนความรุนแรงของช่องโหว่ 0–10 | [L61](lessons/L61-security-fundamentals.md), L69 |

## D

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **DAC** | Direct Attach Copper | สายทองแดงพร้อมหัว SFP ใช้ระยะสั้นในตู้ | [L04](lessons/L04-cabling-physical.md), L98 |
| **DAI** | Dynamic ARP Inspection | ป้องกันการปลอม ARP บน switch | [L11](lessons/L11-arp.md), L61, L63 |
| **Data plane** | — | ส่วนที่ส่ง packet จริง | [L43](lessons/L43-dynamic-routing-concepts.md), L60, L74, L80, L88, L93 …(+1) |
| **Datagram** | — | หน่วยข้อมูลของ UDP ที่ Layer 4 | [L02](lessons/L02-osi-model.md), L14 |
| **DDoS** | Distributed Denial of Service | การโจมตีด้วย traffic มหาศาลจนบริการล่ม | [L49](lessons/L49-bgp-path-selection-policy.md), L61, L62, L69, L70, L71 …(+4) |
| **Default gateway** | — | ประตูออกนอกวง (มักเป็น IP ของ router) | [L02](lessons/L02-osi-model.md), L03, L08, L11, L15, L19 …(+5) |
| **Default route** | — | เส้นทาง 0.0.0.0/0 ใช้เมื่อไม่มีเส้นทางที่ตรงกว่า | [L08](lessons/L08-ipv4-addressing.md), L41, L42, L43, L46, L49 …(+5) |
| **Defense in depth** | — | การป้องกันหลายชั้นซ้อนกัน | [L61](lessons/L61-security-fundamentals.md), L72 |
| **DH** | Diffie-Hellman | วิธีแลกกุญแจลับผ่านช่องทางเปิด | [L58](lessons/L58-ipsec-site-to-site.md), L65 |
| **DHCP** | Dynamic Host Configuration Protocol | แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ | [L02](lessons/L02-osi-model.md), L03, L05, L07, L08, L11 …(+31) |
| **DHCP relay** | — | การส่งต่อคำขอ DHCP ข้ามวงไปยัง server | [L15](lessons/L15-dhcp.md), L32, L99 |
| **DHCP snooping** | — | ป้องกัน DHCP server ปลอมบน switch | [L11](lessons/L11-arp.md), L15, L38, L61, L63 |
| **DHCPv6** | — | DHCP สำหรับ IPv6 | [L15](lessons/L15-dhcp.md), L18, L19, L63 |
| **DIA** | Dedicated Internet Access | อินเทอร์เน็ตเฉพาะองค์กร มี SLA | [L57](lessons/L57-wan-technologies.md), L60, L92, L100 |
| **Direct Connect** | — | วงจรส่วนตัวเชื่อมองค์กรกับ AWS | [L78](lessons/L78-cloud-aws-vpc.md), L79 |
| **DLP** | Data Loss Prevention | ระบบป้องกันข้อมูลสำคัญรั่วไหล | [L59](lessons/L59-remote-access-vpn.md), L61, L62, L72 |
| **DMVPN** | Dynamic Multipoint VPN | VPN ที่สาขาสร้างอุโมงค์หากันได้เอง (Cisco) | [L57](lessons/L57-wan-technologies.md), L58 |
| **DMZ** | Demilitarized Zone | โซนกลางสำหรับ server ที่เปิดให้ภายนอกเข้าถึง | [L05](lessons/L05-network-devices.md), L34, L38, L39, L62, L64 …(+5) |
| **DNAT** | Destination NAT | แปลง IP ปลายทาง (เช่น เปิดบริการให้ภายนอก) | [L17](lessons/L17-nat-pat.md), L76, L77 |
| **DNS** | Domain Name System | ระบบแปลงชื่อโดเมนเป็น IP | [L02](lessons/L02-osi-model.md), L03, L08, L11, L12, L14 …(+40) |
| **DNSSEC** | — | การลงลายเซ็นข้อมูล DNS ป้องกันการปลอม | [L16](lessons/L16-dns.md) |
| **Docker** | — | แพลตฟอร์มสร้างและรัน container | [L75](lessons/L75-virtualization-networking.md), L76, L89 |
| **DORA** | Discover-Offer-Request-Acknowledge | 4 ขั้นตอนการขอ IP จาก DHCP | [L15](lessons/L15-dhcp.md), L99 |
| **DSCP** | Differentiated Services Code Point | ค่าใน IP header บอกระดับความสำคัญของ traffic | [L54](lessons/L54-qos.md), L91, L92, L97, L98, L100 |
| **DTP** | Dynamic Trunking Protocol | protocol ของ Cisco ตกลงเปิด trunk อัตโนมัติ (ควรปิด) | [L32](lessons/L32-vlan.md), L33, L63 |

## E

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **EAP** | Extensible Authentication Protocol | กรอบวิธียืนยันตัวตนที่ 802.1X ใช้ | [L66](lessons/L66-8021x-nac-zero-trust.md) |
| **EAP-TLS** | — | EAP ที่ใช้ certificate ยืนยันตัวตน (ปลอดภัยที่สุด) | [L52](lessons/L52-wlan-enterprise.md), L65, L66, L100 |
| **eBGP** | — | BGP ระหว่างต่าง AS | [L41](lessons/L41-routing-table-static.md), L48, L49, L73, L74, L97 …(+2) |
| **eBPF** | — | เทคโนโลยีรันโปรแกรมใน Linux kernel ใช้ทำ network/security | [L77](lessons/L77-kubernetes-networking.md), L79, L80 |
| **ECMP** | Equal-Cost Multi-Path | ใช้หลายเส้นทางที่ต้นทุนเท่ากันพร้อมกัน | [L01](lessons/L01-network-basics.md), L40, L41, L43, L45, L73 …(+7) |
| **ECN** | Explicit Congestion Notification | การแจ้งว่าเครือข่ายเริ่มแออัดโดยไม่ต้องทิ้ง packet | [L98](lessons/L98-ai-hpc-networking.md) |
| **EDR** | Endpoint Detection and Response | ระบบตรวจจับภัยบนเครื่องผู้ใช้/server | [L61](lessons/L61-security-fundamentals.md), L64, L66, L68, L70 |
| **EGP** | Exterior Gateway Protocol | routing protocol ระหว่างองค์กร (BGP) | [L43](lessons/L43-dynamic-routing-concepts.md), L49 |
| **EIGRP** | Enhanced Interior Gateway Routing Protocol | routing protocol ของ Cisco | [L41](lessons/L41-routing-table-static.md), L43, L44, L46, L47, L49 …(+1) |
| **Encapsulation** | — | การห่อข้อมูลด้วย header ของแต่ละ layer ก่อนส่ง | [L02](lessons/L02-osi-model.md), L34, L74, L88 |
| **EoL** | End of Life | ผู้ผลิตหยุดสนับสนุนอุปกรณ์รุ่นนั้น | [L69](lessons/L69-pentest-authorized.md), L94 |
| **ESP** | Encapsulating Security Payload | ส่วนของ IPsec ที่เข้ารหัสข้อมูล | [L17](lessons/L17-nat-pat.md), L58, L59 |
| **EtherChannel** | — | การรวมหลายลิงก์เป็นลิงก์เดียว | [L26](lessons/L26-linux-networking.md), L31, L36, L37, L40, L43 …(+3) |
| **EUI-64** | — | วิธีสร้างส่วน host ของ IPv6 จาก MAC address | [L19](lessons/L19-ipv6-slaac-ndp.md) |
| **EVE-NG** | — | แพลตฟอร์มจำลองเครือข่ายหลายยี่ห้อสำหรับฝึก | [L27](lessons/L27-windows-networking.md), L28 |
| **EVPN** | Ethernet VPN | ใช้ BGP แจ้งข้อมูล MAC/IP ให้ VXLAN | [L28](lessons/L28-network-labs.md), L48, L73, L74, L75, L94 …(+1) |
| **ExpressRoute** | — | วงจรส่วนตัวเชื่อมองค์กรกับ Azure | [L48](lessons/L48-bgp-basics.md), L78, L79 |

## F

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **Failover** | — | การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย | [L11](lessons/L11-arp.md), L15, L17, L27, L40, L42 …(+13) |
| **FCS** | Frame Check Sequence | ค่าท้าย frame สำหรับตรวจว่าข้อมูลเสียหายไหม | [L07](lessons/L07-mac-ethernet.md), L31 |
| **FHRP** | First Hop Redundancy Protocol | กลุ่ม protocol ทำ gateway สำรอง | [L40](lessons/L40-campus-design.md), L50, L74 |
| **FIB** | Forwarding Information Base | ตารางที่ใช้ส่ง packet จริงใน hardware | [L43](lessons/L43-dynamic-routing-concepts.md), L88 |
| **Fiber** | — | สายใยแก้วนำแสง ส่งได้ไกลและเร็ว | [L01](lessons/L01-network-basics.md), L03, L04, L40, L43, L98 …(+1) |
| **FIN** | — | แฟล็ก TCP ปิดการเชื่อมต่อแบบปกติ | [L13](lessons/L13-tcp.md), L23 |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย | [L01](lessons/L01-network-basics.md), L02, L05, L11, L12, L13 …(+57) |
| **Floating static** | — | static route สำรองที่ใช้เมื่อเส้นทางหลักหาย | [L41](lessons/L41-routing-table-static.md), L42 |
| **FQDN** | Fully Qualified Domain Name | ชื่อเต็มของเครื่อง เช่น www.example.com | [L16](lessons/L16-dns.md), L58, L77 |
| **Frame** | — | หน่วยข้อมูลที่ Layer 2 (มี MAC address) | [L02](lessons/L02-osi-model.md), L03, L05, L06, L07, L11 …(+16) |
| **FTP** | File Transfer Protocol | protocol โอนไฟล์ (ไม่เข้ารหัส) | [L03](lessons/L03-tcp-ip-model.md), L13, L14, L17 |
| **Full duplex** | — | ส่งและรับได้พร้อมกัน | [L05](lessons/L05-network-devices.md), L07, L13, L36, L51 |

## G

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **Gateway** | — | อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น | [L02](lessons/L02-osi-model.md), L05, L06, L07, L08, L11 …(+44) |
| **GCP** | Google Cloud Platform | ผู้ให้บริการ cloud ของ Google | [L71](lessons/L71-load-balancing.md), L78, L79 |
| **Git** | — | ระบบเก็บประวัติการแก้ไขไฟล์/โค้ด | [L28](lessons/L28-network-labs.md), L81, L82, L83, L84, L85 …(+5) |
| **GLBP** | Gateway Load Balancing Protocol | gateway สำรองที่กระจายโหลดด้วย (Cisco) | [L49](lessons/L49-bgp-path-selection-policy.md), L50 |
| **gNMI** | — | protocol จัดการและดึง telemetry ผ่าน gRPC | [L73](lessons/L73-dc-spine-leaf.md), L82, L83, L88, L90, L98 |
| **GNS3** | — | โปรแกรมจำลองเครือข่ายสำหรับฝึก | [L27](lessons/L27-windows-networking.md), L28 |
| **GPU** | Graphics Processing Unit | หน่วยประมวลผลกราฟิก ใช้เทรน AI | [L73](lessons/L73-dc-spine-leaf.md), L98 |
| **Grafana** | — | เครื่องมือทำ dashboard กราฟ | [L55](lessons/L55-ntp-syslog-snmp.md), L80, L86, L100 |
| **GRE** | Generic Routing Encapsulation | อุโมงค์ห่อ packet แบบไม่เข้ารหัส | [L18](lessons/L18-ipv6-basics.md), L57, L58 |
| **GSLB** | Global Server Load Balancing | กระจายผู้ใช้ไปหลาย data center ด้วย DNS | [L71](lessons/L71-load-balancing.md), L93 |
| **GUI** | Graphical User Interface | หน้าจอแบบกราฟิกให้คลิกใช้งาน | [L21](lessons/L21-os-network-commands.md), L23, L24, L28, L29, L75 …(+2) |

## H

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **HA** | High Availability | การออกแบบให้ระบบพร้อมใช้งานต่อเนื่องแม้บางส่วนเสีย | [L34](lessons/L34-inter-vlan-routing.md), L40, L52, L58, L62, L64 …(+10) |
| **Half duplex** | — | ส่งหรือรับได้ทีละทาง | [L05](lessons/L05-network-devices.md), L07, L51 |
| **Hash** | — | ค่าสรุปคงที่ที่คำนวณจากข้อมูล ใช้ตรวจความถูกต้องหรือเลือกลิงก์/เส้นทาง | [L14](lessons/L14-udp-ports.md), L29, L37, L43, L61, L64 …(+13) |
| **Header** | — | ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ | [L01](lessons/L01-network-basics.md), L02, L03, L12, L13, L14 …(+19) |
| **Health check** | — | การตรวจเป็นระยะว่า server ยังพร้อมให้บริการ | [L21](lessons/L21-os-network-commands.md), L71, L78 |
| **HLD** | High-Level Design | เอกสารออกแบบภาพรวม (ทำอะไร/ทำไม) | [L92](lessons/L92-network-design-methodology.md), L100 |
| **Hop** | — | การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง | [L01](lessons/L01-network-basics.md), L02, L07, L12, L18, L28 …(+19) |
| **HSRP** | Hot Standby Router Protocol | gateway สำรองแบบ active/standby ของ Cisco | [L36](lessons/L36-rstp-mst-stp-toolkit.md), L49, L50, L74, L91, L93 |
| **HTTP** | HyperText Transfer Protocol | protocol ของเว็บ | [L01](lessons/L01-network-basics.md), L02, L03, L14, L19, L20 …(+14) |
| **HTTPS** | — | HTTP ที่เข้ารหัสด้วย TLS | [L11](lessons/L11-arp.md), L14, L16, L19, L20, L22 …(+8) |
| **Hub** | — | อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต | [L01](lessons/L01-network-basics.md), L02, L05, L07, L31, L36 …(+8) |
| **Hybrid cloud** | — | การใช้ on-premises ร่วมกับ cloud | [L48](lessons/L48-bgp-basics.md), L79 |
| **Hypervisor** | — | ซอฟต์แวร์ที่รันเครื่องเสมือนหลายเครื่องบนเครื่องจริง | [L28](lessons/L28-network-labs.md), L33, L67, L73, L74, L75 …(+2) |

## I

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **IaC** | Infrastructure as Code | การกำหนดโครงสร้างระบบด้วยโค้ด | [L79](lessons/L79-hybrid-multicloud.md), L85 |
| **iBGP** | — | BGP ภายใน AS เดียวกัน | [L41](lessons/L41-routing-table-static.md), L48, L49, L73, L97, L99 |
| **ICMP** | Internet Control Message Protocol | protocol แจ้งสถานะ/ข้อผิดพลาด ใช้กับ ping | [L02](lessons/L02-osi-model.md), L03, L11, L12, L14, L18 …(+8) |
| **ICMPv6** | — | ICMP ของ IPv6 (รวม NDP ด้วย ห้ามบล็อกทั้งหมด) | [L11](lessons/L11-arp.md), L12, L18, L19, L53, L91 |
| **ICS** | Industrial Control System | ระบบควบคุมอุตสาหกรรม | [L19](lessons/L19-ipv6-slaac-ndp.md) |
| **Idempotent** | — | รันซ้ำกี่ครั้งก็ได้ผลเหมือนเดิม | [L81](lessons/L81-python-for-network.md), L82 |
| **IDS** | Intrusion Detection System | ระบบตรวจจับการบุกรุก (แจ้งเตือน) | [L64](lessons/L64-ids-ips.md), L73, L78, L100 |
| **IEEE** | — | องค์กรกำหนดมาตรฐาน เช่น Ethernet และ Wi-Fi | [L01](lessons/L01-network-basics.md), L03, L33, L35, L36, L37 …(+2) |
| **IETF** | — | องค์กรกำหนดมาตรฐาน protocol อินเทอร์เน็ต | [L03](lessons/L03-tcp-ip-model.md), L83, L87 |
| **IGMP** | Internet Group Management Protocol | protocol ที่เครื่องใช้สมัครรับ multicast | [L31](lessons/L31-switch-mac-table.md), L96 |
| **IGP** | Interior Gateway Protocol | routing protocol ภายในองค์กร เช่น OSPF | [L43](lessons/L43-dynamic-routing-concepts.md), L45, L48, L49, L97, L99 |
| **IKE** | Internet Key Exchange | ขั้นตอนเจรจาและแลกกุญแจของ IPsec | [L14](lessons/L14-udp-ports.md), L58, L79 |
| **Inter-VLAN routing** | — | การ route ข้าม VLAN | [L33](lessons/L33-trunk-8021q.md), L34 |
| **IOS** | Cisco Internetwork Operating System | ระบบปฏิบัติการของอุปกรณ์ Cisco | [L15](lessons/L15-dhcp.md), L17, L28, L29, L44, L79 …(+3) |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย | [L01](lessons/L01-network-basics.md), L02, L03, L04, L05, L06 …(+77) |
| **IP SLA** | — | การ probe ตรวจคุณภาพเส้นทางบน router | [L41](lessons/L41-routing-table-static.md), L42, L58, L100 |
| **IPAM** | IP Address Management | ระบบจัดการและจองการใช้ IP | [L08](lessons/L08-ipv4-addressing.md), L10, L39, L77, L78, L79 …(+4) |
| **iperf3** | — | เครื่องมือวัดความเร็วระหว่างสองเครื่อง | [L01](lessons/L01-network-basics.md), L25, L90 |
| **IPFIX** | — | มาตรฐานส่งข้อมูล flow (รุ่นมาตรฐานของ NetFlow) | [L86](lessons/L86-monitoring-observability.md), L87 |
| **IPS** | Intrusion Prevention System | ระบบป้องกันการบุกรุก (ตรวจและบล็อก) | [L05](lessons/L05-network-devices.md), L34, L59, L61, L62, L64 …(+2) |
| **IPsec** | — | ชุด protocol เข้ารหัสระดับ IP ใช้ทำ VPN | [L03](lessons/L03-tcp-ip-model.md), L14, L17, L18, L57, L58 …(+6) |
| **IPv4** | — | IP แบบ 32 บิต เช่น 192.168.1.10 | [L02](lessons/L02-osi-model.md), L03, L06, L07, L08, L16 …(+14) |
| **IPv6** | — | IP แบบ 128 บิต เช่น 2001:db8::1 | [L02](lessons/L02-osi-model.md), L03, L06, L07, L11, L12 …(+20) |
| **IR** | Incident Response | กระบวนการรับมือเหตุการณ์ด้านความปลอดภัย | [L70](lessons/L70-incident-response-ddos.md), L100 |
| **IS-IS** | — | routing protocol แบบ link-state นิยมในผู้ให้บริการ | [L28](lessons/L28-network-labs.md), L41, L43, L73, L97 |
| **ISP** | Internet Service Provider | ผู้ให้บริการอินเทอร์เน็ต | [L01](lessons/L01-network-basics.md), L03, L04, L08, L10, L16 …(+29) |
| **ITIL** | — | กรอบแนวปฏิบัติการบริหารบริการ IT | [L94](lessons/L94-capacity-cost-vendor.md), L95 |

## J

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **Jitter** | — | ความแปรปรวนของเวลาหน่วง ทำให้เสียง/วิดีโอกระตุก | [L01](lessons/L01-network-basics.md), L12, L25, L54, L57, L60 …(+3) |
| **JSON** | JavaScript Object Notation | รูปแบบข้อมูลแบบมีโครงสร้างที่ API นิยมใช้ | [L02](lessons/L02-osi-model.md), L64, L81, L83, L84, L89 |
| **Jumbo frame** | — | frame ขนาดใหญ่กว่า 1500 bytes (มัก 9000) | [L07](lessons/L07-mac-ethernet.md), L75 |

## K

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **Kubernetes** | — | ระบบจัดการ container จำนวนมากอัตโนมัติ | [L48](lessons/L48-bgp-basics.md), L65, L67, L75, L76, L77 …(+3) |

## L

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **L1** | Layer 1 (Physical) | ชั้นสายสัญญาณ แสง คลื่นวิทยุ | [L02](lessons/L02-osi-model.md), L03, L05, L30, L39, L95 |
| **L2** | Layer 2 (Data Link) | ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address | [L02](lessons/L02-osi-model.md), L03, L05, L11, L23, L29 …(+25) |
| **L3** | Layer 3 (Network) | ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing) | [L02](lessons/L02-osi-model.md), L05, L11, L12, L30, L32 …(+18) |
| **L3VPN** | — | VPN ระดับ L3 บน MPLS ของผู้ให้บริการ | [L57](lessons/L57-wan-technologies.md), L67, L74, L97 |
| **L4** | Layer 4 (Transport) | ชั้นที่ใช้ port และ TCP/UDP ส่งข้อมูลระหว่างแอป | [L02](lessons/L02-osi-model.md), L05, L13, L14, L37, L71 …(+4) |
| **L7** | Layer 7 (Application) | ชั้นแอปพลิเคชัน เช่น HTTP, DNS | [L02](lessons/L02-osi-model.md), L03, L05, L30, L62, L70 …(+5) |
| **LACP** | Link Aggregation Control Protocol | protocol มาตรฐานรวมลิงก์อัตโนมัติ | [L26](lessons/L26-linux-networking.md), L36, L37, L74, L75, L93 |
| **LAG** | Link Aggregation Group | กลุ่มลิงก์ที่รวมเป็นลิงก์เดียว | [L37](lessons/L37-etherchannel-lacp.md), L40, L75, L91, L93 |
| **LAN** | Local Area Network | เครือข่ายในพื้นที่จำกัด เช่น ในบ้านหรืออาคาร | [L01](lessons/L01-network-basics.md), L02, L04, L05, L10, L15 …(+16) |
| **Latency** | — | เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง | [L01](lessons/L01-network-basics.md), L04, L14, L30, L31, L50 …(+20) |
| **LDAP** | Lightweight Directory Access Protocol | protocol อ่านข้อมูลผู้ใช้จาก directory | [L14](lessons/L14-udp-ports.md), L27 |
| **LDP** | Label Distribution Protocol | protocol แจก label ใน MPLS | [L97](lessons/L97-mpls-segment-routing.md) |
| **Leased line** | — | วงจรเช่าส่วนตัวระหว่างสองจุด | [L01](lessons/L01-network-basics.md), L57 |
| **Least privilege** | — | ให้สิทธิ์เท่าที่จำเป็นเท่านั้น | [L14](lessons/L14-udp-ports.md), L59, L61, L66, L69, L92 |
| **Link-local** | — | address ที่ใช้ได้เฉพาะในลิงก์เดียวกัน (IPv6 fe80::) | [L08](lessons/L08-ipv4-addressing.md), L18, L19, L73, L96 |
| **LLD** | Low-Level Design | เอกสารออกแบบรายละเอียด (IP, พอร์ต, config) | [L92](lessons/L92-network-design-methodology.md), L100 |
| **LLDP** | Link Layer Discovery Protocol | protocol มาตรฐานบอกข้อมูลอุปกรณ์ข้างเคียง | [L07](lessons/L07-mac-ethernet.md), L38, L39, L89 |
| **Load Balancer** | — | อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว | [L02](lessons/L02-osi-model.md), L05, L71, L72, L73, L75 …(+5) |
| **Local Preference** | — | ค่าใน BGP เลือกทางออกภายใน AS (สูงดีกว่า) | [L49](lessons/L49-bgp-path-selection-policy.md), L79 |
| **Longest prefix match** | — | กฎเลือกเส้นทางที่เจาะจงที่สุด | [L41](lessons/L41-routing-table-static.md), L78 |
| **Loopback** | — | interface เสมือนที่ไม่มีวันล่ม ใช้อ้างอิงอุปกรณ์ | [L08](lessons/L08-ipv4-addressing.md), L17, L18, L19, L43, L45 …(+6) |
| **LSA** | Link-State Advertisement | ข้อความที่ OSPF แลกกันบอกสภาพลิงก์ | [L43](lessons/L43-dynamic-routing-concepts.md), L45, L46 |
| **LSDB** | Link-State Database | ฐานข้อมูลแผนที่เครือข่ายของ OSPF | [L43](lessons/L43-dynamic-routing-concepts.md), L45, L46 |

## M

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **MAB** | MAC Authentication Bypass | ยืนยันอุปกรณ์ด้วย MAC เมื่อทำ 802.1X ไม่ได้ | [L66](lessons/L66-8021x-nac-zero-trust.md), L100 |
| **MAC** | Media Access Control address | หมายเลขประจำการ์ดเครือข่าย 48 บิต | [L02](lessons/L02-osi-model.md), L03, L05, L06, L07, L08 …(+30) |
| **MAC address table** | — | ตารางใน switch จับคู่ MAC กับพอร์ต | [L30](lessons/L30-troubleshooting-methodology.md), L31 |
| **MAN** | Metropolitan Area Network | เครือข่ายระดับเมือง | [L01](lessons/L01-network-basics.md) |
| **Management plane** | — | ส่วนที่ใช้จัดการอุปกรณ์ (SSH, SNMP) | [L43](lessons/L43-dynamic-routing-concepts.md), L55, L60, L67, L70, L75 …(+3) |
| **mDNS** | Multicast DNS | การค้นหาอุปกรณ์ในวงเดียวกันโดยไม่ต้องมี DNS server | [L96](lessons/L96-multicast.md) |
| **MED** | Multi-Exit Discriminator | ค่าใน BGP บอกเพื่อนบ้านว่าควรเข้าทางไหน | [L49](lessons/L49-bgp-path-selection-policy.md), L79, L99 |
| **Metric** | — | ค่าต้นทุนของเส้นทาง ยิ่งน้อยยิ่งดี | [L41](lessons/L41-routing-table-static.md), L42, L43, L44, L45, L46 …(+5) |
| **Metro Ethernet** | — | วงจร Ethernet ระดับเมืองจากผู้ให้บริการ | [L01](lessons/L01-network-basics.md), L33, L57 |
| **MFA** | Multi-Factor Authentication | การยืนยันตัวตนหลายปัจจัย เช่น รหัส + มือถือ | [L14](lessons/L14-udp-ports.md), L55, L56, L59, L61, L66 …(+2) |
| **MIB** | Management Information Base | โครงสร้างข้อมูลที่อ่านได้ผ่าน SNMP | [L55](lessons/L55-ntp-syslog-snmp.md) |
| **Micro-segmentation** | — | การแบ่งโซนละเอียดถึงระดับแต่ละเครื่อง/แอป | [L66](lessons/L66-8021x-nac-zero-trust.md), L67, L75 |
| **Microburst** | — | traffic พุ่งสั้น ๆ ระดับมิลลิวินาทีจน buffer ล้น | [L31](lessons/L31-switch-mac-table.md), L55, L83, L86, L90, L98 |
| **MIMO** | Multiple-Input Multiple-Output | การใช้หลายเสาอากาศส่ง/รับพร้อมกัน | [L51](lessons/L51-wireless-basics.md) |
| **MITM** | Man-in-the-Middle | การโจมตีโดยแทรกตัวกลางดักข้อมูล | [L11](lessons/L11-arp.md), L19, L61, L63, L69, L83 |
| **MLAG** | Multi-chassis Link Aggregation | รวมลิงก์จากสอง switch ให้เครื่องเห็นเป็นลิงก์เดียว | [L37](lessons/L37-etherchannel-lacp.md), L40, L73, L74 |
| **Modem** | — | อุปกรณ์แปลงสัญญาณระหว่างสายผู้ให้บริการกับเครือข่ายภายใน | [L05](lessons/L05-network-devices.md), L90 |
| **MPLS** | Multiprotocol Label Switching | เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ | [L01](lessons/L01-network-basics.md), L02, L07, L42, L48, L54 …(+9) |
| **MSS** | Maximum Segment Size | ขนาดข้อมูลสูงสุดใน TCP segment หนึ่ง | [L13](lessons/L13-tcp.md), L57, L79, L91 |
| **MST** | Multiple Spanning Tree | STP ที่จัดกลุ่ม VLAN เป็น instance | [L35](lessons/L35-stp.md), L36 |
| **MTBF** | Mean Time Between Failures | เวลาเฉลี่ยระหว่างการเสียแต่ละครั้ง | [L86](lessons/L86-monitoring-observability.md), L93 |
| **MTTD** | Mean Time To Detect | เวลาเฉลี่ยกว่าจะตรวจพบปัญหา | [L70](lessons/L70-incident-response-ddos.md), L86 |
| **MTTR** | Mean Time To Repair/Recover | เวลาเฉลี่ยในการกู้ระบบ | [L57](lessons/L57-wan-technologies.md), L70, L86, L93, L94 |
| **MTU** | Maximum Transmission Unit | ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์ | [L07](lessons/L07-mac-ethernet.md), L12, L13, L18, L22, L31 …(+15) |
| **Multi-mode** | — | ไฟเบอร์แกนใหญ่ ใช้ระยะสั้นในอาคาร | [L04](lessons/L04-cabling-physical.md) |
| **Multicast** | — | การส่งถึงกลุ่มเครื่องที่สมัครรับเท่านั้น | [L07](lessons/L07-mac-ethernet.md), L08, L11, L14, L18, L19 …(+11) |

## N

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **NAC** | Network Access Control | ระบบควบคุมว่าใคร/อุปกรณ์อะไรเข้าเครือข่ายได้ | [L38](lessons/L38-port-security.md), L56, L63, L65, L66, L70 …(+3) |
| **NACL** | Network ACL | firewall ระดับ subnet บน AWS | [L78](lessons/L78-cloud-aws-vpc.md) |
| **NAPALM** | — | ไลบรารี Python จัดการอุปกรณ์หลายยี่ห้อด้วยคำสั่งเดียวกัน | [L81](lessons/L81-python-for-network.md), L84, L89 |
| **NAT** | Network Address Translation | แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน) | [L02](lessons/L02-osi-model.md), L03, L05, L08, L16, L17 …(+18) |
| **Native VLAN** | — | VLAN ที่วิ่งบน trunk แบบไม่มี tag | [L32](lessons/L32-vlan.md), L33, L37, L39, L63, L99 |
| **NDP** | Neighbor Discovery Protocol | ทำหน้าที่แทน ARP และหา router ใน IPv6 | [L11](lessons/L11-arp.md), L12, L18, L19, L53, L63 …(+1) |
| **NDR** | Network Detection and Response | ระบบตรวจจับภัยจาก traffic เครือข่าย | [L64](lessons/L64-ids-ips.md), L66, L68, L87 |
| **NetBox** | — | ระบบเก็บข้อมูลอุปกรณ์และ IP เป็นแหล่งข้อมูลจริง | [L10](lessons/L10-vlsm-cidr-summarization.md), L39, L73, L79, L82, L83 …(+7) |
| **NETCONF** | — | protocol จัดการ config อุปกรณ์ผ่าน XML/SSH | [L14](lessons/L14-udp-ports.md), L43, L55, L81, L82, L83 …(+2) |
| **NetFlow** | — | ข้อมูลสรุปการไหลของ traffic (ใครคุยกับใคร เท่าไร) | [L14](lessons/L14-udp-ports.md), L70, L75, L86, L87, L92 |
| **Netmiko** | — | ไลบรารี Python สำหรับ SSH เข้าอุปกรณ์เครือข่าย | [L81](lessons/L81-python-for-network.md) |
| **Netplan** | — | เครื่องมือตั้งค่าเครือข่ายของ Ubuntu | [L26](lessons/L26-linux-networking.md) |
| **Next-hop** | — | router ตัวถัดไปที่จะส่งข้อมูลให้ | [L18](lessons/L18-ipv6-basics.md), L41, L42, L48, L49, L62 …(+1) |
| **NFV** | Network Functions Virtualization | การรันอุปกรณ์เครือข่ายเป็นซอฟต์แวร์บน VM | [L75](lessons/L75-virtualization-networking.md) |
| **NGFW** | Next-Generation Firewall | firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter | [L05](lessons/L05-network-devices.md), L14, L16, L53, L57, L60 …(+10) |
| **NIC** | Network Interface Card | การ์ดเครือข่ายของเครื่อง | [L07](lessons/L07-mac-ethernet.md), L21, L26, L27, L31, L37 …(+5) |
| **Nmap** | — | โปรแกรมสแกนหาเครื่องและ port ที่เปิด | [L23](lessons/L23-tcpdump.md), L24, L66, L69, L100 |
| **NMS** | Network Management System | ระบบ monitor และจัดการเครือข่าย | [L39](lessons/L39-cdp-lldp-documentation.md), L55, L83, L86 |
| **NOC** | Network Operations Center | ศูนย์เฝ้าระวังและดูแลเครือข่าย | [L56](lessons/L56-aaa-radius-tacacs.md), L95 |
| **Nornir** | — | framework Python รัน automation กับอุปกรณ์จำนวนมาก | [L81](lessons/L81-python-for-network.md), L82, L84, L89 |
| **NSSA** | Not-So-Stubby Area | area พิเศษของ OSPF ที่รับ route ภายนอกได้บางแบบ | [L46](lessons/L46-ospf-multi-area.md) |
| **NTP** | Network Time Protocol | ตั้งเวลาอุปกรณ์ให้ตรงกัน | [L03](lessons/L03-tcp-ip-model.md), L14, L15, L22, L27, L40 …(+12) |
| **NXDOMAIN** | — | คำตอบ DNS ว่าไม่มีชื่อนี้ | [L16](lessons/L16-dns.md), L22 |

## O

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **OCSP** | Online Certificate Status Protocol | ตรวจว่าใบรับรองถูกเพิกถอนหรือไม่ | [L20](lessons/L20-http-https-tls.md), L25, L65, L71 |
| **OID** | Object Identifier | เลขอ้างอิงข้อมูลแต่ละรายการใน SNMP | [L55](lessons/L55-ntp-syslog-snmp.md) |
| **ONT** | Optical Network Terminal | อุปกรณ์ปลายทางไฟเบอร์ของผู้ให้บริการ | [L05](lessons/L05-network-devices.md) |
| **OOB** | Out-of-Band | เครือข่ายจัดการแยกต่างหาก ใช้ได้แม้เครือข่ายหลักล่ม | [L67](lessons/L67-segmentation-dmz.md), L73, L75, L86, L93 |
| **OPEX** | Operating Expenditure | ค่าใช้จ่ายดำเนินงานต่อเนื่อง | [L92](lessons/L92-network-design-methodology.md), L94, L100 |
| **OS** | Operating System | ระบบปฏิบัติการ | [L12](lessons/L12-icmp-ping-traceroute.md), L14, L20, L21, L24, L28 …(+9) |
| **OSI** | Open Systems Interconnection model | แบบจำลอง 7 ชั้นสำหรับอธิบายการสื่อสารในเครือข่าย | [L01](lessons/L01-network-basics.md), L02, L03, L30, L99 |
| **OSPF** | Open Shortest Path First | routing protocol แบบ link-state ใช้ในองค์กร | [L02](lessons/L02-osi-model.md), L03, L08, L28, L41, L42 …(+16) |
| **OSPFv3** | — | OSPF สำหรับ IPv6 | [L18](lessons/L18-ipv6-basics.md), L45, L96 |
| **OT** | Operational Technology | ระบบควบคุมเครื่องจักร/โรงงาน | [L62](lessons/L62-firewall-ngfw.md), L67, L69, L100 |
| **OUI** | Organizationally Unique Identifier | 3 ไบต์แรกของ MAC บอกผู้ผลิต | [L07](lessons/L07-mac-ethernet.md) |
| **Overlay** | — | เครือข่ายเสมือนที่วางบนเครือข่ายจริง | [L40](lessons/L40-campus-design.md), L60, L73, L74, L75, L76 …(+4) |
| **OWASP** | — | องค์กรที่เผยแพร่รายการช่องโหว่เว็บยอดนิยม | [L62](lessons/L62-firewall-ngfw.md), L69, L72 |

## P

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) | [L01](lessons/L01-network-basics.md), L02, L05, L07, L12, L13 …(+38) |
| **Packet loss** | — | การที่ข้อมูลบางส่วนสูญหายระหว่างทาง | [L01](lessons/L01-network-basics.md), L12, L13, L22, L25, L57 …(+4) |
| **Packet Tracer** | — | โปรแกรมจำลองเครือข่ายของ Cisco สำหรับเรียน | [L27](lessons/L27-windows-networking.md), L28 |
| **PAN** | Personal Area Network | เครือข่ายส่วนตัวระยะใกล้มาก เช่น Bluetooth | [L01](lessons/L01-network-basics.md) |
| **PAT** | Port Address Translation | NAT แบบหลายเครื่องใช้ IP สาธารณะเดียวโดยแยกด้วย port | [L16](lessons/L16-dns.md), L17, L58 |
| **Payload** | — | ตัวข้อมูลจริงที่ถูกขนส่ง (ไม่รวม header) | [L07](lessons/L07-mac-ethernet.md), L17, L23, L56, L64, L68 …(+2) |
| **PBR** | Policy-Based Routing | การเลือกเส้นทางตามนโยบาย ไม่ใช่ตามปลายทางอย่างเดียว | [L26](lessons/L26-linux-networking.md), L42, L53 |
| **PDPA** | — | พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคลของไทย | [L22](lessons/L22-wireshark.md), L61, L68, L69, L70, L87 …(+3) |
| **PDU** | Protocol Data Unit | หน่วยข้อมูลของแต่ละ layer เช่น frame, packet, segment | [L02](lessons/L02-osi-model.md), L93, L100 |
| **PE** | Provider Edge | router ขอบของผู้ให้บริการที่ต่อกับลูกค้า | [L57](lessons/L57-wan-technologies.md), L97 |
| **PEAP** | — | EAP ที่ใช้ username/password ในอุโมงค์ TLS | [L66](lessons/L66-8021x-nac-zero-trust.md), L100 |
| **Peer-to-Peer** | — | รูปแบบที่ทุกเครื่องเป็นทั้งผู้ให้และผู้ใช้บริการ | [L01](lessons/L01-network-basics.md), L17, L34, L36, L45, L92 |
| **Pentest** | — | การทดสอบเจาะระบบที่ได้รับอนุญาต | [L69](lessons/L69-pentest-authorized.md) |
| **PFC** | Priority Flow Control | การสั่งหยุดส่งชั่วคราวตามคลาส ทำ Ethernet ไม่ทิ้ง packet | [L98](lessons/L98-ai-hpc-networking.md) |
| **Phishing** | — | การหลอกให้กรอกข้อมูล/คลิกลิงก์อันตราย | [L20](lessons/L20-http-https-tls.md), L59, L61, L62, L68, L69 …(+1) |
| **PIM** | Protocol Independent Multicast | routing protocol สำหรับ multicast | [L96](lessons/L96-multicast.md) |
| **PKI** | Public Key Infrastructure | ระบบออกและจัดการใบรับรองดิจิทัล | [L59](lessons/L59-remote-access-vpn.md), L64, L65, L66, L67, L100 |
| **Playbook** | — | ไฟล์ขั้นตอนการทำงานของ Ansible | [L68](lessons/L68-siem-logging.md), L70, L82, L100 |
| **PMTUD** | Path MTU Discovery | กลไกหา MTU ที่ใช้ได้ตลอดเส้นทาง | [L12](lessons/L12-icmp-ping-traceroute.md), L18, L91 |
| **POC** | Proof of Concept | การทดลองใช้งานจริงเพื่อพิสูจน์ก่อนซื้อ | [L94](lessons/L94-capacity-cost-vendor.md) |
| **Pod** | — | หน่วยเล็กสุดใน Kubernetes (container หนึ่งหรือหลายตัว) | [L73](lessons/L73-dc-spine-leaf.md), L77, L80, L92 |
| **PoE** | Power over Ethernet | จ่ายไฟผ่านสาย LAN ให้ AP/กล้อง/โทรศัพท์ | [L04](lessons/L04-cabling-physical.md), L05, L31, L39, L40, L52 …(+2) |
| **Policing** | — | การจำกัดความเร็วโดยทิ้งส่วนที่เกิน | [L43](lessons/L43-dynamic-routing-concepts.md), L54, L91 |
| **Port number** | — | หมายเลขระบุแอป/บริการบนเครื่อง เช่น 443 | [L02](lessons/L02-osi-model.md), L03, L14, L35 |
| **Port security** | — | จำกัด MAC ที่อนุญาตให้ต่อพอร์ต | [L05](lessons/L05-network-devices.md), L15, L29, L31, L32, L37 …(+5) |
| **PortFast** | — | ให้พอร์ตผู้ใช้เปิดใช้งานทันทีโดยไม่รอ STP | [L35](lessons/L35-stp.md), L36, L91, L93 |
| **Post-mortem** | — | การทบทวนเหตุการณ์หลังแก้ไขเพื่อป้องกันเกิดซ้ำ | [L91](lessons/L91-advanced-troubleshooting.md), L95, L99 |
| **PowerShell** | — | shell/ภาษา script ของ Windows | [L14](lessons/L14-udp-ports.md), L16, L21, L26, L27 |
| **Prefix-list** | — | รายการกรองช่วง IP สำหรับ routing | [L43](lessons/L43-dynamic-routing-concepts.md), L48, L49, L79, L100 |
| **Prometheus** | — | ระบบเก็บและแจ้งเตือนจากข้อมูล metric | [L86](lessons/L86-monitoring-observability.md), L100 |
| **Protocol** | — | ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน | [L01](lessons/L01-network-basics.md), L02, L03, L08, L11, L12 …(+43) |
| **Proxy** | — | ตัวกลางที่รับ-ส่ง request แทนอีกฝ่าย | [L05](lessons/L05-network-devices.md), L11, L14, L20, L41, L58 …(+8) |
| **PSK** | Pre-Shared Key | รหัสผ่านร่วมที่ทุกคนใช้เหมือนกัน | [L52](lessons/L52-wlan-enterprise.md), L58, L69, L79, L84 |
| **PSU** | Power Supply Unit | ชุดจ่ายไฟของอุปกรณ์ | [L40](lessons/L40-campus-design.md), L55, L86, L92, L93 |
| **PTR** | — | DNS record แปลง IP กลับเป็นชื่อ (reverse) | [L16](lessons/L16-dns.md) |
| **PVST** | Per-VLAN Spanning Tree | STP แยกต่อ VLAN (Cisco) | [L35](lessons/L35-stp.md), L36 |
| **Python** | — | ภาษาโปรแกรมที่นิยมใช้ทำ network automation | [L06](lessons/L06-binary-hex.md), L10, L80, L81, L82, L83 …(+5) |

## Q

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **QoS** | Quality of Service | การจัดลำดับความสำคัญของ traffic | [L01](lessons/L01-network-basics.md), L05, L32, L33, L39, L40 …(+17) |
| **QUIC** | — | protocol ขนส่งบน UDP ที่ HTTP/3 ใช้ เร็วและเข้ารหัสในตัว | [L02](lessons/L02-osi-model.md), L03, L14, L20, L99 |

## R

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **RADIUS** | — | protocol ยืนยันตัวตนผู้ใช้จาก server กลาง (นิยมกับ Wi-Fi/VPN) | [L14](lessons/L14-udp-ports.md), L27, L52, L55, L56, L65 …(+4) |
| **Ransomware** | — | มัลแวร์เข้ารหัสไฟล์แล้วเรียกค่าไถ่ | [L14](lessons/L14-udp-ports.md), L59, L61, L67, L70, L100 |
| **RBAC** | Role-Based Access Control | กำหนดสิทธิ์ตามบทบาท | [L80](lessons/L80-service-mesh-ebpf.md), L82, L83, L89 |
| **RDMA** | Remote Direct Memory Access | ส่งข้อมูลระหว่างหน่วยความจำของเครื่องโดยตรง ไม่ผ่าน CPU | [L75](lessons/L75-virtualization-networking.md), L98 |
| **RDP** | Remote Desktop Protocol | การควบคุมหน้าจอ Windows ระยะไกล | [L02](lessons/L02-osi-model.md), L03, L13, L14, L61, L67 …(+2) |
| **Redundancy** | — | การมีอุปกรณ์/เส้นทางสำรองเผื่อตัวหลักเสีย | [L01](lessons/L01-network-basics.md), L16, L26, L35, L40, L49 …(+10) |
| **Resolver** | — | DNS server ที่ไล่ถามแทนเครื่องผู้ใช้ | [L16](lessons/L16-dns.md), L25, L26, L27, L71, L78 …(+2) |
| **REST** | — | รูปแบบ API ผ่าน HTTP ที่นิยมที่สุด | [L82](lessons/L82-ansible-network.md), L83, L88, L89 |
| **RESTCONF** | — | protocol จัดการ config อุปกรณ์แบบ REST | [L82](lessons/L82-ansible-network.md), L83 |
| **Reverse proxy** | — | ตัวกลางหน้า server รับ request จากภายนอกแทน server | [L67](lessons/L67-segmentation-dmz.md), L70, L71, L72, L76 |
| **RFC** | Request for Comments | เอกสารมาตรฐานของอินเทอร์เน็ต (IETF) | [L03](lessons/L03-tcp-ip-model.md), L09, L10, L19, L43, L45 …(+15) |
| **RFC 1918** | — | มาตรฐานช่วง IP ส่วนตัว 10/8, 172.16/12, 192.168/16 | [L03](lessons/L03-tcp-ip-model.md), L08, L17, L18 |
| **RFP** | Request for Proposal | เอกสารขอข้อเสนอจากผู้ขาย | [L94](lessons/L94-capacity-cost-vendor.md) |
| **RIB** | Routing Information Base | ตาราง route ที่ control plane คำนวณ | [L43](lessons/L43-dynamic-routing-concepts.md), L79 |
| **RIP** | Routing Information Protocol | routing protocol รุ่นเก่า นับจำนวน hop | [L41](lessons/L41-routing-table-static.md), L43, L44, L97 |
| **RJ45** | — | หัวเสียบสาย LAN มาตรฐาน 8 ขา | [L04](lessons/L04-cabling-physical.md) |
| **Roaming** | — | การย้ายการเชื่อมต่อจาก AP หนึ่งไปอีกตัวขณะเคลื่อนที่ | [L05](lessons/L05-network-devices.md), L31, L51, L52, L100 |
| **RoCE** | — | RDMA ผ่าน Ethernet ใช้ใน cluster AI | [L98](lessons/L98-ai-hpc-networking.md) |
| **Root bridge** | — | switch ศูนย์กลางที่ STP เลือก | [L35](lessons/L35-stp.md), L39, L63 |
| **Route reflector** | — | router BGP ที่สะท้อน route ลดจำนวน session | [L48](lessons/L48-bgp-basics.md), L97 |
| **Route-map** | — | นโยบายกรอง/แก้ไขเส้นทาง | [L42](lessons/L42-default-floating-ipsla.md), L49, L53 |
| **Router** | — | อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง | [L01](lessons/L01-network-basics.md), L02, L03, L05, L07, L08 …(+45) |
| **Router-on-a-stick** | — | router ขาเดียวทำ inter-VLAN routing ผ่าน trunk | [L33](lessons/L33-trunk-8021q.md), L34 |
| **Routing table** | — | ตารางเส้นทางที่ router ใช้ตัดสินใจส่งต่อ | [L05](lessons/L05-network-devices.md), L10, L26, L29, L40, L41 …(+10) |
| **RPF** | Reverse Path Forwarding | ตรวจว่า packet เข้ามาทางที่ถูกต้องตามเส้นทางกลับ | [L96](lessons/L96-multicast.md) |
| **RPO** | Recovery Point Objective | ข้อมูลหายได้มากสุดเท่าไร (ย้อนเวลา) | [L93](lessons/L93-ha-dr.md) |
| **RSSI** | Received Signal Strength Indicator | ความแรงสัญญาณที่รับได้ (dBm) | [L51](lessons/L51-wireless-basics.md), L52 |
| **RST** | — | แฟล็ก TCP ตัดการเชื่อมต่อทันที | [L13](lessons/L13-tcp.md), L22, L23, L24, L91 |
| **RSTP** | Rapid Spanning Tree Protocol | STP รุ่นที่ converge เร็วขึ้น | [L35](lessons/L35-stp.md), L36, L93 |
| **RTBH** | Remotely Triggered Black Hole | สั่งให้ทิ้ง traffic ที่ไปยัง IP เป้าหมายการโจมตี | [L49](lessons/L49-bgp-path-selection-policy.md), L70 |
| **RTO** | Recovery Time Objective | ต้องกู้ระบบให้กลับมาภายในเวลาเท่าไร | [L13](lessons/L13-tcp.md), L93, L100 |
| **RTP** | Real-time Transport Protocol | protocol ส่งเสียง/วิดีโอแบบเรียลไทม์ | [L03](lessons/L03-tcp-ip-model.md), L47 |
| **RTT** | Round-Trip Time | เวลาไป-กลับของข้อมูลระหว่างสองจุด | [L01](lessons/L01-network-basics.md), L12, L13, L20, L22, L23 …(+2) |
| **Runbook** | — | คู่มือขั้นตอนปฏิบัติสำหรับงาน/เหตุการณ์เฉพาะ | [L39](lessons/L39-cdp-lldp-documentation.md), L86, L93, L95, L99, L100 |

## S

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **SASE** | Secure Access Service Edge | รวมเครือข่ายและความปลอดภัยเป็นบริการบน cloud | [L57](lessons/L57-wan-technologies.md), L59, L60, L94, L100 |
| **Scrubbing** | — | บริการกรอง traffic โจมตีออกก่อนถึงองค์กร | [L61](lessons/L61-security-fundamentals.md), L70 |
| **SD-WAN** | Software-Defined WAN | การจัดการหลายลิงก์ WAN แบบอัตโนมัติจากศูนย์กลาง | [L01](lessons/L01-network-basics.md), L42, L43, L48, L57, L58 …(+12) |
| **SDN** | Software-Defined Networking | การควบคุมเครือข่ายจากซอฟต์แวร์/controller ศูนย์กลาง | [L43](lessons/L43-dynamic-routing-concepts.md), L75, L87, L88, L97 |
| **Security Group** | — | firewall ระดับเครื่องบน cloud | [L62](lessons/L62-firewall-ngfw.md), L66, L67, L78, L85 |
| **Segment Routing** | — | การกำหนดเส้นทางโดยใส่รายการจุดผ่านไว้ใน packet | [L96](lessons/L96-multicast.md), L97 |
| **Segmentation** | — | การแบ่งเครือข่ายเป็นโซนเพื่อจำกัดการเข้าถึง | [L02](lessons/L02-osi-model.md), L40, L60, L61, L62, L66 …(+5) |
| **Service mesh** | — | ชั้นจัดการการสื่อสารระหว่าง microservice (mTLS, routing) | [L77](lessons/L77-kubernetes-networking.md), L79, L80 |
| **sFlow** | — | การสุ่มเก็บตัวอย่าง packet จาก switch เพื่อวิเคราะห์ traffic | [L86](lessons/L86-monitoring-observability.md), L87 |
| **SFP** | Small Form-factor Pluggable | โมดูลเสียบพอร์ตสำหรับสายไฟเบอร์/ทองแดง | [L02](lessons/L02-osi-model.md), L04, L29 |
| **SFTP** | SSH File Transfer Protocol | การโอนไฟล์ผ่าน SSH แบบเข้ารหัส | [L14](lessons/L14-udp-ports.md) |
| **SHA** | Secure Hash Algorithm | อัลกอริทึม hash มาตรฐาน | [L55](lessons/L55-ntp-syslog-snmp.md) |
| **Shaping** | — | การจำกัดความเร็วโดยพักส่วนที่เกินไว้ส่งทีหลัง | [L54](lessons/L54-qos.md) |
| **SIEM** | Security Information and Event Management | ระบบรวมและวิเคราะห์ log ด้านความปลอดภัย | [L55](lessons/L55-ntp-syslog-snmp.md), L56, L59, L61, L64, L66 …(+9) |
| **Single-mode** | — | ไฟเบอร์แกนเล็ก ส่งได้ไกลหลายสิบ กม. | [L04](lessons/L04-cabling-physical.md) |
| **SIP** | Session Initiation Protocol | protocol ตั้งค่าการโทร VoIP | [L14](lessons/L14-udp-ports.md), L17, L54, L100 |
| **Site survey** | — | การสำรวจพื้นที่วางตำแหน่ง AP และวัดสัญญาณ | [L51](lessons/L51-wireless-basics.md), L52, L92 |
| **SLA** | Service Level Agreement | ข้อตกลงระดับบริการ เช่น uptime ที่รับประกัน | [L42](lessons/L42-default-floating-ipsla.md), L50, L57, L60, L79, L86 …(+4) |
| **SLAAC** | Stateless Address Autoconfiguration | วิธีที่เครื่อง IPv6 ตั้ง IP เองจาก router | [L15](lessons/L15-dhcp.md), L18, L19 |
| **SLO** | Service Level Objective | เป้าหมายระดับบริการภายในองค์กร | [L86](lessons/L86-monitoring-observability.md), L100 |
| **SMB** | Server Message Block | protocol แชร์ไฟล์/เครื่องพิมพ์ของ Windows | [L02](lessons/L02-osi-model.md), L13, L14, L27, L67, L69 …(+2) |
| **SMTP** | Simple Mail Transfer Protocol | protocol ส่งอีเมล | [L02](lessons/L02-osi-model.md), L03, L14 |
| **SNAT** | Source NAT | แปลง IP ต้นทาง | [L17](lessons/L17-nat-pat.md), L71, L77, L91 |
| **SNI** | Server Name Indication | ชื่อเว็บที่ client บอกตอนเริ่ม TLS | [L20](lessons/L20-http-https-tls.md), L22, L25, L64, L72, L87 …(+1) |
| **SNMP** | Simple Network Management Protocol | protocol สำหรับ monitor/อ่านข้อมูลอุปกรณ์ | [L02](lessons/L02-osi-model.md), L03, L05, L14, L43, L53 …(+10) |
| **SNMPv3** | — | SNMP รุ่นที่มีการยืนยันตัวตนและเข้ารหัส | [L55](lessons/L55-ntp-syslog-snmp.md), L65, L69, L83, L86, L100 |
| **SNR** | Signal-to-Noise Ratio | สัญญาณเทียบกับสัญญาณรบกวน ยิ่งสูงยิ่งดี | [L51](lessons/L51-wireless-basics.md), L52 |
| **SOC** | Security Operations Center | ทีม/ศูนย์เฝ้าระวังความปลอดภัย | [L68](lessons/L68-siem-logging.md) |
| **Socket** | — | จุดเชื่อมต่อ = IP + port | [L13](lessons/L13-tcp.md), L14, L21, L80, L90 |
| **Source of Truth** | — | แหล่งข้อมูลอ้างอิงหลักที่ถือว่าถูกต้องที่สุด | [L39](lessons/L39-cdp-lldp-documentation.md), L73, L88, L89 |
| **SPAN** | Switched Port Analyzer | การ copy traffic ของพอร์ตไปยังพอร์ตที่ต่อเครื่องจับ packet | [L22](lessons/L22-wireshark.md), L37, L64 |
| **SPF** | Shortest Path First | อัลกอริทึมคำนวณเส้นทางสั้นสุดของ OSPF | [L16](lessons/L16-dns.md), L43, L45, L46 |
| **Spine-Leaf** | — | โครงสร้าง data center ที่ leaf ทุกตัวต่อ spine ทุกตัว | [L01](lessons/L01-network-basics.md), L43, L72, L73, L92, L98 |
| **Split tunnel** | — | VPN ที่ส่งเฉพาะ traffic องค์กรเข้าอุโมงค์ | [L59](lessons/L59-remote-access-vpn.md) |
| **SPOF** | Single Point of Failure | จุดเดียวที่ถ้าเสียทั้งระบบล่ม | [L37](lessons/L37-etherchannel-lacp.md), L40, L92, L100 |
| **SSE** | Security Service Edge | ส่วนความปลอดภัยของ SASE บน cloud | [L60](lessons/L60-sdwan-sase.md), L72, L92 |
| **SSH** | Secure Shell | การเข้าจัดการเครื่องระยะไกลแบบเข้ารหัส | [L02](lessons/L02-osi-model.md), L03, L11, L13, L14, L23 …(+17) |
| **SSID** | Service Set Identifier | ชื่อเครือข่าย Wi-Fi | [L05](lessons/L05-network-devices.md), L33, L51, L52, L83, L92 …(+1) |
| **SSL** | Secure Sockets Layer | ชื่อเดิมของ TLS (รุ่นเก่า เลิกใช้แล้ว) | [L05](lessons/L05-network-devices.md), L20, L60, L62, L64, L65 …(+6) |
| **SSL VPN** | — | VPN สำหรับผู้ใช้ระยะไกลผ่าน TLS | [L59](lessons/L59-remote-access-vpn.md) |
| **SSO** | Single Sign-On | เข้าสู่ระบบครั้งเดียวใช้ได้หลายระบบ | [L52](lessons/L52-wlan-enterprise.md), L66, L93 |
| **Stacking** | — | การรวม switch หลายตัวให้ทำงานเป็นตัวเดียว | [L37](lessons/L37-etherchannel-lacp.md), L40, L93 |
| **Stateful** | — | firewall ที่จำสถานะการเชื่อมต่อ ขากลับผ่านอัตโนมัติ | [L05](lessons/L05-network-devices.md), L17, L18, L19, L24, L34 …(+10) |
| **Static route** | — | เส้นทางที่ตั้งเองด้วยมือ | [L39](lessons/L39-cdp-lldp-documentation.md), L41, L42, L48 |
| **STP** | Spanning Tree Protocol | protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2 | [L02](lessons/L02-osi-model.md), L04, L05, L07, L31, L33 …(+18) |
| **Subnet** | — | วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่ | [L05](lessons/L05-network-devices.md), L08, L09, L10, L15, L19 …(+27) |
| **Subnet mask** | — | ตัวบอกว่าส่วนไหนของ IP คือวงเครือข่าย | [L06](lessons/L06-binary-hex.md), L08, L10, L15, L44, L53 |
| **Summarization** | — | การรวมหลายวงให้ประกาศเป็นวงใหญ่วงเดียว | [L09](lessons/L09-subnetting.md), L10, L40, L43, L46, L47 …(+2) |
| **SVI** | Switch Virtual Interface | interface L3 ของ VLAN บน switch (เช่น Vlan10) | [L29](lessons/L29-cisco-ios-basics.md), L34, L40, L67, L74, L100 |
| **SWG** | Secure Web Gateway | ตัวกรองการใช้เว็บของผู้ใช้ | [L60](lessons/L60-sdwan-sase.md), L72, L92 |
| **Switch** | — | อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2) | [L01](lessons/L01-network-basics.md), L02, L04, L05, L07, L08 …(+51) |
| **SYN** | — | แฟล็ก TCP ขอเปิดการเชื่อมต่อ | [L13](lessons/L13-tcp.md), L22, L23, L24, L57, L70 …(+2) |
| **Syslog** | — | มาตรฐานการส่ง log จากอุปกรณ์ไปยัง server | [L14](lessons/L14-udp-ports.md), L43, L54, L55, L68, L86 …(+5) |

## T

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **TACACS+** | — | protocol ยืนยันตัวตนผู้ดูแลอุปกรณ์และบันทึกคำสั่ง | [L14](lessons/L14-udp-ports.md), L40, L55, L56, L68, L100 |
| **TAP** | Test Access Point | อุปกรณ์แยกสัญญาณเพื่อจับ packet โดยไม่รบกวนลิงก์ | [L22](lessons/L22-wireshark.md), L64, L91 |
| **TCAM** | Ternary Content-Addressable Memory | หน่วยความจำ hardware สำหรับค้นหา route/ACL เร็วมาก | [L91](lessons/L91-advanced-troubleshooting.md) |
| **TCO** | Total Cost of Ownership | ต้นทุนรวมตลอดอายุการใช้งาน | [L92](lessons/L92-network-design-methodology.md), L94, L100 |
| **TCP** | Transmission Control Protocol | protocol ส่งข้อมูลแบบเชื่อถือได้ ครบ เรียงลำดับ | [L01](lessons/L01-network-basics.md), L02, L03, L12, L13, L14 …(+22) |
| **TCP/IP** | — | ชุด protocol หลักของอินเทอร์เน็ต และแบบจำลอง 4 ชั้น | [L02](lessons/L02-osi-model.md), L03, L08, L24 |
| **tcpdump** | — | โปรแกรมจับ packet แบบ command line | [L22](lessons/L22-wireshark.md), L23, L87 |
| **Telemetry** | — | การส่งข้อมูลสถานะจากอุปกรณ์อย่างต่อเนื่อง | [L55](lessons/L55-ntp-syslog-snmp.md), L73, L83, L86, L88, L89 …(+4) |
| **Telnet** | — | การเข้าจัดการระยะไกลแบบไม่เข้ารหัส (ไม่ควรใช้) | [L03](lessons/L03-tcp-ip-model.md), L14, L24, L27, L29, L69 |
| **Terraform** | — | เครื่องมือสร้างโครงสร้างพื้นฐานจากโค้ด (IaC) | [L78](lessons/L78-cloud-aws-vpc.md), L79, L82, L83, L84, L85 |
| **TextFSM** | — | ตัวแปลง output คำสั่งให้เป็นข้อมูลมีโครงสร้าง | [L81](lessons/L81-python-for-network.md) |
| **TFTP** | Trivial FTP | โอนไฟล์แบบง่ายมาก ไม่มีรหัสผ่าน | [L14](lessons/L14-udp-ports.md), L15 |
| **TGW** | Transit Gateway | router กลางเชื่อมหลาย VPC และ on-premises บน AWS | [L78](lessons/L78-cloud-aws-vpc.md), L79, L85, L91, L94, L100 |
| **Three-way handshake** | — | การเปิด TCP ด้วย SYN → SYN-ACK → ACK | [L03](lessons/L03-tcp-ip-model.md), L13 |
| **Throughput** | — | ปริมาณข้อมูลที่ส่งได้จริงต่อวินาที | [L01](lessons/L01-network-basics.md), L07, L13, L51, L52, L62 …(+6) |
| **TLS** | Transport Layer Security | การเข้ารหัสการเชื่อมต่อ (รุ่นใหม่ของ SSL) | [L02](lessons/L02-osi-model.md), L03, L14, L16, L19, L20 …(+16) |
| **Topology** | — | รูปแบบการเชื่อมต่อของอุปกรณ์ในเครือข่าย | [L01](lessons/L01-network-basics.md), L28, L30, L35, L36, L39 …(+14) |
| **Trunk** | — | ลิงก์ที่ขน traffic หลาย VLAN พร้อมกันด้วย tag | [L15](lessons/L15-dhcp.md), L26, L29, L32, L33, L34 …(+11) |
| **TTL** | Time To Live | ตัวนับที่ลดลงทุก hop ป้องกัน packet วนไม่รู้จบ | [L12](lessons/L12-icmp-ping-traceroute.md), L16, L18, L25, L34, L35 …(+6) |

## U

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **UDP** | User Datagram Protocol | protocol ส่งข้อมูลแบบเร็ว ไม่รับประกันการถึง | [L01](lessons/L01-network-basics.md), L02, L03, L12, L13, L14 …(+26) |
| **Underlay** | — | เครือข่ายจริงที่รองรับ overlay | [L40](lessons/L40-campus-design.md), L57, L60, L73, L74, L79 …(+4) |
| **Unicast** | — | การส่งจากหนึ่งเครื่องไปหนึ่งเครื่อง | [L07](lessons/L07-mac-ethernet.md), L08, L11, L15, L18, L31 …(+6) |
| **Uplink** | — | ลิงก์จาก switch ขึ้นไปยัง switch ชั้นบน | [L05](lessons/L05-network-devices.md), L15, L30, L31, L36, L39 …(+12) |
| **UPS** | Uninterruptible Power Supply | เครื่องสำรองไฟ | [L40](lessons/L40-campus-design.md), L93 |
| **URL** | Uniform Resource Locator | ที่อยู่ของหน้าเว็บ/ทรัพยากร | [L02](lessons/L02-osi-model.md), L05, L18, L20, L62, L68 …(+4) |
| **UTP** | Unshielded Twisted Pair | สาย LAN ทองแดงแบบไม่มีชีลด์ | [L02](lessons/L02-osi-model.md), L04 |

## V

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **VIP** | Virtual IP | IP เสมือนที่ผู้ใช้เชื่อมต่อ (เช่น บน load balancer) | [L17](lessons/L17-nat-pat.md), L50, L62, L71, L77 |
| **VLAN** | Virtual LAN | การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน | [L01](lessons/L01-network-basics.md), L02, L03, L05, L07, L08 …(+45) |
| **VLSM** | Variable Length Subnet Mask | การแบ่ง subnet ขนาดต่างกันตามความต้องการ | [L09](lessons/L09-subnetting.md), L10, L44, L47 |
| **VM** | Virtual Machine | เครื่องเสมือนที่รันบน hypervisor | [L01](lessons/L01-network-basics.md), L11, L23, L26, L28, L31 …(+15) |
| **VNI** | VXLAN Network Identifier | หมายเลขเครือข่ายใน VXLAN (คล้าย VLAN ID) | [L74](lessons/L74-vxlan-evpn.md) |
| **VoIP** | Voice over IP | โทรศัพท์ผ่านเครือข่าย IP | [L01](lessons/L01-network-basics.md), L03, L14, L25, L51, L52 …(+3) |
| **VPC** | Virtual Private Cloud | เครือข่ายส่วนตัวเสมือนบน cloud | [L77](lessons/L77-kubernetes-networking.md), L78, L79, L80, L83, L85 …(+5) |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ | [L01](lessons/L01-network-basics.md), L05, L10, L11, L12, L14 …(+38) |
| **VRF** | Virtual Routing and Forwarding | routing table แยกหลายชุดบนอุปกรณ์เดียว | [L39](lessons/L39-cdp-lldp-documentation.md), L57, L67, L74, L97 |
| **VRRP** | Virtual Router Redundancy Protocol | gateway สำรองแบบมาตรฐาน | [L49](lessons/L49-bgp-path-selection-policy.md), L50, L71, L96 |
| **vSwitch** | — | switch เสมือนภายใน hypervisor | [L39](lessons/L39-cdp-lldp-documentation.md), L75, L76, L88 |
| **VTEP** | VXLAN Tunnel Endpoint | อุปกรณ์ห่อ/แกะ VXLAN | [L73](lessons/L73-dc-spine-leaf.md), L74 |
| **VTP** | VLAN Trunking Protocol | protocol ของ Cisco กระจายรายชื่อ VLAN | [L33](lessons/L33-trunk-8021q.md) |
| **VXLAN** | Virtual Extensible LAN | การห่อ L2 ใน UDP เพื่อขยาย VLAN ข้าม L3 | [L57](lessons/L57-wan-technologies.md), L73, L74, L75, L76, L77 …(+3) |

## W

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **WAF** | Web Application Firewall | firewall สำหรับป้องกันการโจมตีเว็บ (L7) | [L62](lessons/L62-firewall-ngfw.md), L70, L71, L72, L78, L85 |
| **WAN** | Wide Area Network | เครือข่ายระยะไกล เชื่อมหลายพื้นที่/สาขาผ่านผู้ให้บริการ | [L01](lessons/L01-network-basics.md), L05, L08, L10, L17, L28 …(+15) |
| **Wi-Fi** | — | เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11 | [L01](lessons/L01-network-basics.md), L02, L03, L04, L05, L07 …(+26) |
| **WireGuard** | — | VPN รุ่นใหม่ เรียบง่ายและเร็ว | [L14](lessons/L14-udp-ports.md), L59 |
| **Wireshark** | — | โปรแกรมจับและวิเคราะห์ packet | [L06](lessons/L06-binary-hex.md), L07, L11, L13, L21, L22 …(+2) |
| **WLAN** | Wireless LAN | LAN แบบไร้สาย (Wi-Fi) | [L01](lessons/L01-network-basics.md), L51, L52 |
| **WLC** | Wireless LAN Controller | ตัวควบคุมจัดการ AP จำนวนมากจากศูนย์กลาง | [L05](lessons/L05-network-devices.md), L40, L52 |
| **WPA2** | Wi-Fi Protected Access 2 | มาตรฐานความปลอดภัย Wi-Fi รุ่นเดิม | [L52](lessons/L52-wlan-enterprise.md) |
| **WPA3** | Wi-Fi Protected Access 3 | มาตรฐานความปลอดภัย Wi-Fi รุ่นใหม่ | [L51](lessons/L51-wireless-basics.md), L52, L65, L99 |

## X

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **XML** | Extensible Markup Language | รูปแบบข้อมูลแบบมีแท็ก | [L02](lessons/L02-osi-model.md), L24, L68, L83 |

## Y

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **YAML** | — | รูปแบบไฟล์ข้อมูลที่อ่านง่าย ใช้กับ Ansible/config | [L28](lessons/L28-network-labs.md), L81, L82, L84, L85, L88 …(+1) |
| **YANG** | — | ภาษาอธิบายโครงสร้างข้อมูล config ของอุปกรณ์ | [L55](lessons/L55-ntp-syslog-snmp.md), L82, L83 |

## Z

| คำ | ชื่อเต็ม | ความหมาย | พบในบท |
|---|---|---|---|
| **Zabbix** | — | ระบบ monitoring แบบ open source | [L39](lessons/L39-cdp-lldp-documentation.md), L86 |
| **Zero Trust** | — | แนวคิดไม่ไว้ใจโดยปริยาย ตรวจสอบทุกครั้ง | [L59](lessons/L59-remote-access-vpn.md), L61, L65, L66, L77, L79 …(+3) |
| **ZTNA** | Zero Trust Network Access | ให้สิทธิ์เข้าเฉพาะแอปที่อนุญาตหลังตรวจตัวตน/อุปกรณ์ | [L59](lessons/L59-remote-access-vpn.md), L60, L66, L72, L79, L100 |
| **ZTP** | Zero Touch Provisioning | ตั้งค่าอุปกรณ์ใหม่อัตโนมัติตอนเสียบใช้งาน | [L60](lessons/L60-sdwan-sase.md), L73 |

---

⬅️ [กลับหน้าหลัก](README.md) · [สารบัญบทเรียน](lessons/README.md)
