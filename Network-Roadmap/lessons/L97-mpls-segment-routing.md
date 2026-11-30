# บทเรียน Level 97 — MPLS & Segment Routing (Service Provider) (ฉบับละเอียด)

> อ่านจบแล้วจะ: เข้าใจเครือข่ายผู้ให้บริการ (core/aggregation/access, PE/P/CE) · MPLS label และ push/swap/pop, PHP · LDP · IS-IS ในฐานะ IGP ของ SP · L3VPN (VRF, RD, RT, MP-BGP VPNv4) แบบลงมือ · L2VPN (VPWS, VPLS, EVPN) · Traffic Engineering จาก RSVP-TE สู่ Segment Routing (SR-MPLS, SRv6) · TI-LFA · ตั้ง lab ด้วย IOS-XR/SR Linux/FRR

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **MPLS** | Multiprotocol Label Switching | เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ |
| **Segment Routing** | — | การกำหนดเส้นทางโดยใส่รายการจุดผ่านไว้ใน packet |
| **LDP** | Label Distribution Protocol | protocol แจก label ใน MPLS |
| **IS-IS** | — | routing protocol แบบ link-state นิยมในผู้ให้บริการ |
| **IGP** | Interior Gateway Protocol | routing protocol ภายในองค์กร เช่น OSPF |
| **L3VPN** | — | VPN ระดับ L3 บน MPLS ของผู้ให้บริการ |
| **VRF** | Virtual Routing and Forwarding | routing table แยกหลายชุดบนอุปกรณ์เดียว |
| **EVPN** | Ethernet VPN | ใช้ BGP แจ้งข้อมูล MAC/IP ให้ VXLAN |
| **CE** | Customer Edge | router ของลูกค้าที่ต่อกับผู้ให้บริการ |
| **Router** | — | อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง |
| **PE** | Provider Edge | router ขอบของผู้ให้บริการที่ต่อกับลูกค้า |
| **Route reflector** | — | router BGP ที่สะท้อน route ลดจำนวน session |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ |
| **iBGP** | — | BGP ภายใน AS เดียวกัน |
| **ISP** | Internet Service Provider | ผู้ให้บริการอินเทอร์เน็ต |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **Hop** | — | การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง |
| **IPv4** | — | IP แบบ 32 บิต เช่น 192.168.1.10 |
| **IPv6** | — | IP แบบ 128 บิต เช่น 2001:db8::1 |
| **Frame** | — | หน่วยข้อมูลที่ Layer 2 (มี MAC address) |
| **Switch** | — | อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2) |
| **ASIC** | Application-Specific Integrated Circuit | ชิปเฉพาะที่ประมวลผล packet ได้เร็วมาก |
| **Underlay** | — | เครือข่ายจริงที่รองรับ overlay |
| **OSPF** | Open Shortest Path First | routing protocol แบบ link-state ใช้ในองค์กร |
| **L2** | Layer 2 (Data Link) | ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address |
| **Protocol** | — | ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน |
| **Loopback** | — | interface เสมือนที่ไม่มีวันล่ม ใช้อ้างอิงอุปกรณ์ |
| **Routing table** | — | ตารางเส้นทางที่ router ใช้ตัดสินใจส่งต่อ |
| **BGP** | Border Gateway Protocol | routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้ |
| **eBGP** | — | BGP ระหว่างต่าง AS |
| **RIP** | Routing Information Protocol | routing protocol รุ่นเก่า นับจำนวน hop |
| **Broadcast domain** | — | บริเวณที่ broadcast ไปถึง (ปกติเท่ากับ VLAN) |
| **VXLAN** | Virtual Extensible LAN | การห่อ L2 ใน UDP เพื่อขยาย VLAN ข้าม L3 |
| **MAC** | Media Access Control address | หมายเลขประจำการ์ดเครือข่าย 48 บิต |
| **Control plane** | — | ส่วนที่คิดและตัดสินใจ (routing protocol) |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน |
| **L3** | Layer 3 (Network) | ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing) |
| **Latency** | — | เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง |
| **Header** | — | ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ |
| **SDN** | Software-Defined Networking | การควบคุมเครือข่ายจากซอฟต์แวร์/controller ศูนย์กลาง |
| **Topology** | — | รูปแบบการเชื่อมต่อของอุปกรณ์ในเครือข่าย |
| **Metric** | — | ค่าต้นทุนของเส้นทาง ยิ่งน้อยยิ่งดี |
| **QoS** | Quality of Service | การจัดลำดับความสำคัญของ traffic |
| **DSCP** | Differentiated Services Code Point | ค่าใน IP header บอกระดับความสำคัญของ traffic |
| **Container** | — | การรันแอปแบบแยกส่วนเบากว่า VM (ใช้ kernel ร่วม) |
| **Containerlab** | — | เครื่องมือสร้าง lab เครือข่ายด้วย container |
| **YAML** | — | รูปแบบไฟล์ข้อมูลที่อ่านง่าย ใช้กับ Ansible/config |
| **Data plane** | — | ส่วนที่ส่ง packet จริง |
| **TTL** | Time To Live | ตัวนับที่ลดลงทุก hop ป้องกัน packet วนไม่รู้จบ |

