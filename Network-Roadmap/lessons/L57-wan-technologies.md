# บทเรียน Level 57 — WAN Technologies (ฉบับละเอียด)

> อ่านจบแล้วจะ: รู้จักบริการ WAN ทุกแบบ (Leased line, MPLS, Metro Ethernet, Broadband, 4G/5G, ดาวเทียม, Internet VPN) · เข้าใจ SLA และคำนวณ availability · topology hub-and-spoke vs mesh · MTU/MSS กับ PPPoE/VPN · DMVPN · เลือก WAN ให้เหมาะกับสาขาแต่ละแบบ

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **WAN** | Wide Area Network | เครือข่ายระยะไกล เชื่อมหลายพื้นที่/สาขาผ่านผู้ให้บริการ |
| **Leased line** | — | วงจรเช่าส่วนตัวระหว่างสองจุด |
| **MPLS** | Multiprotocol Label Switching | เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ |
| **Metro Ethernet** | — | วงจร Ethernet ระดับเมืองจากผู้ให้บริการ |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ |
| **SLA** | Service Level Agreement | ข้อตกลงระดับบริการ เช่น uptime ที่รับประกัน |
| **Topology** | — | รูปแบบการเชื่อมต่อของอุปกรณ์ในเครือข่าย |
| **DMVPN** | Dynamic Multipoint VPN | VPN ที่สาขาสร้างอุโมงค์หากันได้เอง (Cisco) |
| **Cloud** | — | บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้ |
| **CPE** | Customer Premises Equipment | อุปกรณ์ของผู้ให้บริการที่ติดตั้งฝั่งลูกค้า |
| **CE** | Customer Edge | router ของลูกค้าที่ต่อกับผู้ให้บริการ |
| **PE** | Provider Edge | router ขอบของผู้ให้บริการที่ต่อกับลูกค้า |
| **Latency** | — | เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง |
| **L3VPN** | — | VPN ระดับ L3 บน MPLS ของผู้ให้บริการ |
| **VRF** | Virtual Routing and Forwarding | routing table แยกหลายชุดบนอุปกรณ์เดียว |
| **QoS** | Quality of Service | การจัดลำดับความสำคัญของ traffic |
| **Bandwidth** | — | ความจุสูงสุดของลิงก์ที่ส่งข้อมูลได้ต่อวินาที |
| **L2** | Layer 2 (Data Link) | ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address |
| **Switch** | — | อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2) |
| **DIA** | Dedicated Internet Access | อินเทอร์เน็ตเฉพาะองค์กร มี SLA |
| **CGNAT** | Carrier-Grade NAT | NAT ระดับผู้ให้บริการ ลูกค้าหลายรายใช้ IP สาธารณะร่วมกัน |
| **SD-WAN** | Software-Defined WAN | การจัดการหลายลิงก์ WAN แบบอัตโนมัติจากศูนย์กลาง |
| **Jitter** | — | ความแปรปรวนของเวลาหน่วง ทำให้เสียง/วิดีโอกระตุก |
| **Packet loss** | — | การที่ข้อมูลบางส่วนสูญหายระหว่างทาง |
| **MTTR** | Mean Time To Repair/Recover | เวลาเฉลี่ยในการกู้ระบบ |
| **Hub** | — | อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย |
| **NGFW** | Next-Generation Firewall | firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter |
| **MTU** | Maximum Transmission Unit | ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์ |
| **MSS** | Maximum Segment Size | ขนาดข้อมูลสูงสุดใน TCP segment หนึ่ง |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **GRE** | Generic Routing Encapsulation | อุโมงค์ห่อ packet แบบไม่เข้ารหัส |
| **IPsec** | — | ชุด protocol เข้ารหัสระดับ IP ใช้ทำ VPN |
| **VXLAN** | Virtual Extensible LAN | การห่อ L2 ใน UDP เพื่อขยาย VLAN ข้าม L3 |
| **Underlay** | — | เครือข่ายจริงที่รองรับ overlay |
| **SSH** | Secure Shell | การเข้าจัดการเครื่องระยะไกลแบบเข้ารหัส |
| **ICMP** | Internet Control Message Protocol | protocol แจ้งสถานะ/ข้อผิดพลาด ใช้กับ ping |
| **TCP** | Transmission Control Protocol | protocol ส่งข้อมูลแบบเชื่อถือได้ ครบ เรียงลำดับ |
| **Router** | — | อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง |
| **SYN** | — | แฟล็ก TCP ขอเปิดการเชื่อมต่อ |
| **IPv4** | — | IP แบบ 32 บิต เช่น 192.168.1.10 |
| **UDP** | User Datagram Protocol | protocol ส่งข้อมูลแบบเร็ว ไม่รับประกันการถึง |
| **Hop** | — | การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง |
| **Protocol** | — | ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน |
| **ISP** | Internet Service Provider | ผู้ให้บริการอินเทอร์เน็ต |
| **SASE** | Secure Access Service Edge | รวมเครือข่ายและความปลอดภัยเป็นบริการบน cloud |
| **Header** | — | ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ |

<!-- glossary:end -->

---

## 1. WAN คืออะไร

**WAN (Wide Area Network)** เชื่อมเครือข่ายที่อยู่ไกลกัน (สำนักงานใหญ่ ↔ สาขา ↔ data center ↔ cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)*) โดย **องค์กรไม่ได้เป็นเจ้าของสาย** ต้อง **เช่าบริการจากผู้ให้บริการ (Service Provider/ISP/Telco)**

ศัพท์
- **CPE (Customer Premises Equipment)** — อุปกรณ์ที่ไซต์ลูกค้า (router/firewall/ONT)
- **Demarcation point (Demarc)** — จุดแบ่งความรับผิดชอบระหว่างผู้ให้บริการกับลูกค้า
- **Local loop / Last mile** — ช่วงสายจากผู้ให้บริการถึงอาคารลูกค้า
- **CE *(Customer Edge: router ของลูกค้าที่ต่อกับผู้ให้บริการ)* / PE *(Provider Edge: router ขอบของผู้ให้บริการที่ต่อกับลูกค้า)* / P** (ใน MPLS *(Multiprotocol Label Switching: เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ)*) — Customer Edge / Provider Edge / Provider core

---

## 2. บริการ WAN แต่ละแบบ

### 2.1 Leased Line (Private Line / Dedicated)
- ลิงก์ **ส่วนตัวจุดต่อจุด** ระหว่าง 2 สถานที่ ความเร็วคงที่ ใช้คนเดียว
- ✅ เสถียร ปลอดภัย latency *(เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง)* คงที่ · ❌ แพง เชื่อมได้แค่ 2 จุด
- ปัจจุบันมักให้บริการผ่านไฟเบอร์/Metro Ethernet แทนวงจรแบบเก่า (E1/T1, SDH)

### 2.2 MPLS L3VPN ⭐ (WAN องค์กรแบบดั้งเดิม)
```
 สาขา A [CE] ── [PE] ═══ MPLS core ของผู้ให้บริการ ═══ [PE] ── [CE] สำนักงานใหญ่
 สาขา B [CE] ── [PE] ═══         (P routers)       ═══ [PE] ── [CE] สาขา C
```
- ผู้ให้บริการสร้าง **เครือข่ายส่วนตัวเสมือน (VPN) ให้ลูกค้าแต่ละราย** แยกกันด้วย **VRF** *(Virtual Routing and Forwarding: routing table แยกหลายชุดบนอุปกรณ์เดียว)* บน PE *(router ขอบของผู้ให้บริการที่ต่อกับลูกค้า)*
- CE *(router ของลูกค้าที่ต่อกับผู้ให้บริการ)* แลก route กับ PE ด้วย **static/BGP/OSPF** → ทุกสาขาคุยกันได้ (any-to-any)
- ✅ **SLA** (latency/jitter/loss/availability), **QoS *(Quality of Service: การจัดลำดับความสำคัญของ traffic)* class** (รองรับ voice/video), ไม่ผ่านอินเทอร์เน็ต, ผู้ให้บริการดูแล routing ระหว่างสาขา
- ❌ **แพง** ต่อ Mbps, ติดตั้งนาน (หลายสัปดาห์), เปลี่ยน bandwidth *(ความจุสูงสุดของลิงก์ที่ส่งข้อมูลได้ต่อวินาที)* ช้า, ผูกกับผู้ให้บริการรายเดียว
- (รายละเอียด MPLS/VRF/RD/RT อยู่ใน Level 97)

