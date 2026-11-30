# บทเรียน Level 31 — การทำงานของ Switch & MAC Address Table (ฉบับละเอียด)

> อ่านจบแล้วจะ: อธิบาย Learning / Forwarding / Flooding / Filtering ได้ · อ่าน MAC address table · หาตำแหน่งเครื่องจาก MAC/IP · เข้าใจ MAC aging, MAC flapping, CAM overflow · อ่าน interface counter หาปัญหาชั้น L1/L2

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **Switch** | — | อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2) |
| **MAC address table** | — | ตารางใน switch จับคู่ MAC กับพอร์ต |
| **MAC** | Media Access Control address | หมายเลขประจำการ์ดเครือข่าย 48 บิต |
| **Frame** | — | หน่วยข้อมูลที่ Layer 2 (มี MAC address) |
| **VLAN** | Virtual LAN | การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน |
| **Unicast** | — | การส่งจากหนึ่งเครื่องไปหนึ่งเครื่อง |
| **Broadcast** | — | การส่งถึงทุกเครื่องในวงเดียวกัน |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน |
| **DHCP** | Dynamic Host Configuration Protocol | แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ |
| **Multicast** | — | การส่งถึงกลุ่มเครื่องที่สมัครรับเท่านั้น |
| **IGMP** | Internet Group Management Protocol | protocol ที่เครื่องใช้สมัครรับ multicast |
| **Port security** | — | จำกัด MAC ที่อนุญาตให้ต่อพอร์ต |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **L2** | Layer 2 (Data Link) | ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address |
| **STP** | Spanning Tree Protocol | protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2 |
| **Broadcast storm** | — | broadcast วนไม่หยุดจน network ล่ม (มักเกิดจาก loop) |
| **NIC** | Network Interface Card | การ์ดเครือข่ายของเครื่อง |
| **EtherChannel** | — | การรวมหลายลิงก์เป็นลิงก์เดียว |
| **VM** | Virtual Machine | เครื่องเสมือนที่รันบน hypervisor |
| **Wi-Fi** | — | เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11 |
| **Roaming** | — | การย้ายการเชื่อมต่อจาก AP หนึ่งไปอีกตัวขณะเคลื่อนที่ |
| **AP** | Access Point | อุปกรณ์ปล่อยสัญญาณ Wi-Fi ให้เครื่องเชื่อมต่อ |
| **Hub** | — | อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต |
| **Router** | — | อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง |
| **FCS** | Frame Check Sequence | ค่าท้าย frame สำหรับตรวจว่าข้อมูลเสียหายไหม |
| **Latency** | — | เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง |
| **CRC** | Cyclic Redundancy Check | การตรวจความเสียหายของ frame |
| **MTU** | Maximum Transmission Unit | ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์ |
| **Microburst** | — | traffic พุ่งสั้น ๆ ระดับมิลลิวินาทีจน buffer ล้น |
| **PoE** | Power over Ethernet | จ่ายไฟผ่านสาย LAN ให้ AP/กล้อง/โทรศัพท์ |
| **Uplink** | — | ลิงก์จาก switch ขึ้นไปยัง switch ชั้นบน |
| **Gateway** | — | อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น |
| **Access port** | — | พอร์ต switch ที่อยู่ใน VLAN เดียว (ต่อเครื่องผู้ใช้) |

<!-- glossary:end -->

---

## 1. Switch ทำงานอย่างไร (4 พฤติกรรม)

Switch ตัดสินใจจาก **MAC *(Media Access Control address: หมายเลขประจำการ์ดเครือข่าย 48 บิต)* address** และจำไว้ใน **MAC Address Table** (หรือ CAM table — Content Addressable Memory ที่ค้นหาได้เร็วมากในฮาร์ดแวร์)

### ① Learning — เรียนรู้จาก **Source MAC**
ทุก frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))* ที่เข้ามา switch จด "MAC ต้นทางนี้อยู่หลังพอร์ตนี้ ใน VLAN *(Virtual LAN: การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* นี้"