<!-- glossary:end -->

---

## 1. เครือข่ายผู้ให้บริการ (SP) หน้าตาอย่างไร

```
 [ลูกค้า A สาขา 1]─CE─┐                                         ┌─CE─[ลูกค้า A สาขา 2]
                     PE1 ═══ P ═══ P ═══ P ═══ PE2
 [ลูกค้า B สาขา 1]─CE─┘      (MPLS core: รู้แค่ label/loopback)  └─CE─[ลูกค้า B สาขา 2]
```

| บทบาท | หน้าที่ |
|---|---|
| **CE** (Customer Edge) | router ของลูกค้า — ไม่รู้เรื่อง MPLS |
| **PE** (Provider Edge) | ขอบของผู้ให้บริการ — มี **VRF** ต่อลูกค้า, ใส่/ถอด label, คุย MP-BGP |
| **P** (Provider) | core router — **swap label อย่างเดียว ไม่รู้ route ของลูกค้า** ⭐ |
| Route Reflector | กระจาย VPN route ระหว่าง PE (ไม่ต้อง full mesh iBGP) |

**ชั้นของ SP:** Access (สายไปลูกค้า: ไฟเบอร์/GPON/Metro-E) → Aggregation → Core (ความจุสูงมาก) → Peering/Transit (อินเทอร์เน็ต — Level 48/49)

**ทำไม enterprise engineer ควรรู้:** ใช้บริการ MPLS VPN/Metro-E/EVPN ของ ISP *(Internet Service Provider: ผู้ให้บริการอินเทอร์เน็ต)*, DC ขนาดใหญ่ใช้ EVPN/SR, งานที่ ISP/telco/integrator (เช่น งาน SI ใน SI-Track) ต้องใช้ตรง ๆ

---

## 2. MPLS พื้นฐาน

**MPLS (Multiprotocol Label Switching)** = ส่ง packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* ตาม **label สั้น ๆ** แทนการ lookup IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ทุก hop *(การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง)*
```
 ┌────────┬───────────────────┬──────────┐
 │ L2 hdr │ MPLS label stack  │ IP packet│
 └────────┴───────────────────┴──────────┘
 Label entry (32 บิต): Label 20 บิต | TC 3 บิต (QoS, เดิม EXP) | S 1 บิต (bottom of stack) | TTL 8 บิต
```
- Label มีความหมาย **เฉพาะ router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* นั้น (local significance)**
- **Label stack:** ซ้อนได้หลายชั้น (เช่น transport label + VPN *(Virtual Private Network: อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)* label) — "Multiprotocol" เพราะขนได้ทั้ง IPv4 *(IP แบบ 32 บิต เช่น 192.168.1.10)*, IPv6 *(IP แบบ 128 บิต เช่น 2001:db8::1)*, Ethernet frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))*
- Ethertype 0x8847

### การทำงาน

| ตำแหน่ง | การกระทำ |
|---|---|
| Ingress **LER** (Label Edge Router = PE ขาเข้า) | **Push** label |
| **LSR** (Label Switch Router = P) | **Swap** label (ตาม LFIB) |
| Egress LER (PE ขาออก) | **Pop** label แล้วส่งตาม IP/VRF |

