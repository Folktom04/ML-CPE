# บทเรียน Level 79 — Hybrid & Multi-Cloud Connectivity (ฉบับละเอียด)

> อ่านจบแล้วจะ: เลือกวิธีเชื่อม on-prem กับ cloud (Site-to-Site VPN, Direct Connect/ExpressRoute/Interconnect) · ตั้ง IPsec VPN + BGP ไป AWS · ออกแบบ redundancy · จัดการ routing (AS path, prefix, MED, ข้อจำกัดจำนวน route) · Hybrid DNS · IP planning ข้าม cloud · multi-cloud networking · ความปลอดภัยและการแก้ปัญหา

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **Cloud** | — | บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้ |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ |
| **IPsec** | — | ชุด protocol เข้ารหัสระดับ IP ใช้ทำ VPN |
| **BGP** | Border Gateway Protocol | routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้ |
| **AWS** | Amazon Web Services | ผู้ให้บริการ cloud ของ Amazon |
| **Redundancy** | — | การมีอุปกรณ์/เส้นทางสำรองเผื่อตัวหลักเสีย |
| **MED** | Multi-Exit Discriminator | ค่าใน BGP บอกเพื่อนบ้านว่าควรเข้าทางไหน |
| **DNS** | Domain Name System | ระบบแปลงชื่อโดเมนเป็น IP |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **Hybrid cloud** | — | การใช้ on-premises ร่วมกับ cloud |
| **Azure** | — | ผู้ให้บริการ cloud ของ Microsoft |
| **GCP** | Google Cloud Platform | ผู้ให้บริการ cloud ของ Google |
| **Bandwidth** | — | ความจุสูงสุดของลิงก์ที่ส่งข้อมูลได้ต่อวินาที |
| **ECMP** | Equal-Cost Multi-Path | ใช้หลายเส้นทางที่ต้นทุนเท่ากันพร้อมกัน |
| **Direct Connect** | — | วงจรส่วนตัวเชื่อมองค์กรกับ AWS |
| **ExpressRoute** | — | วงจรส่วนตัวเชื่อมองค์กรกับ Azure |
| **Latency** | — | เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง |
| **SD-WAN** | Software-Defined WAN | การจัดการหลายลิงก์ WAN แบบอัตโนมัติจากศูนย์กลาง |
| **Underlay** | — | เครือข่ายจริงที่รองรับ overlay |
| **AZ** | Availability Zone | ศูนย์ข้อมูลแยกกันภายในภูมิภาคเดียวของ cloud |
| **Failover** | — | การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย |
| **IOS** | Cisco Internetwork Operating System | ระบบปฏิบัติการของอุปกรณ์ Cisco |
| **VPC** | Virtual Private Cloud | เครือข่ายส่วนตัวเสมือนบน cloud |
| **TGW** | Transit Gateway | router กลางเชื่อมหลาย VPC และ on-premises บน AWS |
| **Subnet** | — | วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่ |
| **CIDR** | Classless Inter-Domain Routing | การเขียนขนาดวงแบบ /24 แทน subnet mask |
| **Local Preference** | — | ค่าใน BGP เลือกทางออกภายใน AS (สูงดีกว่า) |
| **AS-path prepend** | — | เพิ่ม AS ซ้ำใน BGP ให้เส้นทางดูไกลขึ้น |
| **Stateful** | — | firewall ที่จำสถานะการเชื่อมต่อ ขากลับผ่านอัตโนมัติ |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย |
| **BFD** | Bidirectional Forwarding Detection | ตรวจลิงก์เสียในระดับมิลลิวินาที |
| **Resolver** | — | DNS server ที่ไล่ถามแทนเครื่องผู้ใช้ |
| **IPAM** | IP Address Management | ระบบจัดการและจองการใช้ IP |
| **NetBox** | — | ระบบเก็บข้อมูลอุปกรณ์และ IP เป็นแหล่งข้อมูลจริง |
| **NAT** | Network Address Translation | แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน) |
| **Hub** | — | อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต |
| **Control plane** | — | ส่วนที่คิดและตัดสินใจ (routing protocol) |
| **IaC** | Infrastructure as Code | การกำหนดโครงสร้างระบบด้วยโค้ด |
| **Terraform** | — | เครื่องมือสร้างโครงสร้างพื้นฐานจากโค้ด (IaC) |
| **NGFW** | Next-Generation Firewall | firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter |
| **Prefix-list** | — | รายการกรองช่วง IP สำหรับ routing |
| **Default route** | — | เส้นทาง 0.0.0.0/0 ใช้เมื่อไม่มีเส้นทางที่ตรงกว่า |
| **Zero Trust** | — | แนวคิดไม่ไว้ใจโดยปริยาย ตรวจสอบทุกครั้ง |
| **ZTNA** | Zero Trust Network Access | ให้สิทธิ์เข้าเฉพาะแอปที่อนุญาตหลังตรวจตัวตน/อุปกรณ์ |
| **SIEM** | Security Information and Event Management | ระบบรวมและวิเคราะห์ log ด้านความปลอดภัย |
| **IKE** | Internet Key Exchange | ขั้นตอนเจรจาและแลกกุญแจของ IPsec |
| **UDP** | User Datagram Protocol | protocol ส่งข้อมูลแบบเร็ว ไม่รับประกันการถึง |
| **PSK** | Pre-Shared Key | รหัสผ่านร่วมที่ทุกคนใช้เหมือนกัน |
| **ISP** | Internet Service Provider | ผู้ให้บริการอินเทอร์เน็ต |
| **ASN** | Autonomous System Number | หมายเลของค์กรในระบบ BGP |
| **ACL** | Access Control List | รายการกฎอนุญาต/ปฏิเสธ traffic |
| **TCP** | Transmission Control Protocol | protocol ส่งข้อมูลแบบเชื่อถือได้ ครบ เรียงลำดับ |
| **RIB** | Routing Information Base | ตาราง route ที่ control plane คำนวณ |
| **SLA** | Service Level Agreement | ข้อตกลงระดับบริการ เช่น uptime ที่รับประกัน |
| **MSS** | Maximum Segment Size | ขนาดข้อมูลสูงสุดใน TCP segment หนึ่ง |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **MTU** | Maximum Transmission Unit | ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์ |
| **Service mesh** | — | ชั้นจัดการการสื่อสารระหว่าง microservice (mTLS, routing) |
| **eBPF** | — | เทคโนโลยีรันโปรแกรมใน Linux kernel ใช้ทำ network/security |