### 2.3 Metro Ethernet / Carrier Ethernet
- บริการ **Ethernet (L2)** ข้ามเมือง/ประเทศ ส่งมอบเป็นพอร์ต Ethernet ธรรมดา
- **E-Line (EPL/EVPL)** — point-to-point · **E-LAN (EP-LAN/EVP-LAN, VPLS)** — หลายจุดเหมือนอยู่ switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* เดียวกัน · E-Tree — hub-and-spoke
- ✅ ความเร็วสูง (100M–100G), ลูกค้าคุม routing เอง · ❌ ต้องระวัง L2 loop/broadcast ข้ามไซต์

### 2.4 Broadband Internet (FTTx, DSL, Cable)
- เน็ตไฟเบอร์ (FTTH/FTTB ผ่าน **GPON/XGS-PON**) ราคาถูก ความเร็วสูง
- ✅ ถูกมาก ติดตั้งเร็ว · ❌ **best effort** (ไม่มี SLA หรือ SLA ต่ำ), มักเป็น asymmetric, ใช้ร่วมกับผู้ใช้อื่น, ซ่อมช้ากว่า (เทียบกับบริการ enterprise)
- เชื่อมสาขาด้วย **VPN บนอินเทอร์เน็ต** (IPsec/SD-WAN)
- **Dedicated Internet Access (DIA)** = อินเทอร์เน็ตแบบองค์กร bandwidth รับประกัน symmetric มี SLA (แพงกว่า broadband)

### 2.5 4G / 5G (Cellular)
- ✅ ติดตั้งทันที ไม่ต้องลากสาย · ใช้เป็น **ลิงก์สำรอง** หรือไซต์ชั่วคราว/เคลื่อนที่
- ❌ ความเร็ว/latency แปรผัน, มักอยู่หลัง CGNAT *(Carrier-Grade NAT: NAT ระดับผู้ให้บริการ ลูกค้าหลายรายใช้ IP สาธารณะร่วมกัน)*, คิดตามปริมาณข้อมูล (บางแพ็กเกจ)

### 2.6 ดาวเทียม
- **GEO** (วงโคจรค้างฟ้า ~36,000 km): latency **600+ ms** ไม่เหมาะกับงาน interactive
- **LEO** (วงโคจรต่ำ เช่น Starlink): latency ~25–60 ms ใช้ในพื้นที่ห่างไกล/เรือ/สำรอง
- ข้อกำหนดการใช้งานในประเทศต้องตรวจกับหน่วยงานกำกับ

### 2.7 เปรียบเทียบ

| บริการ | ต้นทุน | SLA | ความเร็ว | ติดตั้ง | ใช้ที่ |
|---|---|---|---|---|---|
| Leased line | สูงมาก | สูง | คงที่ | นาน | จุดต่อจุดสำคัญ |
| **MPLS** | สูง | **สูง + QoS** | ปานกลาง | นาน | WAN หลักองค์กรเดิม, ธนาคาร |
| Metro-E | ปานกลาง–สูง | สูง | สูง | ปานกลาง | ระหว่างอาคาร/DC ในเมือง |
| DIA | ปานกลาง | ปานกลาง–สูง | สูง | ปานกลาง | อินเทอร์เน็ตหลักของ HQ/DC |
| **Broadband** | **ต่ำ** | ต่ำ (best effort) | สูง | เร็ว | สาขาเล็ก, ลิงก์ที่ 2 ของ SD-WAN |
| 4G/5G | ต่ำ–ปานกลาง | ต่ำ | แปรผัน | ทันที | สำรอง, ไซต์ชั่วคราว |
| ดาวเทียม LEO | ปานกลาง | ต่ำ | ปานกลาง | เร็ว | พื้นที่ห่างไกล |