```
 PE1 --[push 100]--> P1 --[swap 100→200]--> P2 --[swap 200→300]--> PE2 --[pop]--> CE
 เส้นทางของ label จาก PE1 ถึง PE2 = LSP (Label Switched Path) — ทิศเดียว
```
### PHP — Penultimate Hop Popping
router **ก่อนสุดท้าย** ถอด label ด้านบนออกให้ (PE ปลายทางประกาศ **implicit-null, label 3**) → PE ไม่ต้อง lookup สองครั้ง (label แล้วค่อย IP)
- explicit-null (label 0) ใช้เมื่อต้องการรักษา TC/QoS bit ถึง PE

### ประโยชน์ของ MPLS ในปัจจุบัน
ความเร็วของ lookup ไม่ใช่เหตุผลหลักแล้ว (ASIC *(Application-Specific Integrated Circuit: ชิปเฉพาะที่ประมวลผล packet ได้เร็วมาก)* เร็วทั้งคู่) แต่เป็น:
1. **VPN** (L3VPN/L2VPN) — แยกลูกค้าหลายรายบน core เดียว (IP ซ้ำกันได้)
2. **Traffic Engineering** — บังคับเส้นทางได้ (ไม่ต้องตาม IGP *(Interior Gateway Protocol: routing protocol ภายในองค์กร เช่น OSPF)* shortest path)
3. **BGP-free core** — P router ไม่ต้องมี full Internet table
4. Fast reroute (FRR/TI-LFA)

---

## 3. IGP ของ SP: IS-IS

SP ส่วนใหญ่ใช้ **IS-IS** เป็น underlay *(เครือข่ายจริงที่รองรับ overlay)* IGP (แทน OSPF *(Open Shortest Path First: routing protocol แบบ link-state ใช้ในองค์กร)*)

| เหตุผล | อธิบาย |
|---|---|
| ทำงานบน L2 โดยตรง (ไม่ใช่ IP) | ไม่ถูกโจมตีด้วย IP spoofing ง่าย ๆ, รองรับ IPv4/IPv6 พร้อมกันใน instance เดียว |
| **TLV** ขยายง่าย | เพิ่มข้อมูลใหม่ (TE, Segment Routing) ได้สะดวก |
| scale ดีใน area ใหญ่ | ออกแบบ flat L2 ได้หลายร้อย router |

- Level 1 (ภายใน area) / Level 2 (backbone) / L1/L2 — คล้าย area ของ OSPF
- **NET address:** `49.0001.0100.0000.0001.00` (area 49.0001, system ID 0100.0000.0001)
```
router isis CORE
 net 49.0001.0100.0000.0001.00
 is-type level-2-only
 metric-style wide
 address-family ipv4 unicast
  segment-routing mpls                 ! (เมื่อใช้ SR)
!
interface GigabitEthernet0/0/0/0
 ! IOS-XR: ใต้ router isis
```

---

## 4. LDP — แจก Label แบบดั้งเดิม

**LDP (Label Distribution Protocol *(ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน)*)** ให้ router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* แลก label กับ neighbor สำหรับทุก prefix ใน IGP (โดยเฉพาะ loopback *(interface เสมือนที่ไม่มีวันล่ม ใช้อ้างอิงอุปกรณ์)* ของ PE *(Provider Edge: router ขอบของผู้ให้บริการที่ต่อกับลูกค้า)*)
```
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/1
 mpls ip                                ! IOS: เปิด LDP บน interface core
show mpls ldp neighbor
show mpls forwarding-table              ! LFIB: local label → outgoing label → next-hop
traceroute mpls ipv4 10.255.0.2/32      ! ตรวจ LSP
```
- **LDP-IGP sync:** ไม่ให้ IGP ใช้ลิงก์ที่ LDP ยังไม่พร้อม (ไม่เช่นนั้น traffic ที่ต้องมี label ถูกทิ้ง → blackhole)
- ปัจจุบัน **Segment Routing *(การกำหนดเส้นทางโดยใส่รายการจุดผ่านไว้ใน packet)* แทน LDP** ในเครือข่ายใหม่ (ข้อ 7)

---

## 5. MPLS L3VPN (ลงลึก — ต่อจาก Level 57)

### องค์ประกอบ