<!-- glossary:end -->

---

## 1. Hybrid vs Multi-Cloud

| | ความหมาย | ตัวอย่าง |
|---|---|---|
| **Hybrid cloud** | on-premises + public cloud ทำงานร่วมกัน | ERP อยู่ DC, เว็บ/analytics อยู่ AWS |
| **Multi-cloud** | ใช้ cloud มากกว่า 1 เจ้า | แอปอยู่ AWS, Microsoft 365/Entra อยู่ Azure, BigQuery อยู่ GCP |

ความท้าทายด้าน network: **เชื่อมต่อ, routing, IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ไม่ชน, DNS *(Domain Name System: ระบบแปลงชื่อโดเมนเป็น IP)*, security policy ที่สม่ำเสมอ, visibility, ค่าใช้จ่าย**

---

## 2. วิธีเชื่อม On-Prem ↔ Cloud

| วิธี | การทำงาน | Bandwidth | Latency/ความเสถียร | เวลาติดตั้ง | ราคา |
|---|---|---|---|---|---|
| **Site-to-Site IPsec VPN** | อุโมงค์เข้ารหัสผ่านอินเทอร์เน็ต | ~1.25 Gbps ต่อ tunnel (AWS) — รวมหลาย tunnel ด้วย ECMP | ขึ้นกับอินเทอร์เน็ต ไม่แน่นอน | นาที–ชั่วโมง | ต่ำ |
| **Dedicated/Private connection** — AWS **Direct Connect**, Azure **ExpressRoute**, GCP **Cloud Interconnect** | วงจรส่วนตัวจาก DC/colocation/ผู้ให้บริการไปยัง cloud | 50 Mbps – 100 Gbps | **คงที่, latency ต่ำ** ไม่ผ่านอินเทอร์เน็ต | สัปดาห์–เดือน | สูงกว่า (port + วงจร + partner) แต่ค่า egress ต่อ GB ถูกกว่า |
| SD-WAN ขยายเข้า cloud | virtual edge ของ SD-WAN ใน VPC/vWAN | ตาม instance | ใช้หลาย underlay | เร็ว | license |

