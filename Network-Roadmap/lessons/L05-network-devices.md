# บทเรียน Level 5 — อุปกรณ์เครือข่าย (ฉบับละเอียด)

> อ่านจบแล้วจะ: รู้หน้าที่ของ Hub, Switch, Router, L3 Switch, AP, WLC, Firewall, Load Balancer, Modem/ONT · เข้าใจ Collision domain vs Broadcast domain · วางอุปกรณ์ตามโครงสร้าง Core–Distribution–Access ได้

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **Hub** | — | อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต |
| **Switch** | — | อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2) |
| **Router** | — | อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง |
| **L3** | Layer 3 (Network) | ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing) |
| **AP** | Access Point | อุปกรณ์ปล่อยสัญญาณ Wi-Fi ให้เครื่องเชื่อมต่อ |
| **WLC** | Wireless LAN Controller | ตัวควบคุมจัดการ AP จำนวนมากจากศูนย์กลาง |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย |
| **Load Balancer** | — | อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว |
| **Collision domain** | — | บริเวณที่สัญญาณชนกันได้ |
| **Broadcast domain** | — | บริเวณที่ broadcast ไปถึง (ปกติเท่ากับ VLAN) |
| **L1** | Layer 1 (Physical) | ชั้นสายสัญญาณ แสง คลื่นวิทยุ |
| **L2** | Layer 2 (Data Link) | ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address |
| **MAC** | Media Access Control address | หมายเลขประจำการ์ดเครือข่าย 48 บิต |
| **Frame** | — | หน่วยข้อมูลที่ Layer 2 (มี MAC address) |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **VLAN** | Virtual LAN | การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน |
| **L7** | Layer 7 (Application) | ชั้นแอปพลิเคชัน เช่น HTTP, DNS |
| **L4** | Layer 4 (Transport) | ชั้นที่ใช้ port และ TCP/UDP ส่งข้อมูลระหว่างแอป |
| **Half duplex** | — | ส่งหรือรับได้ทีละทาง |
| **LAN** | Local Area Network | เครือข่ายในพื้นที่จำกัด เช่น ในบ้านหรืออาคาร |
| **Broadcast** | — | การส่งถึงทุกเครื่องในวงเดียวกัน |
| **Full duplex** | — | ส่งและรับได้พร้อมกัน |
| **STP** | Spanning Tree Protocol | protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2 |
| **QoS** | Quality of Service | การจัดลำดับความสำคัญของ traffic |
| **Port security** | — | จำกัด MAC ที่อนุญาตให้ต่อพอร์ต |
| **SNMP** | Simple Network Management Protocol | protocol สำหรับ monitor/อ่านข้อมูลอุปกรณ์ |
| **PoE** | Power over Ethernet | จ่ายไฟผ่านสาย LAN ให้ AP/กล้อง/โทรศัพท์ |
| **Subnet** | — | วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่ |
| **Routing table** | — | ตารางเส้นทางที่ router ใช้ตัดสินใจส่งต่อ |
| **NAT** | Network Address Translation | แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน) |
| **DHCP** | Dynamic Host Configuration Protocol | แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ |
| **ACL** | Access Control List | รายการกฎอนุญาต/ปฏิเสธ traffic |
| **Wi-Fi** | — | เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11 |
| **Modem** | — | อุปกรณ์แปลงสัญญาณระหว่างสายผู้ให้บริการกับเครือข่ายภายใน |
| **Gateway** | — | อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น |
| **Cloud** | — | บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้ |
| **SSID** | Service Set Identifier | ชื่อเครือข่าย Wi-Fi |
| **Roaming** | — | การย้ายการเชื่อมต่อจาก AP หนึ่งไปอีกตัวขณะเคลื่อนที่ |
| **NGFW** | Next-Generation Firewall | firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter |
| **Stateful** | — | firewall ที่จำสถานะการเชื่อมต่อ ขากลับผ่านอัตโนมัติ |
| **IPS** | Intrusion Prevention System | ระบบป้องกันการบุกรุก (ตรวจและบล็อก) |
| **URL** | Uniform Resource Locator | ที่อยู่ของหน้าเว็บ/ทรัพยากร |
| **SSL** | Secure Sockets Layer | ชื่อเดิมของ TLS (รุ่นเก่า เลิกใช้แล้ว) |
| **DMZ** | Demilitarized Zone | โซนกลางสำหรับ server ที่เปิดให้ภายนอกเข้าถึง |
| **ONT** | Optical Network Terminal | อุปกรณ์ปลายทางไฟเบอร์ของผู้ให้บริการ |
| **Proxy** | — | ตัวกลางที่รับ-ส่ง request แทนอีกฝ่าย |
| **WAN** | Wide Area Network | เครือข่ายระยะไกล เชื่อมหลายพื้นที่/สาขาผ่านผู้ให้บริการ |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน |
| **Uplink** | — | ลิงก์จาก switch ขึ้นไปยัง switch ชั้นบน |