| องค์ประกอบ | หน้าที่ |
|---|---|
| **VRF** | routing table แยกต่อลูกค้าบน PE |
| **RD (Route Distinguisher)** 64 บิต | ทำให้ prefix ของลูกค้าต่างรายที่ **ซ้ำกัน** ไม่ชนกันใน BGP: RD:IPv4 = **VPNv4 prefix** (เช่น 65000:1:10.1.0.0/16 vs 65000:2:10.1.0.0/16) |
| **RT (Route Target)** extended community | ควบคุม **import/export** — route ไป VRF ไหนบ้าง (ทำ hub-and-spoke, extranet ได้) |
| **MP-BGP (VPNv4/VPNv6)** | iBGP ระหว่าง PE (ผ่าน RR) แลก VPN route + **VPN label** |
| **PE–CE routing** | static, eBGP (นิยม), OSPF, RIP — ต่อ VRF |

### Label 2 ชั้น
```
 [Transport label (ไป PE2 — จาก LDP/SR)] [VPN label (ระบุ VRF/prefix ที่ PE2 — จาก MP-BGP)] [IP ของลูกค้า]
 P router ดูแค่ transport label → ไม่รู้จัก IP ลูกค้าเลย
 PHP ที่ P ตัวสุดท้ายถอด transport → PE2 เห็น VPN label → รู้ว่าเป็น VRF ไหน
```
### Config ตัวอย่าง (Cisco IOS-XE PE)
```
vrf definition CUST-A
 rd 65000:1
 address-family ipv4
  route-target export 65000:1
  route-target import 65000:1
!
interface GigabitEthernet0/2
 description to CE-A1
 vrf forwarding CUST-A
 ip address 192.168.100.1 255.255.255.252
!
router bgp 65000
 neighbor 10.255.0.10 remote-as 65000          ! RR
 neighbor 10.255.0.10 update-source Loopback0
 address-family vpnv4
  neighbor 10.255.0.10 activate
  neighbor 10.255.0.10 send-community extended  ! ต้องส่ง RT
 address-family ipv4 vrf CUST-A
  neighbor 192.168.100.2 remote-as 65101        ! eBGP กับ CE ลูกค้า
  neighbor 192.168.100.2 activate
  neighbor 192.168.100.2 as-override            ! ลูกค้าใช้ AS เดียวกันทุกสาขา
```
```
show bgp vpnv4 unicast all summary
show bgp vpnv4 unicast vrf CUST-A
show ip route vrf CUST-A
ping vrf CUST-A 10.2.0.1
show mpls forwarding-table vrf CUST-A
```
### ปัญหาที่พบบ่อย
- ลูกค้าใช้ AS เดียวกันทุกสาขา → eBGP loop prevention ทิ้ง route → `as-override` (PE) หรือ `allowas-in` (CE)
- ลูกค้า multihomed (2 PE) + OSPF PE–CE → ต้องระวัง loop (down bit/domain tag)
- RT import/export ไม่ตรง → route ไม่ปรากฏใน VRF
- ลืม `send-community extended` → RT หาย

---

## 6. L2VPN

| บริการ | ลักษณะ | เทคโนโลยีเดิม → ใหม่ |
|---|---|---|
| **VPWS / E-Line** (point-to-point) | "สายเสมือน" L2 ระหว่าง 2 จุด | AToM/pseudowire (LDP) → **EVPN-VPWS** |
| **VPLS / E-LAN** (multipoint) | "switch เสมือน" หลายจุดอยู่ใน broadcast domain เดียว | VPLS (LDP/BGP, flood-and-learn, full mesh PW) → **EVPN (MPLS หรือ VXLAN)** |
| E-Tree | hub-and-spoke L2 | EVPN-ETREE |

**ทำไม EVPN มาแทน VPLS:** ใช้ BGP *(Border Gateway Protocol: routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้)* เรียนรู้ MAC (control plane) แทน flood-and-learn, **active-active multihoming** (ESI) ซึ่ง VPLS ทำได้ยาก, MAC mobility, ARP *(Address Resolution Protocol: หา MAC address จาก IP ในวงเดียวกัน)* suppression, รวม L2+L3 *(Layer 3 (Network): ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing))* ใน protocol *(ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน)* เดียว (เหมือนใน DC — Level 74)

---