### ② Forwarding — ส่งต่อตาม **Destination MAC**
ถ้ารู้จัก MAC ปลายทาง → ส่งออก **เฉพาะพอร์ตนั้น**

### ③ Flooding — ไม่รู้จักก็ส่งทุกพอร์ต
ส่งออกทุกพอร์ตใน VLAN เดียวกัน (ยกเว้นพอร์ตที่รับเข้ามา) เมื่อ
- **Unknown unicast** *(การส่งจากหนึ่งเครื่องไปหนึ่งเครื่อง)* — ยังไม่เคยเห็น MAC ปลายทาง
- **Broadcast** *(การส่งถึงทุกเครื่องในวงเดียวกัน)* — FF:FF:FF:FF:FF:FF (เช่น ARP *(Address Resolution Protocol: หา MAC address จาก IP ในวงเดียวกัน)* request, DHCP *(Dynamic Host Configuration Protocol: แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ)* Discover)
- **Multicast** *(การส่งถึงกลุ่มเครื่องที่สมัครรับเท่านั้น)* — (ถ้าไม่ได้เปิด IGMP *(Internet Group Management Protocol: protocol ที่เครื่องใช้สมัครรับ multicast)* snooping)

### ④ Filtering — ไม่ส่งกลับพอร์ตเดิม
ถ้า MAC ปลายทางอยู่พอร์ตเดียวกับที่รับเข้ามา → ทิ้ง (ไม่ต้องส่ง)

### ตัวอย่างทีละขั้น
```
 [PC-A aa:aa]─Gi1─┐                 ┌─Gi3─[PC-C cc:cc]
                  [     SWITCH     ]
 [PC-B bb:bb]─Gi2─┘                 └─Gi4─[PC-D dd:dd]

 เริ่มต้น: ตาราง MAC ว่าง

 1) PC-A → PC-C (ARP request, broadcast)
    Learn: aa:aa = Gi1 · Flood ออก Gi2, Gi3, Gi4
 2) PC-C ตอบ PC-A (unicast)
    Learn: cc:cc = Gi3 · Forward ออก Gi1 อย่างเดียว (รู้จัก aa:aa แล้ว)
 3) PC-A → PC-C (ข้อมูลจริง)
    Forward ออก Gi3 อย่างเดียว · PC-B, PC-D ไม่เห็นข้อมูลนี้

 ตาราง MAC:
 VLAN  MAC     Type     Port
  1    aa:aa   DYNAMIC  Gi1
  1    cc:cc   DYNAMIC  Gi3
```

---

## 2. MAC Address Table

```
Switch# show mac address-table
          Mac Address Table
-------------------------------------------
Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    0050.56a1.1111    DYNAMIC     Gi1/0/5
  10    0050.56a1.2222    DYNAMIC     Gi1/0/6
  20    0011.2233.4455    STATIC      Gi1/0/10
  10    aabb.cc00.0100    DYNAMIC     Gi1/0/48     ← หลายเครื่องอยู่หลังพอร์ต uplink
  10    aabb.cc00.0200    DYNAMIC     Gi1/0/48

show mac address-table dynamic
show mac address-table address 0050.56a1.1111
show mac address-table interface Gi1/0/5
show mac address-table vlan 10
show mac address-table count
clear mac address-table dynamic [interface Gi1/0/5]
```
- **ตารางแยกตาม VLAN** *(การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* — MAC *(หมายเลขประจำการ์ดเครือข่าย 48 บิต)* เดียวกันใน VLAN ต่างกันนับเป็นคนละรายการ
- **พอร์ต uplink/trunk** มักมี MAC จำนวนมาก (เครื่องทั้งหมดที่อยู่หลัง switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* อีกตัว)
- **Type:** DYNAMIC (เรียนรู้เอง), STATIC (ตั้งเอง), หรือ sticky/secure (port security)

### MAC Aging
- รายการ dynamic จะหมดอายุถ้าไม่เห็น frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))* จาก MAC นั้นนานเกิน **300 วินาที** (ค่าเริ่มต้นส่วนใหญ่)
- ช่วยให้ตารางทันสมัยเมื่อเครื่องย้ายพอร์ตหรือปิดเครื่อง
```
show mac address-table aging-time
mac address-table aging-time 600
```