> 💡 **แนวโน้มปัจจุบัน:** องค์กรจำนวนมากย้ายจาก MPLS ล้วน → **SD-WAN บน broadband/DIA หลายเส้น + 4G/5G สำรอง** (Level 60) หรือแบบผสม MPLS + Internet

---

## 3. SLA และ Availability

**SLA (Service Level Agreement)** — ข้อตกลงคุณภาพบริการกับผู้ให้บริการ: **availability**, latency *(เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง)*, jitter *(ความแปรปรวนของเวลาหน่วง ทำให้เสียง/วิดีโอกระตุก)*, packet loss *(การที่ข้อมูลบางส่วนสูญหายระหว่างทาง)*, **MTTR (เวลาซ่อม)**, เวลาตอบสนอง, ค่าปรับ (service credit)

### Availability → Downtime ต่อปี

| Availability | Downtime ต่อปี | ต่อเดือน (โดยประมาณ) |
|---|---|---|
| 99% | 3.65 วัน | 7.3 ชม. |
| 99.5% | 1.83 วัน | 3.65 ชม. |
| **99.9%** ("three nines") | **8.76 ชม.** | 43.8 นาที |
| **99.95%** | 4.38 ชม. | 21.9 นาที |
| **99.99%** ("four nines") | **52.6 นาที** | 4.4 นาที |
| 99.999% | 5.26 นาที | 26 วินาที |

### คำนวณ Availability ของ 2 ลิงก์
```
 ลิงก์ A 99.5% + ลิงก์ B 99.5% (คนละผู้ให้บริการ คนละเส้นทาง — ไม่มี shared fate)
 ขนาน (สำรองกัน): 1 − (0.005 × 0.005) = 1 − 0.000025 = 99.9975% ✅
 อนุกรม (ต้องผ่านทั้งคู่):  0.995 × 0.995 = 99.0%
```
> 🔑 ลิงก์ราคาถูก 2 เส้นที่เป็นอิสระต่อกัน มักได้ availability สูงกว่าลิงก์แพงเส้นเดียว — แต่ต้อง **ไม่มี shared fate** (ผู้ให้บริการต่างกัน ท่อร้อยสาย/เส้นทางต่างกัน, เข้าอาคารต่างจุด)

---

## 4. WAN Topology

| Topology | ลักษณะ | ข้อดี | ข้อเสีย |
|---|---|---|---|
| **Hub-and-spoke** | สาขาต่อเข้าศูนย์กลาง (HQ/DC) | ง่าย ควบคุม/ตรวจ traffic ที่ศูนย์กลาง ถูก | สาขาคุยกันต้องผ่าน hub (latency เพิ่ม), hub เป็นจุดเสีย |
| **Full mesh** | ทุกไซต์ต่อกันตรง | latency ต่ำสุด ทนทาน | จำนวน tunnel = n(n−1)/2 จัดการยาก |
| **Partial mesh** | ไซต์สำคัญต่อกันตรง | สมดุล | ออกแบบซับซ้อนกว่า |
| **Dynamic mesh** (DMVPN Phase 2/3, SD-WAN ADVPN) | hub-and-spoke แต่สร้าง tunnel ตรงระหว่างสาขา **เมื่อมี traffic** | ได้ข้อดีทั้งสองแบบ | ต้องใช้เทคโนโลยีเฉพาะ |

### Internet Breakout
- **Centralized (backhaul):** สาขาออกอินเทอร์เน็ตผ่าน HQ (ผ่าน firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* กลาง) — ควบคุมง่าย แต่เพิ่ม latency ไป SaaS/cloud และใช้ WAN มาก
- **Local (direct) breakout:** สาขาออกอินเทอร์เน็ตเอง — เร็วสำหรับ Microsoft 365/SaaS แต่ **ต้องมี security ที่สาขา** (NGFW *(Next-Generation Firewall: firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter)* ที่สาขา หรือ SSE/SASE จาก cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)*)