### Direct Connect / ExpressRoute — รูปแบบการเชื่อม
```
 [On-prem router] ── วงจร (MPLS/Metro Ethernet ของผู้ให้บริการ) ──► [Colocation / DX location]
                                                                    └── cross-connect ──► [AWS DX router]
 - Dedicated connection: port ของเราเอง (1/10/100G)
 - Hosted connection: ผ่าน partner (ขนาดเล็กกว่า)
 - ใช้ 802.1Q VLAN แยก Virtual Interface (VIF): Private VIF (ไป VPC/TGW ผ่าน DX Gateway), Transit VIF, Public VIF
 - ใช้ BGP บนแต่ละ VIF
```
⚠️ Direct Connect/ExpressRoute **ไม่เข้ารหัสโดยค่าเริ่มต้น** — ถ้าต้องการ ใช้ **MACsec** (บน port ที่รองรับ) หรือ IPsec VPN บน DX

---

## 3. Site-to-Site VPN ไป AWS (ตัวอย่างที่ใช้จริงบ่อย)

### องค์ประกอบ
```
 On-prem: [Customer Gateway device (firewall/router) public IP 198.51.100.10, ASN 65010]
                │  Tunnel 1 (169.254.10.0/30)       │  Tunnel 2 (169.254.11.0/30)
                ▼                                   ▼
 AWS:     [Virtual Private Gateway หรือ Transit Gateway, ASN 64512]  ← 2 endpoint คนละ AZ
```
- AWS ให้ **2 tunnel ต่อ VPN connection** (endpoint คนละ AZ *(Availability Zone: ศูนย์ข้อมูลแยกกันภายในภูมิภาคเดียวของ cloud)*) → **ต้องขึ้นทั้ง 2 tunnel**
- เลือก **dynamic routing (BGP)** ⭐ แทน static — failover *(การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย)* อัตโนมัติ
- ดาวน์โหลด config ตัวอย่างตามยี่ห้อ (Cisco/Fortinet/Palo Alto/pfSense) จาก console

### ตัวอย่างฝั่ง Cisco IOS (ย่อ — ใช้ค่าจากไฟล์ที่ AWS ให้)
```
crypto ikev2 proposal AWS-PROP
 encryption aes-cbc-256
 integrity sha256
 group 14
crypto ikev2 policy AWS-POL
 proposal AWS-PROP
crypto ikev2 keyring AWS-KR
 peer AWS-T1
  address 52.x.x.1
  pre-shared-key <PSK จากไฟล์ config>
crypto ikev2 profile AWS-PROF
 match identity remote address 52.x.x.1 255.255.255.255
 authentication remote pre-share
 authentication local pre-share
 keyring local AWS-KR
 dpd 10 3 on-demand
crypto ipsec transform-set AWS-TS esp-aes 256 esp-sha256-hmac
 mode tunnel
crypto ipsec profile AWS-IPSEC
 set transform-set AWS-TS
 set pfs group14
 set ikev2-profile AWS-PROF
interface Tunnel1
 ip address 169.254.10.2 255.255.255.252
 ip mtu 1436
 ip tcp adjust-mss 1379                 ! สำคัญ: กันปัญหา MTU (Level 58)
 tunnel source GigabitEthernet0/0
 tunnel destination 52.x.x.1
 tunnel mode ipsec ipv4
 tunnel protection ipsec profile AWS-IPSEC
router bgp 65010
 neighbor 169.254.10.1 remote-as 64512
 neighbor 169.254.10.1 timers 10 30
 address-family ipv4
  network 10.0.0.0 mask 255.255.0.0     ! ประกาศ on-prem (ต้องมีใน routing table)
  neighbor 169.254.10.1 activate
  neighbor 169.254.10.1 prefix-list FROM-AWS in
  maximum-paths 2                       ! ECMP 2 tunnel (เมื่อใช้ TGW)
ip prefix-list FROM-AWS seq 10 permit 10.20.0.0/16 le 24
```
- อย่าลืม **route propagation** ใน route table ของ VPC (หรือ TGW *(Transit Gateway: router กลางเชื่อมหลาย VPC และ on-premises บน AWS)* route table) ให้ subnet *(วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่)* รู้ route กลับ on-prem
- ตรวจ SG ของ instance ให้รับจาก CIDR *(Classless Inter-Domain Routing: การเขียนขนาดวงแบบ /24 แทน subnet mask)* ของ on-prem