<!-- glossary:end -->

---

## 1. ภาพรวม: อุปกรณ์แต่ละตัวทำงานที่ชั้นไหน

| อุปกรณ์ | Layer | ตัดสินใจจาก | หน้าที่หลัก |
|---|---|---|---|
| Repeater / Hub | L1 | ไม่ดูอะไรเลย | ทวนสัญญาณ / กระจายออกทุกพอร์ต |
| Bridge / **Switch** | L2 | **MAC address** | ส่ง frame ไปพอร์ตที่ถูกต้องในเครือข่ายเดียวกัน |
| **Router** | L3 | **IP address** | ส่ง packet ข้ามเครือข่าย, เลือกเส้นทาง |
| **L3 Switch** | L2 + L3 | MAC + IP | switch ที่ route ระหว่าง VLAN ได้ด้วยความเร็วสูง |
| Access Point | L1–L2 | MAC | เชื่อมอุปกรณ์ไร้สายเข้ากับเครือข่ายสาย |
| **Firewall** | L3–L7 | IP, port, แอป, ผู้ใช้ | อนุญาต/ปฏิเสธการเชื่อมต่อตามนโยบาย |
| Load Balancer | L4–L7 | IP/port หรือ URL/header | กระจายผู้ใช้ไปหลาย server |

---

## 2. Hub (ฮับ) — อุปกรณ์รุ่นเก่า

```
         PC1 ส่งถึง PC3
  [PC1] ──►[  HUB  ]──► PC2 (ได้รับด้วย)
              │ └────► PC3 (ปลายทางจริง)
              └──────► PC4 (ได้รับด้วย)
```
- รับสัญญาณเข้ามาแล้ว **ทวนออกทุกพอร์ต** ไม่รู้จัก MAC *(Media Access Control address: หมายเลขประจำการ์ดเครือข่าย 48 บิต)*
- ทุกพอร์ตใช้สื่อกลางร่วมกันเหมือนสายเส้นเดียว จึงส่งได้ทีละเครื่อง (half-duplex) และ **ชนกัน (collision)** บ่อย
- ทุกเครื่องเห็นข้อมูลของทุกคน จึงไม่ปลอดภัย
- 📍 ปัจจุบันเลิกใช้แล้ว ใช้ switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* แทนทั้งหมด

## 3. Switch (สวิตช์) — หัวใจของ LAN

```
 MAC Address Table
 ┌──────────────┬──────┐
 │ MAC          │ Port │
 │ AA:..:01     │  1   │
 │ AA:..:03     │  3   │
 └──────────────┴──────┘
  [PC1]─1─[ SWITCH ]─3─[PC3]     PC1 ส่งถึง PC3 → ส่งออกพอร์ต 3 พอร์ตเดียว
          2│     │4
         [PC2] [PC4]              PC2, PC4 ไม่ได้รับ
```