## 7. Traffic Engineering: RSVP-TE → Segment Routing

### ปัญหา
IGP *(routing protocol ภายในองค์กร เช่น OSPF)* เลือก **shortest path เส้นเดียว** → ลิงก์ที่สั้นแน่น ลิงก์สำรองว่าง; บางบริการต้องการ path ที่ latency *(เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง)* ต่ำ หรือหลีกเลี่ยงบางลิงก์ (disjoint path)

### RSVP-TE (ดั้งเดิม)
สร้าง **TE tunnel** ที่ระบุ path/bandwidth จองไว้ → **ทุก router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* ตลอดเส้นทางต้องเก็บ state ของทุก tunnel** → เมื่อ tunnel มีหลายหมื่น ดูแลยากมาก, scale ไม่ดี

### Segment Routing (SR) ⭐
**Source routing:** router ต้นทางใส่ "รายการคำสั่ง" (segment list) ลงใน packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* → router กลางทางทำตามโดย **ไม่ต้องเก็บ state ต่อ flow/tunnel**

| ประเภท Segment | ความหมาย |
|---|---|
| **Prefix-SID** (Node-SID) | "ไปหา router X ด้วย shortest path" — ค่า **global** (index + SRGB เช่น 16000 + 1 = 16001) |
| **Adjacency-SID** | "ออกทางลิงก์นี้" — ค่า local |
| Binding-SID, Anycast-SID | อ้างอิง policy/กลุ่ม |

```
 ต้องการไป PE2 แต่บังคับให้ผ่าน P3 (หลีกลิงก์ที่แน่น):
 segment list = [16003 (ไป P3), 16002 (ไป PE2)]
 ไม่มี router ใดต้องเก็บ state ของ path นี้ — อยู่ใน header ของ packet
```
- **SR-MPLS:** segment = MPLS *(Multiprotocol Label Switching: เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ)* label, label แจกโดย **IGP (IS-IS/OSPF extensions)** → **ไม่ต้องใช้ LDP/RSVP** (protocol *(ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน)* น้อยลง)
- **SRv6:** segment = **IPv6 *(IP แบบ 128 บิต เช่น 2001:db8::1)* address** (SID) ใน Segment Routing Header *(ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ)* — ไม่ต้องมี MPLS เลย, รองรับ "network programming" (SID แทน function เช่น End.DT4 = decap แล้ว lookup VRF *(Virtual Routing and Forwarding: routing table แยกหลายชุดบนอุปกรณ์เดียว)*) → ทำ L3VPN/EVPN บน IPv6 ล้วน
- **SR-TE Policy:** คำนวณ path ตามเงื่อนไข (latency ต่ำสุด, หลีกลิงก์, disjoint) โดย headend หรือ **PCE** (controller — SDN *(Software-Defined Networking: การควบคุมเครือข่ายจากซอฟต์แวร์/controller ศูนย์กลาง)*, Level 88) + **Flex-Algo** (IGP คำนวณหลาย topology *(รูปแบบการเชื่อมต่อของอุปกรณ์ในเครือข่าย)* ตาม metric *(ค่าต้นทุนของเส้นทาง ยิ่งน้อยยิ่งดี)* ต่างกัน เช่น latency)
```
! IOS-XR: เปิด SR-MPLS ใน IS-IS + Prefix-SID
router isis CORE
 address-family ipv4 unicast
  segment-routing mpls
 interface Loopback0
  address-family ipv4 unicast
   prefix-sid index 1                    ! → label 16001 (SRGB เริ่ม 16000)
!
show isis segment-routing label table
show mpls forwarding
```

### TI-LFA (Topology-Independent Loop-Free Alternate)
คำนวณ **เส้นทางสำรองล่วงหน้า** สำหรับทุก prefix (ใช้ segment list บังคับ path สำรองที่ไม่ loop ได้ในทุก topology) → ลิงก์/โหนดเสีย สลับได้ **< 50 ms** โดยไม่รอ IGP converge
```
router isis CORE
 interface GigabitEthernet0/0/0/0
  address-family ipv4 unicast
   fast-reroute per-prefix
   fast-reroute per-prefix ti-lfa
```

### เปรียบเทียบ