---

## 3. งานจริง: หาว่าเครื่องเสียบอยู่พอร์ตไหน

**โจทย์:** รู้ IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* 10.0.10.55 อยากรู้ว่าเสียบอยู่ switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* ไหน พอร์ตไหน

```
 1) ที่ L3 switch/router (gateway ของ VLAN) หา MAC จาก IP
    show ip arp 10.0.10.55          → 0050.56a1.1111  Vlan10
 2) หา MAC ใน MAC table
    show mac address-table address 0050.56a1.1111
    → Gi1/0/48 (เป็น uplink — เครื่องอยู่หลัง switch อีกตัว)
 3) ดูว่า Gi1/0/48 ต่อไป switch ไหน
    show cdp neighbors Gi1/0/48     → ACCESS-SW-3F (Gi1/0/52)
 4) เข้า ACCESS-SW-3F แล้วหา MAC อีกครั้ง
    show mac address-table address 0050.56a1.1111  → Gi1/0/17  ✅ พบพอร์ตปลายทาง
 5) ดูข้อมูลพอร์ต: show interfaces Gi1/0/17 status / description
```
งานนี้ทำซ้ำบ่อยมาก จึงนิยมเขียนสคริปต์อัตโนมัติ (Python/Netmiko — Tier 9) หรือใช้ระบบ NMS/NetBox

---

## 4. ปัญหาที่เกี่ยวกับ MAC Table

### MAC Flapping
```
%SW_MATM-4-MACFLAP_NOTIF: Host 0050.56a1.1111 in vlan 10 is flapping between port Gi1/0/1 and port Gi1/0/2
```
MAC เดียวกันถูกเห็นสลับไปมาระหว่าง 2 พอร์ต — สาเหตุที่เป็นไปได้
- **L2 *(Layer 2 (Data Link): ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address)* loop** (สำคัญที่สุด — STP *(Spanning Tree Protocol: protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2)* ไม่ทำงาน/มีคนต่อสายวน) → broadcast storm *(broadcast วนไม่หยุดจน network ล่ม (มักเกิดจาก loop))*
- **NIC *(Network Interface Card: การ์ดเครือข่ายของเครื่อง)* teaming/bonding ตั้งผิด mode** (server ส่งออกทั้งสอง NIC ด้วย MAC เดียวโดยที่ switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* ไม่ได้ทำ port-channel *(การรวมหลายลิงก์เป็นลิงก์เดียว)*)
- VM *(Virtual Machine: เครื่องเสมือนที่รันบน hypervisor)* ย้าย host (ปกติถ้าเกิดครั้งเดียว)
- Wi-Fi *(เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11)* client roaming *(การย้ายการเชื่อมต่อจาก AP หนึ่งไปอีกตัวขณะเคลื่อนที่)* ระหว่าง AP (ปกติ)

### CAM Table Overflow (MAC Flooding Attack)
- ผู้โจมตีส่ง frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))* ด้วย **MAC ต้นทางปลอมหลายแสนตัว** จนตารางเต็ม
- switch ไม่สามารถเรียนรู้ MAC ใหม่ → **flood ทุก frame** → ทำงานเหมือน hub *(อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต)* → ผู้โจมตีดักข้อมูลได้
- ป้องกันด้วย **Port Security** *(จำกัด MAC ที่อนุญาตให้ต่อพอร์ต)* จำกัดจำนวน MAC ต่อพอร์ต (Level 38)

### Unknown Unicast Flooding
- เกิดเมื่อ ARP *(หา MAC address จาก IP ในวงเดียวกัน)* cache ของ router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* ยาวกว่า MAC aging ของ switch (เช่น 4 ชม. vs 5 นาที) แล้วมี traffic ทางเดียวไปยังเครื่องที่เงียบ → switch ลืม MAC แต่ router ยังส่งมา → flood
- แก้ด้วยการปรับ timer ให้สอดคล้องกัน