- **เรียนรู้ (Learn):** จำว่า MAC *(หมายเลขประจำการ์ดเครือข่าย 48 บิต)* ต้นทางอยู่พอร์ตไหน เก็บในตาราง MAC
- **ส่งต่อ (Forward):** ถ้ารู้จัก MAC ปลายทาง ส่งออกเฉพาะพอร์ตนั้น
- **กระจาย (Flood):** ถ้ายังไม่รู้จักปลายทาง หรือเป็น broadcast *(การส่งถึงทุกเครื่องในวงเดียวกัน)* ส่งออกทุกพอร์ต (ใน VLAN *(Virtual LAN: การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* เดียวกัน)
- **Full-duplex *(ส่งและรับได้พร้อมกัน)*:** ส่งและรับพร้อมกันได้ ไม่มีการชน
- **Managed vs Unmanaged:**
  - *Unmanaged:* เสียบแล้วใช้ได้เลย ตั้งค่าไม่ได้ (บ้าน/ร้านเล็ก)
  - *Managed:* ตั้ง VLAN, STP *(Spanning Tree Protocol: protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2)*, QoS *(Quality of Service: การจัดลำดับความสำคัญของ traffic)*, port security *(จำกัด MAC ที่อนุญาตให้ต่อพอร์ต)*, ดูสถิติ, SNMP *(Simple Network Management Protocol: protocol สำหรับ monitor/อ่านข้อมูลอุปกรณ์)* ได้ (องค์กรใช้แบบนี้)
- **PoE *(Power over Ethernet: จ่ายไฟผ่านสาย LAN ให้ AP/กล้อง/โทรศัพท์)* switch:** จ่ายไฟให้ AP/กล้อง/IP phone ได้
- **Stackable:** ต่อหลายตัวรวมเป็นตัวเดียวในการจัดการ

## 4. Router (เราเตอร์) — เชื่อมระหว่างเครือข่าย

```
  LAN 192.168.1.0/24          LAN 10.0.0.0/24            อินเทอร์เน็ต
  [PCs]──[Switch]──(G0/1)[ ROUTER ](G0/2)──[Switch]──[Servers]
                                  │(G0/0)
                                  └────────── ISP
```
- แต่ละขา (interface) อยู่ในเครือข่าย (subnet) ต่างกัน
- ดู **IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ปลายทาง** แล้วเปิด **routing table** *(ตารางเส้นทางที่ router ใช้ตัดสินใจส่งต่อ)* หาว่าต้องส่งออกขาไหนและส่งต่อให้ใคร
- **ไม่ส่ง broadcast *(การส่งถึงทุกเครื่องในวงเดียวกัน)* ข้ามเครือข่าย** จึงเป็นตัวแบ่ง broadcast domain *(บริเวณที่ broadcast ไปถึง (ปกติเท่ากับ VLAN))*
- งานอื่นที่มักทำ: NAT *(Network Address Translation: แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน))*, DHCP *(Dynamic Host Configuration Protocol: แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ)*, VPN *(Virtual Private Network: อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)*, ACL *(Access Control List: รายการกฎอนุญาต/ปฏิเสธ traffic)*, QoS *(การจัดลำดับความสำคัญของ traffic)*
- **Router ในบ้าน** = router + switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* + Wi-Fi *(เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11)* AP *(Access Point: อุปกรณ์ปล่อยสัญญาณ Wi-Fi ให้เครื่องเชื่อมต่อ)* + firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* + DHCP + modem *(อุปกรณ์แปลงสัญญาณระหว่างสายผู้ให้บริการกับเครือข่ายภายใน)* รวมในกล่องเดียว

## 5. L3 Switch (Multilayer Switch)

- เป็น switch ที่ **route ระหว่าง VLAN** *(การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* ได้ด้วยชิป hardware ความเร็วสูง
- ใช้เป็น **Core/Distribution** ขององค์กร (แต่ละ VLAN มี gateway *(อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น)* อยู่บน L3 switch)
- ต่างจาก router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* ตรงที่ปกติมีพอร์ต Ethernet จำนวนมาก แต่ฟีเจอร์ WAN/NAT/VPN น้อยกว่า

## 6. Access Point (AP) และ Wireless LAN Controller (WLC)

- **AP:** แปลงคลื่น Wi-Fi *(เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11)* ↔ Ethernet ให้อุปกรณ์ไร้สายเข้าเครือข่ายได้
- **Autonomous AP:** ตั้งค่าทีละตัว เหมาะกับจำนวนน้อย
- **Controller-based / Cloud-managed:** มี **WLC** หรือ cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)* กลางจัดการ AP นับร้อยตัวพร้อมกัน (ตั้ง SSID *(Service Set Identifier: ชื่อเครือข่าย Wi-Fi)* ครั้งเดียว, ปรับ channel/power อัตโนมัติ, roaming *(การย้ายการเชื่อมต่อจาก AP หนึ่งไปอีกตัวขณะเคลื่อนที่)*)
- **Wi-Fi router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* ในบ้าน ≠ AP องค์กร**: AP องค์กรรองรับผู้ใช้และการจัดการจากศูนย์กลางได้มากกว่ามาก