---

## 4. ออกแบบ Redundancy

```
 ระดับพื้นฐาน:   1 router + VPN 2 tunnel
 ดีขึ้น:         2 router on-prem (คนละ ISP) × VPN ละ 2 tunnel
 Enterprise:     Direct Connect (หลัก) + Site-to-Site VPN (สำรอง)
 Critical:       DX 2 วงจร 2 location (คนละ device/ผู้ให้บริการ) + VPN สำรอง
                 (AWS เรียก "Maximum Resiliency")
```
### ควบคุมเส้นทางหลัก/สำรองด้วย BGP (Level 49)

| ต้องการ | ทำ |
|---|---|
| **ขาออกจาก on-prem** ใช้ DX เป็นหลัก | **Local Preference** สูงกว่าสำหรับ route ที่รับจาก DX |
| **ขาเข้าจาก AWS** ใช้ DX เป็นหลัก | AWS ชอบ DX มากกว่า VPN อยู่แล้ว (เมื่อ prefix เท่ากัน) · ใช้ **AS-path prepend** บน VPN หรือประกาศ **prefix ที่เจาะจงกว่า** บน DX · BGP community ของ AWS |
| Active/active สองวงจร DX | ECMP (prefix และ AS path เท่ากัน) |

⚠️ ระวัง **asymmetric routing** (ไปทาง DX กลับทาง VPN) → stateful *(firewall ที่จำสถานะการเชื่อมต่อ ขากลับผ่านอัตโนมัติ)* firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* ตัด session
**BFD** *(Bidirectional Forwarding Detection: ตรวจลิงก์เสียในระดับมิลลิวินาที)* บน DX เพื่อ failover *(การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย)* เร็ว · ทดสอบ failover จริงตามรอบ (ถอดวงจร/ปิด BGP) — DR ที่ไม่เคยทดสอบ = ไม่มี

### ข้อจำกัดที่ต้องรู้
- จำนวน route ที่ประกาศเข้า AWS ต่อ BGP session มีจำกัด (เช่น **100 route บน VPN/Private VIF**) — เกินแล้ว session ล่ม → **summarize** ก่อนประกาศ
- Azure *(ผู้ให้บริการ cloud ของ Microsoft)* ExpressRoute *(วงจรส่วนตัวเชื่อมองค์กรกับ Azure)* ก็มีข้อจำกัดจำนวน prefix ที่คล้ายกัน — ตรวจเอกสารล่าสุด

---

## 5. Hybrid DNS — ส่วนที่มักถูกลืมแต่ทำให้ใช้งานไม่ได้

ผู้ใช้ on-prem ต้อง resolve ชื่อใน cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)* และ server ใน cloud ต้อง resolve ชื่อ on-prem (`corp.local`, AD)
```
 On-prem DNS (AD) ── conditional forwarder: aws.corp.example → Route 53 Resolver INBOUND endpoint IP (10.20.5.10/11)
 VPC ── Resolver OUTBOUND endpoint + Forwarding rule: corp.local → 10.0.0.53, 10.0.0.54 (DC ของ on-prem)
```
- Azure *(ผู้ให้บริการ cloud ของ Microsoft)*: **Private DNS Resolver** (inbound/outbound) · GCP *(Google Cloud Platform: ผู้ให้บริการ cloud ของ Google)*: Cloud DNS forwarding/peering
- **Private endpoint DNS** (privatelink.blob.core.windows.net, vpce DNS): on-prem ต้อง forward โซนเหล่านั้นไปยัง resolver ของ cloud ไม่เช่นนั้นจะได้ public IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* แทน private IP
- DNS ต้องผ่าน tunnel → อนุญาต UDP/TCP 53 ใน SG/firewall ทั้งสองฝั่ง

---

## 6. IP Address Planning ข้าม Hybrid/Multi-Cloud