---

## 5. MTU และ MSS บน WAN — ปัญหาที่พบบ่อยที่สุด

overhead ที่เพิ่มขึ้นบน WAN ทำให้ packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* 1500 byte ใส่ไม่ได้

| เทคโนโลยี | Overhead โดยประมาณ | MTU ที่เหลือ |
|---|---|---|
| **PPPoE** (เน็ตบ้าน/broadband หลายราย) | 8 byte | **1492** |
| GRE | 24 byte | 1476 |
| IPsec (tunnel mode) | ~50–73 byte (ขึ้นกับ cipher) | ~1400–1438 |
| GRE over IPsec | ~80–100 byte | ~1400 |
| VXLAN | 50 byte | (ต้องเพิ่ม MTU ของ underlay) |

**อาการ MTU black hole:** ping ได้, เว็บบางเว็บเปิดได้บางส่วนแล้วค้าง, SSH *(Secure Shell: การเข้าจัดการเครื่องระยะไกลแบบเข้ารหัส)* ได้แต่ SCP ไฟล์ใหญ่ค้าง, อีเมลไฟล์แนบใหญ่ส่งไม่ได้ (เพราะ packet ใหญ่หาย และ ICMP *(Internet Control Message Protocol: protocol แจ้งสถานะ/ข้อผิดพลาด ใช้กับ ping)* "fragmentation needed" ถูก block — Level 12)

**แก้ด้วย TCP *(Transmission Control Protocol: protocol ส่งข้อมูลแบบเชื่อถือได้ ครบ เรียงลำดับ)* MSS Clamping** — router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* แก้ค่า MSS ใน SYN *(แฟล็ก TCP ขอเปิดการเชื่อมต่อ)* ให้เล็กลง เพื่อให้ TCP ส่ง segment ที่ใส่ใน tunnel ได้
```
interface Dialer1                       ! PPPoE
 ip mtu 1492
 ip tcp adjust-mss 1452                  ! 1492 − 40
interface Tunnel1                       ! IPsec/GRE
 ip mtu 1400
 ip tcp adjust-mss 1360                  ! 1400 − 40
```
**MSS = MTU − 40** (IPv4 *(IP แบบ 32 บิต เช่น 192.168.1.10)* 20 + TCP 20) — ใช้ได้กับ TCP เท่านั้น ส่วน UDP *(User Datagram Protocol: protocol ส่งข้อมูลแบบเร็ว ไม่รับประกันการถึง)* ขนาดใหญ่ต้องพึ่ง PMTUD/fragmentation

---

## 6. DMVPN — Dynamic Multipoint VPN (Cisco)

**DMVPN** = วิธีสร้าง WAN *(Wide Area Network: เครือข่ายระยะไกล เชื่อมหลายพื้นที่/สาขาผ่านผู้ให้บริการ)* แบบ **hub-and-spoke ที่สร้าง tunnel ระหว่างสาขาโดยอัตโนมัติ** บนอินเทอร์เน็ต — เป็นต้นแบบของ SD-WAN *(Software-Defined WAN: การจัดการหลายลิงก์ WAN แบบอัตโนมัติจากศูนย์กลาง)*

องค์ประกอบ
- **mGRE (multipoint GRE *(Generic Routing Encapsulation: อุโมงค์ห่อ packet แบบไม่เข้ารหัส)*)** — tunnel interface เดียวต่อได้หลายปลายทาง
- **NHRP (Next Hop *(การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง)* Resolution Protocol *(ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน)*)** — spoke ลงทะเบียน public IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ของตัวเองกับ hub *(อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต)* และถาม hub ว่า spoke อื่นอยู่ที่ IP ใด (เหมือน "ARP *(Address Resolution Protocol: หา MAC address จาก IP ในวงเดียวกัน)*" ของ tunnel)
- **IPsec** *(ชุด protocol เข้ารหัสระดับ IP ใช้ทำ VPN)* — เข้ารหัส tunnel
- **Routing protocol** (EIGRP/OSPF/BGP) วิ่งบน tunnel