## 7. Firewall และ NGFW

- **Firewall:** ตรวจทุกการเชื่อมต่อแล้วอนุญาต/ปฏิเสธตาม **นโยบาย (policy)** เช่น "อนุญาตให้ทุกคนออกเว็บ 443, ห้ามเข้าจากอินเทอร์เน็ตยกเว้น web server"
- **Stateful *(firewall ที่จำสถานะการเชื่อมต่อ ขากลับผ่านอัตโนมัติ)*:** จำสถานะการเชื่อมต่อ ให้ข้อมูลตอบกลับผ่านเข้ามาได้อัตโนมัติ
- **NGFW (Next-Generation Firewall):** เพิ่มความสามารถ
  - รู้จัก **แอปพลิเคชัน** (เช่น block Facebook แต่ให้ใช้ LINE ได้)
  - รู้จัก **ผู้ใช้** (นโยบายตามแผนก)
  - **IPS** *(Intrusion Prevention System: ระบบป้องกันการบุกรุก (ตรวจและบล็อก))*, Anti-virus, URL *(Uniform Resource Locator: ที่อยู่ของหน้าเว็บ/ทรัพยากร)* filtering, SSL *(Secure Sockets Layer: ชื่อเดิมของ TLS (รุ่นเก่า เลิกใช้แล้ว))* inspection, Sandbox
- **ตำแหน่ง:** ระหว่างอินเทอร์เน็ตกับเครือข่ายภายใน และระหว่างโซนที่มีความเสี่ยงต่างกัน (เช่น DMZ *(Demilitarized Zone: โซนกลางสำหรับ server ที่เปิดให้ภายนอกเข้าถึง)*, Server zone)
- ยี่ห้อที่พบบ่อยในไทย: Fortinet (FortiGate), Palo Alto, Check Point, Cisco, Sophos

## 8. อุปกรณ์อื่นที่ต้องรู้จัก

| อุปกรณ์ | หน้าที่ |
|---|---|
| **Modem** | แปลงสัญญาณดิจิทัล ↔ สัญญาณบนสายของผู้ให้บริการ (DSL/เคเบิล) |
| **ONT (Optical Network Terminal)** | แปลงไฟเบอร์ FTTH → Ethernet (กล่องเน็ตไฟเบอร์ในบ้าน) |
| **Media Converter** | แปลงสายทองแดง ↔ ไฟเบอร์ |
| **Load Balancer / ADC** | กระจายผู้ใช้ไปหลาย server, ตรวจสุขภาพ server |
| **IDS/IPS** | ตรวจจับ/ป้องกันการโจมตี (มักรวมอยู่ใน NGFW) |
| **Proxy** | เป็นตัวกลางเชื่อมต่อแทนผู้ใช้ กรองเว็บ/cache |
| **WAN Optimizer** | เร่งความเร็วการรับส่งข้อมูลข้ามสาขา |
| **Patch Panel** | แผงรวมปลายสาย LAN ในตู้ rack (ไม่มีวงจร เป็นแค่จุดเชื่อมต่อ) |

---

## 9. Collision Domain vs Broadcast Domain — แนวคิดสำคัญ

### Collision Domain
พื้นที่ที่ **ถ้าสองเครื่องส่งพร้อมกันจะชนกัน**
- **Hub *(อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต)*:** ทุกพอร์ตรวมเป็น 1 collision domain
- **Switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))*:** **แต่ละพอร์ตเป็น 1 collision domain** (และเมื่อ full-duplex *(ส่งและรับได้พร้อมกัน)* ก็ไม่มีการชนเลย)