| | LDP + RSVP-TE | Segment Routing |
|---|---|---|
| Protocols | IGP + LDP + RSVP | **IGP อย่างเดียว** (+ BGP สำหรับ VPN) |
| State ใน core | ต่อ tunnel | **ไม่มี** (อยู่ใน packet) |
| Fast reroute | RSVP FRR (ต้องตั้ง bypass) / LFA (ครอบคลุมไม่หมด) | **TI-LFA ครอบคลุม 100%** |
| SDN/controller | ยาก | ออกแบบมาให้ทำงานกับ PCE/controller |

---

## 8. QoS ใน MPLS

- **TC bits (3 บิต)** ใน label → 8 class
- โหมด DiffServ tunneling: **Uniform** (QoS ของลูกค้ากับ SP ใช้ค่าเดียวกัน), **Pipe/Short-pipe** (SP ใช้ QoS ของตัวเองใน core แต่รักษา DSCP *(Differentiated Services Code Point: ค่าใน IP header บอกระดับความสำคัญของ traffic)* ของลูกค้าไว้)
- SP ขายบริการเป็น class (เช่น Real-time/Business/Best-effort) → ลูกค้าต้อง **mark DSCP ให้ตรงกับที่ SP กำหนด** (Level 54/57)

---

## 9. Lab แนะนำ

| แพลตฟอร์ม | หมายเหตุ |
|---|---|
| **Cisco XRd** (container ของ IOS-XR) / IOS-XRv 9000 | ดีที่สุดสำหรับ SR/TI-LFA/EVPN แบบ SP (ต้องมีสิทธิ์ใช้ image) |
| **Nokia SR Linux** (ฟรี) | EVPN, MPLS/SR ใน DC และกำลังเพิ่มฟีเจอร์ SP |
| Juniper vMX/cRPD/vJunos | MPLS/L3VPN/SR ครบ |
| **FRRouting** (ฟรี) | IS-IS SR, LDP, L3VPN, BGP บน Linux — ทดลองแนวคิดได้ดี |
| containerlab | สร้าง topology หลาย router จาก YAML (Level 84) |

**ลำดับ lab:** IS-IS core 4 router → LDP + ping PE *(router ขอบของผู้ให้บริการที่ต่อกับลูกค้า)* loopback *(interface เสมือนที่ไม่มีวันล่ม ใช้อ้างอิงอุปกรณ์)* ด้วย label → L3VPN 2 ลูกค้า IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ซ้ำ → แทน LDP ด้วย SR-MPLS → TI-LFA (ตัดลิงก์ วัด loss) → EVPN-VPWS → SR-TE policy

---

## 10. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| MPLS ใช้เพราะเร็วกว่า IP routing | ปัจจุบันใช้เพื่อ VPN, TE, BGP-free core, FRR |
| RD กับ RT คือสิ่งเดียวกัน | RD ทำให้ prefix ไม่ซ้ำ, RT ควบคุม import/export |
| P router ต้องรู้ route ของลูกค้า | รู้แค่ loopback ของ PE/label |
| SR ต้องเปลี่ยนฮาร์ดแวร์ทั้งหมด | SR-MPLS ใช้ data plane MPLS เดิมได้ — เปลี่ยน control plane |
| VPLS ดีพอ ไม่ต้องใช้ EVPN | EVPN ดีกว่าเรื่อง multihoming, control plane, scale |

---

## 11. Cheat Sheet

```
CE (ลูกค้า) · PE (VRF, push/pop, MP-BGP) · P (swap only, ไม่รู้ route ลูกค้า) · RR
Label 32 บิต: label 20 · TC 3 · S 1 · TTL 8 · local significance · stack · LSP ทิศเดียว
Push (ingress) · Swap (P) · Pop (egress) · PHP: implicit-null (3) / explicit-null (0)
IS-IS: L1/L2, NET 49.xxxx..., TLV, IPv4+IPv6 · LDP: mpls ip, LDP-IGP sync
L3VPN: VRF · RD (unique prefix) · RT (import/export) · MP-BGP VPNv4 + send-community extended
       label 2 ชั้น (transport + VPN) · as-override/allowas-in
L2VPN: VPWS (E-Line) · VPLS (E-LAN) → EVPN (BGP MAC, multihoming)
TE: RSVP-TE (state ต่อ tunnel) → SR (source routing, ไม่มี state) · Prefix-SID (global) · Adj-SID (local)
SR-MPLS (label จาก IGP, ไม่ต้อง LDP) · SRv6 (SID = IPv6) · SR-TE policy · PCE · Flex-Algo
TI-LFA < 50 ms · QoS: TC bits, uniform/pipe
```