| Phase | การทำงาน |
|---|---|
| Phase 1 | hub-and-spoke อย่างเดียว (spoke-to-spoke ผ่าน hub) |
| Phase 2 | spoke-to-spoke tunnel ตรง (ต้องไม่ summarize ที่ hub) |
| **Phase 3** | spoke-to-spoke ตรง + **hub summarize ได้** (NHRP redirect/shortcut) — scale ดีที่สุด |

---

## 7. เลือก WAN ให้เหมาะกับไซต์ (ตัวอย่าง)

| ไซต์ | ข้อกำหนด | ตัวเลือก |
|---|---|---|
| Data center / HQ | สำคัญที่สุด, bandwidth สูง | DIA 2 ผู้ให้บริการ + MPLS/Metro-E ไป DR |
| สาขาใหญ่ (โรงพยาบาลเครือข่าย, สาขาธนาคาร) | voice/video, ระบบสำคัญ | MPLS หรือ DIA + broadband ผ่าน SD-WAN |
| สาขาเล็ก/ร้านค้า | ต้นทุนต่ำ | broadband + 4G/5G สำรองผ่าน SD-WAN |
| ไซต์ชั่วคราว/ก่อสร้าง | ติดตั้งเร็ว | 5G / ดาวเทียม LEO |
| เชื่อมไป cloud | latency/ปริมาณข้อมูล | VPN บนอินเทอร์เน็ต หรือ Direct Connect/ExpressRoute (Level 79) |

---

## 8. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| MPLS เข้ารหัสข้อมูล | MPLS แยกลูกค้าด้วย VRF แต่ **ไม่ได้เข้ารหัส** — ข้อมูลอ่อนไหวควรเข้ารหัสเพิ่ม |
| ลิงก์แพงเส้นเดียวดีกว่า 2 เส้นราคาถูก | 2 เส้นที่เป็นอิสระมักได้ availability สูงกว่า |
| 2 ISP = ไม่มี shared fate แน่นอน | อาจใช้ท่อ/เสาเดียวกัน หรือเช่าโครงข่ายเดียวกัน ต้องตรวจเส้นทางจริง |
| VPN ใช้ MTU 1500 ได้ | ต้องลด MTU/MSS ตาม overhead |

---

## 9. Cheat Sheet

```
WAN = เช่าบริการผู้ให้บริการ · CPE · demarc · last mile · CE/PE/P
Leased line (จุดต่อจุด) · MPLS L3VPN (any-to-any, SLA, QoS, แพง) · Metro-E (L2: E-Line/E-LAN)
Broadband (ถูก, best effort) · DIA (อินเทอร์เน็ตองค์กร มี SLA) · 4G/5G (สำรอง) · LEO (ห่างไกล)
99.9% = 8.76 ชม./ปี · 99.99% = 52.6 นาที/ปี · ขนาน 1−(1−A)(1−B) · ระวัง shared fate
Hub-and-spoke · full mesh n(n−1)/2 · dynamic mesh (DMVPN/ADVPN)
Breakout: centralized vs local (ต้องมี security ที่สาขา/SASE)
PPPoE MTU 1492 · IPsec ~1400 · MSS = MTU − 40 · ip tcp adjust-mss
DMVPN = mGRE + NHRP + IPsec + routing · Phase 3 = spoke-to-spoke + summarize
```

---

## 10. แบบทดสอบ 10 ข้อ