---

## 5. วิธีส่งต่อ: Store-and-Forward vs Cut-Through

| | Store-and-Forward | Cut-Through |
|---|---|---|
| หลักการ | รับ frame **ครบทั้ง frame** ตรวจ FCS แล้วจึงส่ง | อ่าน **MAC ปลายทาง** แล้วเริ่มส่งทันที |
| ข้อดี | ไม่ส่ง frame เสียต่อ, รองรับต่างความเร็วได้ | **latency ต่ำมาก** |
| ข้อเสีย | latency สูงกว่าเล็กน้อย | อาจส่งต่อ frame ที่เสีย |
| ใช้ที่ | switch องค์กรทั่วไป | Data center, การเงิน/HFT |

---

## 6. อ่าน Interface Counter — หาปัญหาชั้น L1/L2

```
Switch# show interfaces Gi1/0/17
GigabitEthernet1/0/17 is up, line protocol is up (connected)
  Full-duplex, 1000Mb/s, media type is 10/100/1000BaseTX
  5 minute input rate 2500000 bits/sec, 300 packets/sec
     123 input errors, 120 CRC, 0 frame, 0 overrun, 0 ignored
     0 output errors, 0 collisions, 2 interface resets
     0 late collision, 0 deferred
     5000 output drops (Total output drops)
```

| Counter | ความหมาย | สาเหตุที่เป็นไปได้ |
|---|---|---|
| **CRC / input errors** | frame เสียระหว่างทาง | สาย/หัว/พอร์ต/SFP เสีย, สัญญาณรบกวน, duplex mismatch |
| **late collision** | ชนหลังส่งไปแล้ว 64 ไบต์ | **duplex mismatch**, สายยาวเกิน |
| **runts / giants** | frame เล็ก/ใหญ่ผิดมาตรฐาน | collision, MTU ไม่ตรง |
| **output drops** | ส่งออกไม่ทัน buffer เต็ม | **congestion**, microburst, พอร์ตปลายทางช้ากว่า |
| **interface resets** | พอร์ตรีเซ็ต | link flap, keepalive, PoE |
| speed/duplex ผิด | 100/half แทน 1000/full | สายคู่เสีย, ตั้งค่าตายตัวไม่ตรงกัน |

```
show interfaces counters errors        ! ดู error ทุกพอร์ตในตารางเดียว
show interfaces status                 ! สถานะ, VLAN, duplex, speed ทุกพอร์ต
show interfaces status err-disabled
clear counters Gi1/0/17                ! ล้างแล้วดูว่าเพิ่มขึ้นใหม่หรือไม่ (ค่าสะสมเก่าอาจทำให้เข้าใจผิด)
```
> 💡 **เทคนิค:** counter เป็นค่าสะสมตั้งแต่บูต/ล้างครั้งล่าสุด ให้ `clear counters` แล้วดูซ้ำหลังผ่านไปสักพัก เพื่อรู้ว่าปัญหายังเกิดอยู่หรือไม่

---

## 7. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| Switch เรียนรู้จาก MAC ปลายทาง | เรียนรู้จาก **MAC ต้นทาง** |
| Switch ส่ง broadcast เฉพาะคนที่ต้องการ | broadcast flood ทุกพอร์ตใน VLAN |
| MAC flapping เป็นปัญหาเสมอ | เกิดครั้งเดียวจาก VM/Wi-Fi roaming เป็นปกติ แต่ถี่ ๆ อาจเป็น loop |
| พอร์ต uplink ควรมี MAC เดียว | uplink มี MAC ของทุกเครื่องที่อยู่หลังมัน |

---

## 8. Cheat Sheet