```
 10.0.0.0/12    On-prem (DC, สาขา)
 10.16.0.0/12   AWS   (ต่อ region/บัญชี: /16 ต่อ VPC)
 10.32.0.0/12   Azure
 10.48.0.0/12   GCP
 100.64.0.0/10  (บางองค์กรใช้สำหรับ Pod CIDR/ส่วนที่ไม่ต้อง route ข้ามกัน)
```
- **ห้ามชน** — หลังเชื่อมแล้วแก้ยากมาก · ใช้ **IPAM** *(IP Address Management: ระบบจัดการและจองการใช้ IP)* กลาง (NetBox *(ระบบเก็บข้อมูลอุปกรณ์และ IP เป็นแหล่งข้อมูลจริง)*, AWS *(Amazon Web Services: ผู้ให้บริการ cloud ของ Amazon)* VPC *(Virtual Private Cloud: เครือข่ายส่วนตัวเสมือนบน cloud)* IPAM, Infoblox)
- ออกแบบให้ **summarize ได้** (ประกาศเป็นก้อนใหญ่ — ช่วยเรื่องจำกัดจำนวน route)
- ถ้าชนแล้ว (ควบรวมบริษัท/ลูกค้า): NAT (ซับซ้อน), PrivateLink, หรือย้าย IP

---

## 7. Multi-Cloud Networking

### วิธีเชื่อม cloud กับ cloud

| วิธี | หมายเหตุ |
|---|---|
| **ผ่าน on-prem/colocation** (hub ที่ DC) | ใช้วงจรที่มีอยู่ แต่ latency/backhaul |
| **Cloud exchange/NaaS** (Equinix Fabric, Megaport) | ต่อ virtual cross-connect ไปหลาย cloud จากจุดเดียว เร็ว ยืดหยุ่น |
| **IPsec VPN ระหว่าง cloud** (AWS TGW ↔ Azure VPN GW) | ง่าย ถูก แต่ผ่านอินเทอร์เน็ต |
| **Multi-cloud network platform** (Aviatrix, Alkira, Prosimo) | control plane รวม, segmentation/visibility สม่ำเสมอ |
| **Cross-cloud interconnect** ที่ผู้ให้บริการทำร่วมกัน (เช่น GCP Cross-Cloud Interconnect, Oracle–Azure) | ตรวจความพร้อมใน region |

### ความท้าทาย
- **Security policy คนละภาษา** (SG vs NSG vs GCP firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)*) → ใช้ IaC (Terraform) + policy as code, หรือ NGFW *(Next-Generation Firewall: firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter)* ยี่ห้อเดียวกันในทุก cloud
- **Visibility** — flow log คนละรูปแบบ → รวมเข้า SIEM/observability กลาง
- **Egress cost** ข้าม cloud แพง → วาง data ใกล้ compute
- ทักษะทีม — ต้องรู้หลาย cloud

---

## 8. Security ใน Hybrid

- แบ่ง **routing domain** (TGW *(router กลางเชื่อมหลาย VPC และ on-premises บน AWS)* route table/VRF) — Dev ไม่ควรเข้าถึง Prod on-prem
- **Inspection:** บังคับ traffic hybrid ผ่าน firewall (inspection VPC/hub VNet หรือ firewall on-prem)
- กรอง route ที่รับ/ส่ง (prefix-list) ป้องกันการประกาศ default route *(เส้นทาง 0.0.0.0/0 ใช้เมื่อไม่มีเส้นทางที่ตรงกว่า)* หรือ prefix ผิดพลาด
- เข้ารหัสบน private link ตามความจำเป็น (MACsec/IPsec)
- Zero trust *(แนวคิดไม่ไว้ใจโดยปริยาย ตรวจสอบทุกครั้ง)*: ZTNA *(Zero Trust Network Access: ให้สิทธิ์เข้าเฉพาะแอปที่อนุญาตหลังตรวจตัวตน/อุปกรณ์)* สำหรับผู้ใช้เข้าแอปใน cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)* แทนการเปิดทั้งเครือข่าย (Level 60/66)
- Log: VPN/BGP state, flow logs, DNS *(ระบบแปลงชื่อโดเมนเป็น IP)* logs → SIEM *(Security Information and Event Management: ระบบรวมและวิเคราะห์ log ด้านความปลอดภัย)*; แจ้งเตือนเมื่อ tunnel/BGP ล่ม