1. ทำไม WAN *(เครือข่ายระยะไกล เชื่อมหลายพื้นที่/สาขาผ่านผู้ให้บริการ)* ต้องเช่าจากผู้ให้บริการ และ demarc คืออะไร
2. ข้อดีและข้อเสียของ MPLS *(เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ)* L3VPN *(VPN ระดับ L3 บน MPLS ของผู้ให้บริการ)*
3. Broadband ต่างจาก DIA *(Dedicated Internet Access: อินเทอร์เน็ตเฉพาะองค์กร มี SLA)* อย่างไร
4. Availability 99.9% และ 99.99% มี downtime ต่อปีเท่าไร
5. ลิงก์ 2 เส้น availability 99% และ 99.5% ใช้สำรองกัน (อิสระต่อกัน) ได้ availability รวมเท่าไร
6. Shared fate คืออะไร ยกตัวอย่างใน WAN
7. Centralized กับ local internet breakout ต่างกันอย่างไร
8. ทำไม PPPoE ต้องปรับ MSS *(Maximum Segment Size: ขนาดข้อมูลสูงสุดใน TCP segment หนึ่ง)* และค่าที่เหมาะสมคือเท่าไร
9. อาการของ MTU *(Maximum Transmission Unit: ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์)* black hole บน VPN *(Virtual Private Network: อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)*
10. องค์ประกอบของ DMVPN *(Dynamic Multipoint VPN: VPN ที่สาขาสร้างอุโมงค์หากันได้เอง (Cisco))* และ Phase 3 มีข้อดีอย่างไร

<details><summary><b>เฉลย</b></summary>

1. องค์กรไม่ได้เป็นเจ้าของโครงข่ายระยะไกล — demarc คือจุดแบ่งความรับผิดชอบระหว่างผู้ให้บริการกับลูกค้า
2. ข้อดี: SLA *(Service Level Agreement: ข้อตกลงระดับบริการ เช่น uptime ที่รับประกัน)*, QoS *(การจัดลำดับความสำคัญของ traffic)*, any-to-any, ไม่ผ่านอินเทอร์เน็ต, ผู้ให้บริการดูแล routing · ข้อเสีย: แพง ติดตั้งนาน เปลี่ยนช้า ผูกกับผู้ให้บริการ (และไม่ได้เข้ารหัส)
3. Broadband ราคาถูกแบบ best effort ใช้ร่วมกับผู้ใช้อื่น มักไม่ symmetric; DIA bandwidth *(ความจุสูงสุดของลิงก์ที่ส่งข้อมูลได้ต่อวินาที)* รับประกัน symmetric และมี SLA
4. 99.9% ≈ 8.76 ชั่วโมง; 99.99% ≈ 52.6 นาที
5. 1 − (0.01 × 0.005) = 99.995%
6. สิ่งที่ดูเหมือนสำรองกันแต่เสียพร้อมกันได้ เช่น ISP *(Internet Service Provider: ผู้ให้บริการอินเทอร์เน็ต)* 2 รายใช้ท่อร้อยสายเดียวกัน หรือเช่าโครงข่ายรายเดียวกัน
7. Centralized: สาขาออกอินเทอร์เน็ตผ่าน HQ (ควบคุมง่าย แต่ช้าและเปลือง WAN); Local: สาขาออกเอง (เร็วไป SaaS แต่ต้องมี security ที่สาขาหรือ SASE *(Secure Access Service Edge: รวมเครือข่ายและความปลอดภัยเป็นบริการบน cloud)*)
8. PPPoE ใช้ header *(ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ)* 8 byte ทำให้ MTU เหลือ 1492 — MSS = 1452
9. Ping ได้แต่เว็บบางเว็บค้าง/โหลดไม่ครบ ไฟล์ใหญ่โอนไม่ได้ เพราะ packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* ใหญ่หายและ ICMP *(protocol แจ้งสถานะ/ข้อผิดพลาด ใช้กับ ping)* frag-needed ถูกบล็อก
10. mGRE, NHRP, IPsec *(ชุด protocol เข้ารหัสระดับ IP ใช้ทำ VPN)*, routing protocol *(ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน)* — Phase 3 ให้ spoke คุยกันตรงและ hub *(อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต)* summarize route ได้ (scale ดี)
</details>

---

➡️ ต่อไป: **Level 58 — Site-to-Site VPN (IPsec)**