### Broadcast Domain
พื้นที่ที่ **broadcast (ส่งถึงทุกคน) ไปถึง** เช่น ARP *(Address Resolution Protocol: หา MAC address จาก IP ในวงเดียวกัน)* request, DHCP *(แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ)* Discover
- **Switch (VLAN *(การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* เดียว):** ทุกพอร์ตรวมเป็น 1 broadcast domain
- **VLAN:** แต่ละ VLAN = 1 broadcast domain
- **Router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)*:** **แต่ละ interface = 1 broadcast domain** (router ไม่ส่ง broadcast ต่อ)

```
                   [ ROUTER ]
                   /        \
            [SWITCH A]    [HUB B]
           /  |  |  \      /  |  \
          PC PC PC PC     PC PC PC

  Broadcast domain = 2 (ขาละ 1)
  Collision domain = Switch A: 4 พอร์ต + uplink 1 = 5  · Hub B: 1 (ทั้ง hub รวมกัน)
                     + ลิงก์ hub↔router นับรวมใน domain ของ hub
```

> 💡 **ทำไมต้องสนใจ:** broadcast domain ใหญ่เกินไป (เครื่องหลายพันเครื่องใน VLAN เดียว) ทำให้ทุกเครื่องต้องประมวลผล broadcast จำนวนมาก และปัญหาลามได้กว้าง จึงแบ่งเป็น VLAN/subnet ย่อย ๆ

---

## 10. วางอุปกรณ์ในองค์กร: Hierarchical Design

```
                    [Internet]
                        │
                   [ Firewall ]  (คู่ HA)
                        │
         ┌──── CORE (L3 switch คู่) ────┐       ← เร็วที่สุด ทนทานที่สุด
         │                              │
  [Distribution A]              [Distribution B]  ← รวมแต่ละอาคาร/ชั้น, policy, routing ระหว่าง VLAN
     │       │                     │       │
 [Access] [Access]             [Access] [Access]  ← เสียบผู้ใช้, AP, IP phone (PoE)
   PCs      APs                  PCs     Printers
```

| ชั้น | หน้าที่ | อุปกรณ์ |
|---|---|---|
| **Core** | backbone ความเร็วสูง ส่งเร็วที่สุด ไม่ทำ policy ซับซ้อน | L3 switch ระดับสูง 40/100G (คู่) |
| **Distribution** | รวม access, routing ระหว่าง VLAN, ACL, QoS | L3 switch |
| **Access** | จุดเชื่อมผู้ใช้, PoE, port security, VLAN | L2/L3 switch, AP |

องค์กรขนาดเล็ก–กลางมักรวม Core กับ Distribution เป็นชั้นเดียว เรียกว่า **Collapsed Core**

---

## 11. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| Router กับ Wi-Fi router บ้านเหมือนกัน | กล่องบ้านรวมหลายอุปกรณ์ ในองค์กรแยกกันและแต่ละตัวมีความสามารถสูงกว่ามาก |
| Switch ส่ง broadcast ข้ามไปเครือข่ายอื่นได้ | Switch ส่ง broadcast ทุกพอร์ตใน VLAN เดียวกัน แต่ข้ามเครือข่ายไม่ได้ ต้องผ่าน router |
| Firewall กันได้ทุกอย่าง | กันได้ตามนโยบายและจุดที่ traffic ผ่าน ไม่เห็น traffic ภายใน VLAN เดียวกัน |
| ยิ่งพอร์ตเยอะยิ่งดี | ต้องดู uplink, PoE budget, ฟีเจอร์ และการรองรับในอนาคต |

---

## 12. Cheat Sheet

```
Hub L1 กระจายทุกพอร์ต (เลิกใช้) · Switch L2 ใช้ MAC · Router L3 ใช้ IP
L3 Switch = switch + route ระหว่าง VLAN · AP = Wi-Fi ↔ LAN · WLC = คุม AP จำนวนมาก
Firewall = policy อนุญาต/ปฏิเสธ · NGFW = + แอป + ผู้ใช้ + IPS/URL/SSL
ONT = ไฟเบอร์ → LAN · Load Balancer = กระจายไปหลาย server

Collision domain: Hub = 1 ทั้งตัว · Switch = 1 ต่อพอร์ต
Broadcast domain: Switch/VLAN = 1 ต่อ VLAN · Router = 1 ต่อ interface
Design: Core (เร็ว) → Distribution (policy/routing) → Access (ผู้ใช้/PoE)
```