---

## 9. Troubleshooting

| อาการ | ตรวจ |
|---|---|
| Tunnel ไม่ขึ้น (IKE) | public IP/NAT-T (UDP 500/4500), PSK, proposal ไม่ตรง (encryption/DH/lifetime), firewall ISP |
| Tunnel ขึ้นแต่ BGP ไม่ขึ้น | IP inside tunnel (169.254.x.x/30) ผิด, ASN ผิด, ACL บล็อก TCP 179 |
| BGP ขึ้นแต่ ping ไม่ได้ | ไม่ได้ประกาศ prefix (ไม่อยู่ใน RIB), ไม่ได้เปิด **route propagation** ใน VPC route table, SG/NSG, firewall on-prem |
| Tunnel ขึ้นลงเป็นระยะ | DPD, ไม่มี traffic (idle timeout) → ใช้ BGP keepalive หรือ SLA probe |
| แอปช้า/ค้าง โอนไฟล์ไม่ได้ | MTU/MSS (ตั้ง `ip tcp adjust-mss 1379`) |
| ใช้เส้น VPN แทน DX | Local pref/AS path/prefix length, BGP ของ DX ล่ม |
| resolve ชื่อไม่ได้ข้ามฝั่ง | conditional forwarder/resolver rule, SG ของ resolver endpoint |

```
show crypto ikev2 sa ; show crypto ipsec sa | i pkts|peer
show ip bgp summary ; show ip bgp neighbors 169.254.10.1 advertised-routes
ping 10.20.10.15 source Loopback0 df-bit size 1400
# AWS: VPN connection → Tunnel details (status, BGP routes received) · CloudWatch TunnelState
```

---

## 10. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| Direct Connect เข้ารหัสอยู่แล้ว | ไม่เข้ารหัสโดยค่าเริ่มต้น — ใช้ MACsec/IPsec |
| ตั้ง VPN แค่ tunnel เดียวพอ | AWS ให้ 2 tunnel (2 AZ) ใช้ทั้งคู่ + BGP |
| BGP ขึ้นแล้วใช้งานได้ทันที | ต้องเปิด route propagation และ security group/firewall ด้วย |
| ประกาศ route เท่าไรก็ได้ | มีจำกัด (เช่น 100) — summarize |
| DNS จัดการทีหลังได้ | ไม่มี hybrid DNS แอปจำนวนมากใช้ไม่ได้ |

---

## 11. Cheat Sheet

```
Hybrid = on-prem + cloud · Multi-cloud = หลาย provider
VPN (เร็ว ถูก ผ่านเน็ต ~1.25G/tunnel) vs DX/ExpressRoute/Interconnect (private, เสถียร, ไม่เข้ารหัส default)
AWS VPN: 2 tunnel/2 AZ · BGP · 169.254.x.x/30 · MSS 1379 · route propagation
Redundancy: DX + VPN backup → DX ×2 location · BFD · ทดสอบ failover
BGP: local-pref (ขาออก) · prepend / more specific (ขาเข้า) · ระวัง asymmetric · จำกัดจำนวน route → summarize
Hybrid DNS: Resolver inbound/outbound + conditional forwarder · privatelink zones
IPAM: on-prem / AWS / Azure / GCP แยก supernet ไม่ชน
Multi-cloud: colo/cloud exchange (Equinix/Megaport) · VPN · Aviatrix/Alkira · IaC/policy เดียว
```

---

## 12. แบบทดสอบ 10 ข้อ