---

## 12. แบบทดสอบ 10 ข้อ

1. PE *(router ขอบของผู้ให้บริการที่ต่อกับลูกค้า)*, P, CE *(Customer Edge: router ของลูกค้าที่ต่อกับผู้ให้บริการ)* ทำหน้าที่อะไร
2. โครงสร้างของ MPLS *(เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ)* label มีกี่ส่วน อะไรบ้าง
3. PHP คืออะไร มีประโยชน์อย่างไร
4. ทำไม SP นิยม IS-IS *(routing protocol แบบ link-state นิยมในผู้ให้บริการ)*
5. RD กับ RT ต่างกันอย่างไร
6. ทำไม P router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* ไม่ต้องรู้ route ของลูกค้า (อธิบายด้วย label 2 ชั้น)
7. ลูกค้าใช้ AS 65101 ทุกสาขา route ไม่ข้ามสาขา เพราะอะไร แก้อย่างไร
8. Segment Routing *(การกำหนดเส้นทางโดยใส่รายการจุดผ่านไว้ใน packet)* ต่างจาก RSVP-TE อย่างไร
9. Prefix-SID กับ Adjacency-SID ต่างกันอย่างไร
10. TI-LFA ให้ประโยชน์อะไร

<details><summary><b>เฉลย</b></summary>

1. CE = router ของลูกค้า (ไม่รู้ MPLS); PE = ขอบ SP มี VRF *(routing table แยกหลายชุดบนอุปกรณ์เดียว)* ใส่/ถอด label คุย MP-BGP; P = core ที่ swap label อย่างเดียว
2. 4 ส่วน: label 20 บิต, TC 3 บิต, S (bottom of stack) 1 บิต, TTL *(Time To Live: ตัวนับที่ลดลงทุก hop ป้องกัน packet วนไม่รู้จบ)* 8 บิต
3. Router ก่อนสุดท้ายถอด label บนสุดออก (PE ประกาศ implicit-null) ทำให้ PE ไม่ต้อง lookup สองครั้ง
4. ทำงานบน L2 *(Layer 2 (Data Link): ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address)* ไม่ใช่ IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)*, ใช้ TLV ขยายง่าย (TE/SR), รองรับ IPv4/IPv6 ใน instance เดียว, scale ดี
5. RD ทำให้ prefix ที่ซ้ำกันของลูกค้าต่างรายไม่ชนกันใน BGP (VPNv4); RT ควบคุมว่า route ถูก import/export ไปยัง VRF ใด
6. Packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* มี transport label (ไป PE ปลายทาง) อยู่บน VPN *(อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)* label — P ดูแค่ transport label จึงต้องรู้แค่เส้นทางไป loopback *(interface เสมือนที่ไม่มีวันล่ม ใช้อ้างอิงอุปกรณ์)* ของ PE
7. eBGP *(BGP ระหว่างต่าง AS)* loop prevention: CE เห็น AS ของตัวเองใน AS path จึงทิ้ง — ใช้ `as-override` บน PE หรือ `allowas-in` บน CE
8. SR ใส่ segment list ใน packet (source routing) ไม่ต้องเก็บ state ต่อ tunnel ใน core และไม่ต้องใช้ LDP/RSVP; RSVP-TE ต้องเก็บ state ทุก tunnel ทุก router
9. Prefix-SID = ไปยัง router/prefix ด้วย shortest path ค่า global; Adjacency-SID = ออกทางลิงก์เฉพาะ ค่า local
10. มีเส้นทางสำรองที่คำนวณไว้ล่วงหน้าครอบคลุมทุก topology *(รูปแบบการเชื่อมต่อของอุปกรณ์ในเครือข่าย)* สลับได้ภายใน < 50 ms โดยไม่รอ IGP *(routing protocol ภายในองค์กร เช่น OSPF)* converge
</details>

---

➡️ ต่อไป: **Level 98 — Networking for AI / HPC Data Centers**