---

## 13. แบบทดสอบ 10 ข้อ

1. Switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* ใช้ข้อมูลใดในการตัดสินใจส่งต่อ Router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* ใช้ข้อมูลใด
2. Switch ได้รับ frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))* ที่ไม่รู้จัก MAC *(หมายเลขประจำการ์ดเครือข่าย 48 บิต)* ปลายทาง จะทำอย่างไร
3. Switch 24 พอร์ต (VLAN *(การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* เดียว) มีกี่ collision domain *(บริเวณที่สัญญาณชนกันได้)* และกี่ broadcast domain *(บริเวณที่ broadcast ไปถึง (ปกติเท่ากับ VLAN))*
4. Switch เดิมแต่แบ่งเป็น 3 VLAN มีกี่ broadcast domain
5. Router 4 interface มีกี่ broadcast domain
6. L3 *(Layer 3 (Network): ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing))* switch ต่างจาก router อย่างไรในการใช้งานจริง
7. ทำไมองค์กรใช้ WLC *(Wireless LAN Controller: ตัวควบคุมจัดการ AP จำนวนมากจากศูนย์กลาง)* หรือ cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)* management แทนการตั้ง AP *(อุปกรณ์ปล่อยสัญญาณ Wi-Fi ให้เครื่องเชื่อมต่อ)* ทีละตัว
8. NGFW *(Next-Generation Firewall: firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter)* ทำอะไรได้ที่ firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* แบบเก่าทำไม่ได้ (ยกมา 3 อย่าง)
9. ONT *(Optical Network Terminal: อุปกรณ์ปลายทางไฟเบอร์ของผู้ให้บริการ)* คืออะไร
10. อธิบายหน้าที่ของชั้น Core, Distribution, Access

<details><summary><b>เฉลย</b></summary>

1. Switch = MAC address, Router = IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* address
2. Flood ออกทุกพอร์ตใน VLAN เดียวกัน (ยกเว้นพอร์ตที่รับเข้ามา)
3. 24 collision domain, 1 broadcast domain
4. 3
5. 4
6. L3 switch มีพอร์ต Ethernet จำนวนมาก route ระหว่าง VLAN ด้วยความเร็ว hardware ใช้เป็น core/distribution; router มีฟีเจอร์ WAN *(Wide Area Network: เครือข่ายระยะไกล เชื่อมหลายพื้นที่/สาขาผ่านผู้ให้บริการ)*, NAT *(แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน))*, VPN *(อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)* มากกว่า ใช้ที่ขอบเครือข่าย
7. จัดการ AP จำนวนมากจากจุดเดียว ตั้ง SSID *(ชื่อเครือข่าย Wi-Fi)* ครั้งเดียว ปรับคลื่นอัตโนมัติ รองรับ roaming *(การย้ายการเชื่อมต่อจาก AP หนึ่งไปอีกตัวขณะเคลื่อนที่)* และดูสถานะรวม
8. ระบุแอปพลิเคชัน, ระบุผู้ใช้, IPS *(ระบบป้องกันการบุกรุก (ตรวจและบล็อก))*, URL *(ที่อยู่ของหน้าเว็บ/ทรัพยากร)* filtering, anti-virus, SSL *(ชื่อเดิมของ TLS (รุ่นเก่า เลิกใช้แล้ว))* inspection, sandbox
9. Optical Network Terminal — แปลงไฟเบอร์ FTTH จากผู้ให้บริการเป็น Ethernet
10. Core = backbone ความเร็วสูง; Distribution = รวม access, routing ระหว่าง VLAN, policy; Access = จุดเชื่อมต่อผู้ใช้/อุปกรณ์, PoE *(จ่ายไฟผ่านสาย LAN ให้ AP/กล้อง/โทรศัพท์)*, ความปลอดภัยระดับพอร์ต
</details>

---

➡️ ต่อไป: **Level 6 — เลขฐาน 2 / 16 สำหรับงานเน็ตเวิร์ก**