1. Hybrid cloud *(การใช้ on-premises ร่วมกับ cloud)* กับ multi-cloud ต่างกันอย่างไร
2. เปรียบเทียบ Site-to-Site VPN *(Virtual Private Network: อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)* กับ Direct Connect (4 ด้าน)
3. ทำไม AWS *(ผู้ให้บริการ cloud ของ Amazon)* VPN มี 2 tunnel และควรใช้ routing แบบใด
4. ทำไมต้องตั้ง TCP *(Transmission Control Protocol: protocol ส่งข้อมูลแบบเชื่อถือได้ ครบ เรียงลำดับ)* MSS *(Maximum Segment Size: ขนาดข้อมูลสูงสุดใน TCP segment หนึ่ง)* บน tunnel interface
5. BGP *(Border Gateway Protocol: routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้)* ขึ้นแล้วแต่ instance ใน VPC *(เครือข่ายส่วนตัวเสมือนบน cloud)* ping on-prem ไม่ได้ ตรวจอะไร
6. ต้องการให้ traffic ขาเข้าจาก AWS ใช้ DX เป็นหลักและ VPN เป็นสำรอง ทำได้อย่างไร
7. ผลของการประกาศ route เกินจำนวนที่ AWS กำหนดคืออะไร ป้องกันอย่างไร
8. อธิบายการทำ hybrid DNS *(ระบบแปลงชื่อโดเมนเป็น IP)* ระหว่าง AD on-prem กับ AWS
9. ทำไมการวางแผน IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ข้าม cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)* สำคัญ
10. ทางเลือกในการเชื่อม AWS กับ Azure *(ผู้ให้บริการ cloud ของ Microsoft)* มีอะไรบ้าง

<details><summary><b>เฉลย</b></summary>

1. Hybrid = on-prem ทำงานร่วมกับ public cloud; multi-cloud = ใช้ cloud หลายเจ้า
2. VPN ผ่านอินเทอร์เน็ต ติดตั้งเร็ว ราคาต่ำ bandwidth/latency ไม่แน่นอน เข้ารหัส; DX เป็นวงจรส่วนตัว เสถียร bandwidth *(ความจุสูงสุดของลิงก์ที่ส่งข้อมูลได้ต่อวินาที)* สูง ติดตั้งนาน ราคาสูงกว่า ไม่เข้ารหัสโดยค่าเริ่มต้น
3. Endpoint อยู่คนละ AZ *(ศูนย์ข้อมูลแยกกันภายในภูมิภาคเดียวของ cloud)* เพื่อ redundancy *(การมีอุปกรณ์/เส้นทางสำรองเผื่อตัวหลักเสีย)* — ใช้ BGP (dynamic) ให้ failover *(การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย)* อัตโนมัติ
4. Overhead ของ IPsec *(ชุด protocol เข้ารหัสระดับ IP ใช้ทำ VPN)* ทำให้ packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* ใหญ่เกิน MTU *(Maximum Transmission Unit: ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์)* — ปรับ MSS ให้ TCP ส่ง segment ที่พอดี ป้องกันแอปค้าง
5. On-prem ประกาศ prefix จริงไหม, route propagation ใน VPC route table (หรือ TGW *(router กลางเชื่อมหลาย VPC และ on-premises บน AWS)* route table), SG/NACL, firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* on-prem, route กลับ
6. AWS ชอบ DX อยู่แล้วเมื่อ prefix เท่ากัน; เสริมด้วย AS-path prepend *(เพิ่ม AS ซ้ำใน BGP ให้เส้นทางดูไกลขึ้น)* บน VPN หรือประกาศ prefix ที่เจาะจงกว่าบน DX (และ local pref ฝั่งเราสำหรับขาออก)
7. BGP session อาจถูกปิด/ล่ม — summarize prefix ก่อนประกาศ และใช้ prefix-list/maximum-prefix
8. On-prem DNS ตั้ง conditional forwarder ของโดเมน cloud ไปยัง Route 53 Resolver *(DNS server ที่ไล่ถามแทนเครื่องผู้ใช้)* inbound endpoint; ใน VPC ใช้ outbound endpoint + forwarding rule สำหรับ corp.local ไปยัง DNS ของ AD (และเปิด port 53)
9. IP ที่ชนกันทำให้ route ไม่ได้หลังเชื่อมต่อ และแก้ภายหลังยากมาก — ต้อง summarize ได้เพื่อลดจำนวน route
10. ผ่าน on-prem/colocation, cloud exchange (Equinix Fabric/Megaport), IPsec VPN ระหว่าง cloud, multi-cloud network platform (Aviatrix/Alkira), cross-cloud interconnect
</details>

---

➡️ ต่อไป: **Level 80 — Service Mesh, eBPF & Cloud-Native Networking**