```
Learn (src MAC) · Forward (dst MAC รู้จัก) · Flood (unknown/broadcast/multicast) · Filter
ตาราง MAC แยกตาม VLAN · aging 300 วินาที
show mac address-table [address X | interface Y | vlan Z | count]
หาเครื่อง: show ip arp IP → show mac address-table address MAC → cdp neighbors → ทำซ้ำ
MAC flapping = loop / teaming ผิด · CAM overflow → port security
Store-and-forward (ตรวจ FCS) vs Cut-through (latency ต่ำ)
CRC = สาย/สัญญาณ · late collision = duplex mismatch · output drops = congestion
show interfaces counters errors · clear counters แล้วดูซ้ำ
```

---

## 9. แบบทดสอบ 10 ข้อ

1. Switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* เรียนรู้ MAC *(หมายเลขประจำการ์ดเครือข่าย 48 บิต)* จาก field ใดของ frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))*
2. Frame ประเภทใดบ้างที่ switch จะ flood
3. ตารางด้านบน พอร์ต Gi1/0/48 มีหลาย MAC หมายความว่าอะไร
4. MAC aging time ค่าเริ่มต้นเท่าไร มีไว้ทำไม
5. อธิบายขั้นตอนหาพอร์ตที่เครื่อง IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* 10.0.10.55 เสียบอยู่
6. Log "MAC flapping between Gi1/0/1 and Gi1/0/2" สาเหตุที่เป็นไปได้ 2 ข้อ
7. CAM table *(ตารางใน switch จับคู่ MAC กับพอร์ต)* overflow attack ทำให้เกิดอะไร ป้องกันอย่างไร
8. Store-and-forward ต่างจาก cut-through อย่างไร
9. พอร์ตมี late collision และ CRC *(Cyclic Redundancy Check: การตรวจความเสียหายของ frame)* เพิ่มขึ้น สงสัยอะไร
10. output drops สูงบนพอร์ตที่ต่อ server บ่งบอกอะไร

<details><summary><b>เฉลย</b></summary>

1. Source MAC
2. Unknown unicast *(การส่งจากหนึ่งเครื่องไปหนึ่งเครื่อง)*, broadcast *(การส่งถึงทุกเครื่องในวงเดียวกัน)*, multicast (ที่ไม่ได้ทำ IGMP *(protocol ที่เครื่องใช้สมัครรับ multicast)* snooping)
3. เป็นพอร์ต uplink/trunk ที่มีเครื่องหลายเครื่องอยู่หลัง (switch อีกตัว)
4. 300 วินาที — ลบรายการที่ไม่ใช้งานให้ตารางทันสมัยเมื่อเครื่องย้าย/ปิด
5. `show ip arp 10.0.10.55` ที่ gateway *(อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น)* → ได้ MAC → `show mac address-table address <MAC>` → ถ้าเป็น uplink *(ลิงก์จาก switch ขึ้นไปยัง switch ชั้นบน)* ใช้ CDP/LLDP หา switch ถัดไป → ทำซ้ำจนเจอ access port *(พอร์ต switch ที่อยู่ใน VLAN เดียว (ต่อเครื่องผู้ใช้))*
6. L2 *(ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address)* loop และ NIC *(การ์ดเครือข่ายของเครื่อง)* teaming/bonding ตั้งผิด (หรือ VM *(เครื่องเสมือนที่รันบน hypervisor)* ย้าย host)
7. ตาราง MAC เต็ม switch flood ทุก frame เหมือน hub *(อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต)* ผู้โจมตีดักข้อมูลได้ — ป้องกันด้วย port security *(จำกัด MAC ที่อนุญาตให้ต่อพอร์ต)* จำกัดจำนวน MAC
8. Store-and-forward รับครบและตรวจ FCS *(Frame Check Sequence: ค่าท้าย frame สำหรับตรวจว่าข้อมูลเสียหายไหม)* ก่อนส่ง; cut-through ส่งทันทีที่อ่าน MAC ปลายทาง (latency *(เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง)* ต่ำแต่อาจส่ง frame เสีย)
9. Duplex mismatch (หรือสายยาวเกิน/เสีย)
10. ส่งออกไม่ทัน — congestion/microburst หรือพอร์ตปลายทางรับไม่ทัน
</details>

---

➡️ ต่อไป: **Level 32 — VLAN**
