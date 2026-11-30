# บทเรียน Level 2 — OSI Model 7 Layers (ฉบับละเอียด)

> อ่านจบแล้วจะ: จำ 7 ชั้นได้ · รู้ว่าแต่ละชั้นทำอะไร มี protocol/อุปกรณ์อะไร · เข้าใจ Encapsulation · ใช้ OSI เป็นกรอบในการแก้ปัญหาได้

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **OSI** | Open Systems Interconnection model | แบบจำลอง 7 ชั้นสำหรับอธิบายการสื่อสารในเครือข่าย |
| **Encapsulation** | — | การห่อข้อมูลด้วย header ของแต่ละ layer ก่อนส่ง |
| **Wi-Fi** | — | เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11 |
| **LAN** | Local Area Network | เครือข่ายในพื้นที่จำกัด เช่น ในบ้านหรืออาคาร |
| **L7** | Layer 7 (Application) | ชั้นแอปพลิเคชัน เช่น HTTP, DNS |
| **L4** | Layer 4 (Transport) | ชั้นที่ใช้ port และ TCP/UDP ส่งข้อมูลระหว่างแอป |
| **L3** | Layer 3 (Network) | ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing) |
| **L2** | Layer 2 (Data Link) | ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address |
| **L1** | Layer 1 (Physical) | ชั้นสายสัญญาณ แสง คลื่นวิทยุ |
| **UTP** | Unshielded Twisted Pair | สาย LAN ทองแดงแบบไม่มีชีลด์ |
| **SFP** | Small Form-factor Pluggable | โมดูลเสียบพอร์ตสำหรับสายไฟเบอร์/ทองแดง |
| **Hub** | — | อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต |
| **PDU** | Protocol Data Unit | หน่วยข้อมูลของแต่ละ layer เช่น frame, packet, segment |
| **Hop** | — | การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง |
| **MAC** | Media Access Control address | หมายเลขประจำการ์ดเครือข่าย 48 บิต |
| **Frame** | — | หน่วยข้อมูลที่ Layer 2 (มี MAC address) |
| **Switch** | — | อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2) |
| **VLAN** | Virtual LAN | การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน |
| **802.1Q** | — | มาตรฐานการติด tag VLAN บน trunk |
| **STP** | Spanning Tree Protocol | protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2 |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน |
| **CRC** | Cyclic Redundancy Check | การตรวจความเสียหายของ frame |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **IPv4** | — | IP แบบ 32 บิต เช่น 192.168.1.10 |
| **IPv6** | — | IP แบบ 128 บิต เช่น 2001:db8::1 |
| **ICMP** | Internet Control Message Protocol | protocol แจ้งสถานะ/ข้อผิดพลาด ใช้กับ ping |
| **Router** | — | อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง |
| **OSPF** | Open Shortest Path First | routing protocol แบบ link-state ใช้ในองค์กร |
| **BGP** | Border Gateway Protocol | routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้ |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **Default gateway** | — | ประตูออกนอกวง (มักเป็น IP ของ router) |
| **Port number** | — | หมายเลขระบุแอป/บริการบนเครื่อง เช่น 443 |
| **SSH** | Secure Shell | การเข้าจัดการเครื่องระยะไกลแบบเข้ารหัส |
| **TCP** | Transmission Control Protocol | protocol ส่งข้อมูลแบบเชื่อถือได้ ครบ เรียงลำดับ |
| **UDP** | User Datagram Protocol | protocol ส่งข้อมูลแบบเร็ว ไม่รับประกันการถึง |
| **Segmentation** | — | การแบ่งเครือข่ายเป็นโซนเพื่อจำกัดการเข้าถึง |
| **QUIC** | — | protocol ขนส่งบน UDP ที่ HTTP/3 ใช้ เร็วและเข้ารหัสในตัว |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย |
| **Datagram** | — | หน่วยข้อมูลของ UDP ที่ Layer 4 |
| **SMB** | Server Message Block | protocol แชร์ไฟล์/เครื่องพิมพ์ของ Windows |
| **HTTP** | HyperText Transfer Protocol | protocol ของเว็บ |
| **TLS** | Transport Layer Security | การเข้ารหัสการเชื่อมต่อ (รุ่นใหม่ของ SSL) |
| **JSON** | JavaScript Object Notation | รูปแบบข้อมูลแบบมีโครงสร้างที่ API นิยมใช้ |
| **XML** | Extensible Markup Language | รูปแบบข้อมูลแบบมีแท็ก |
| **Protocol** | — | ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน |
| **DNS** | Domain Name System | ระบบแปลงชื่อโดเมนเป็น IP |
| **DHCP** | Dynamic Host Configuration Protocol | แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ |
| **SNMP** | Simple Network Management Protocol | protocol สำหรับ monitor/อ่านข้อมูลอุปกรณ์ |
| **RDP** | Remote Desktop Protocol | การควบคุมหน้าจอ Windows ระยะไกล |
| **URL** | Uniform Resource Locator | ที่อยู่ของหน้าเว็บ/ทรัพยากร |
| **SMTP** | Simple Mail Transfer Protocol | protocol ส่งอีเมล |
| **Header** | — | ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ |
| **NAT** | Network Address Translation | แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน) |
| **Gateway** | — | อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น |
| **Certificate** | — | ใบรับรองดิจิทัลยืนยันตัวตนของเว็บ/เครื่อง |
| **TCP/IP** | — | ชุด protocol หลักของอินเทอร์เน็ต และแบบจำลอง 4 ชั้น |
| **Load Balancer** | — | อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว |
| **MPLS** | Multiprotocol Label Switching | เทคโนโลยีส่งข้อมูลด้วย label ของผู้ให้บริการ |

<!-- glossary:end -->

---

## 1. OSI Model คืออะไร และทำไมต้องมี

**OSI (Open Systems Interconnection) Model** คือ **กรอบแนวคิด (reference model)** ที่ ISO กำหนดขึ้น เพื่อแบ่งการสื่อสารในเครือข่ายออกเป็น **7 ชั้น (Layers)** แต่ละชั้นมีหน้าที่ชัดเจน และทำงานร่วมกับชั้นที่อยู่ติดกันเท่านั้น

**ทำไมต้องแบ่งเป็นชั้น?**
- **แยกปัญหาใหญ่เป็นปัญหาเล็ก**: คนทำ Wi-Fi *(เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11)* ไม่ต้องรู้ว่าเว็บเขียนอย่างไร คนเขียนเว็บไม่ต้องรู้ว่าสายเป็นทองแดงหรือไฟเบอร์
- **ผู้ผลิตต่างยี่ห้อทำงานร่วมกันได้**: ทุกรายทำตามหน้าที่ของแต่ละชั้นเหมือนกัน
- **เปลี่ยนเทคโนโลยีชั้นหนึ่งได้โดยไม่กระทบชั้นอื่น**: เปลี่ยนจากสาย LAN *(Local Area Network: เครือข่ายในพื้นที่จำกัด เช่น ในบ้านหรืออาคาร)* เป็น Wi-Fi แล้ว browser ยังทำงานเหมือนเดิม
- **เป็นภาษากลางในการทำงาน**: วิศวกรพูดว่า "ปัญหาอยู่ที่ Layer 2" แล้วทุกคนเข้าใจตรงกัน

> 💡 **เปรียบเทียบ:** การส่งจดหมายระหว่างบริษัท
> ผู้บริหารเขียนเนื้อหา (L7) → เลขาแปลภาษาและจัดรูปแบบ (L6) → นัดหมายช่วงเวลาการติดต่อ (L5) → แผนกเอกสารแบ่งเป็นหลายซองและใส่เลขลำดับ (L4) → ใส่ที่อยู่ปลายทาง (L3) → ไปรษณีย์ส่งต่อทีละจุด (L2) → รถ/เครื่องบินขนจริง (L1)

---

## 2. 7 ชั้นของ OSI (จากบนลงล่าง)

```
 ┌───────────────────────┐
 │ 7 Application          │  ← ผู้ใช้/แอปพลิเคชันคุยกับเครือข่าย
 │ 6 Presentation         │  ← รูปแบบข้อมูล, เข้ารหัส, บีบอัด
 │ 5 Session              │  ← เปิด/คุม/ปิดการสนทนา
 │ 4 Transport            │  ← ส่งครบ/ถูกลำดับ, แยกแอปด้วย port
 │ 3 Network              │  ← ที่อยู่ IP, เลือกเส้นทางข้ามเครือข่าย
 │ 2 Data Link            │  ← ส่งในเครือข่ายเดียวกันด้วย MAC
 │ 1 Physical             │  ← สัญญาณไฟฟ้า/แสง/คลื่นบนสื่อกลาง
 └───────────────────────┘
```

**วิธีจำ (บน→ล่าง):** **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing
**วิธีจำ (ล่าง→บน):** **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way

### Layer 1 — Physical (กายภาพ)

- **หน้าที่:** ส่ง **บิต (0/1)** ในรูปสัญญาณ ได้แก่ ไฟฟ้าในสายทองแดง, แสงในไฟเบอร์, คลื่นวิทยุใน Wi-Fi *(เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11)*
- **กำหนดเรื่อง:** ชนิดสาย, หัวต่อ, ระดับแรงดัน, ความถี่, ความเร็ว, ระยะทาง
- **ตัวอย่าง:** สาย UTP *(Unshielded Twisted Pair: สาย LAN ทองแดงแบบไม่มีชีลด์)* Cat6, ไฟเบอร์, หัว RJ45/LC, SFP *(Small Form-factor Pluggable: โมดูลเสียบพอร์ตสำหรับสายไฟเบอร์/ทองแดง)*, Hub *(อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต)*, Repeater, Media converter, คลื่น 2.4/5 GHz
- **PDU *(Protocol Data Unit: หน่วยข้อมูลของแต่ละ layer เช่น frame, packet, segment)*:** **Bits**
- **ปัญหาที่พบ:** สายขาด/หลวม, หัวต่อเสีย, ไฟพอร์ตไม่ติด, สัญญาณ Wi-Fi อ่อน, สายยาวเกิน 100 m

### Layer 2 — Data Link (เชื่อมโยงข้อมูล)

- **หน้าที่:** ส่งข้อมูล **ภายในเครือข่ายเดียวกัน (hop *(การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง)* ต่อ hop)** โดยใช้ **MAC *(Media Access Control address: หมายเลขประจำการ์ดเครือข่าย 48 บิต)* Address**
  - จัดบิตเป็น **Frame** *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))*
  - ตรวจความผิดพลาดด้วย **FCS/CRC** (พบ frame เสียก็ทิ้ง)
  - ควบคุมการเข้าใช้สื่อกลาง (ใครส่งเมื่อไร)
- **ชั้นย่อย:** LLC (ติดต่อกับชั้นบน) และ MAC (ติดต่อกับสื่อกลาง)
- **ตัวอย่าง:** Ethernet (802.3), Wi-Fi (802.11), **Switch** *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))*, Bridge, VLAN (802.1Q), STP *(Spanning Tree Protocol: protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2)*, ARP (ทำงานระหว่าง L2/L3)
- **PDU:** **Frame**
- **ปัญหาที่พบ:** VLAN ผิด, loop ใน switch, MAC flapping, duplex ไม่ตรงกัน, CRC *(Cyclic Redundancy Check: การตรวจความเสียหายของ frame)* error

### Layer 3 — Network (เครือข่าย)

- **หน้าที่:** ส่งข้อมูล **ข้ามเครือข่าย จากต้นทางถึงปลายทาง** ด้วย **IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* Address** และ **เลือกเส้นทาง (Routing)**
- **ตัวอย่าง:** IPv4 *(IP แบบ 32 บิต เช่น 192.168.1.10)*, IPv6 *(IP แบบ 128 บิต เช่น 2001:db8::1)*, ICMP (ping), **Router** *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)*, L3 *(Layer 3 (Network): ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing))* Switch, OSPF *(Open Shortest Path First: routing protocol แบบ link-state ใช้ในองค์กร)*, BGP *(Border Gateway Protocol: routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้)*
- **PDU:** **Packet** *(หน่วยข้อมูลที่ Layer 3 (มี IP address))*
- **ปัญหาที่พบ:** IP/subnet ผิด, ไม่มี default gateway *(ประตูออกนอกวง (มักเป็น IP ของ router))*, ไม่มี route, routing loop

### Layer 4 — Transport (ขนส่ง)

- **หน้าที่:** ส่งข้อมูล **ระหว่างแอปพลิเคชันบน 2 เครื่อง**
  - แยกแอปด้วย **Port number** (เว็บ 443, SSH *(Secure Shell: การเข้าจัดการเครื่องระยะไกลแบบเข้ารหัส)* 22)
  - **TCP** *(Transmission Control Protocol: protocol ส่งข้อมูลแบบเชื่อถือได้ ครบ เรียงลำดับ)*: เชื่อถือได้ ส่งครบ เรียงลำดับ ส่งซ้ำเมื่อหาย ควบคุมความเร็ว
  - **UDP** *(User Datagram Protocol: protocol ส่งข้อมูลแบบเร็ว ไม่รับประกันการถึง)*: เร็ว เบา ไม่รับประกัน
  - แบ่งข้อมูลก้อนใหญ่เป็นชิ้น (segmentation) แล้วประกอบคืน
- **ตัวอย่าง:** TCP, UDP, QUIC (วิ่งบน UDP), Firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* ที่กรองตาม port
- **PDU:** **Segment** (TCP) / **Datagram** (UDP)
- **ปัญหาที่พบ:** port ถูก firewall บล็อก, ไม่มีโปรแกรมรอรับที่ port นั้น, retransmission มาก

### Layer 5 — Session (เซสชัน)

- **หน้าที่:** **เปิด–ดูแล–ปิด** การสนทนาระหว่างสองฝั่ง, จัดการ checkpoint/การกลับมาต่อ
- **ตัวอย่าง:** NetBIOS, RPC, SMB *(Server Message Block: protocol แชร์ไฟล์/เครื่องพิมพ์ของ Windows)* session, การ login ค้างไว้, PPTP, SOCKS
- **ในทางปฏิบัติ:** โปรโตคอลจริงมักรวมหน้าที่ L5–L7 *(Layer 7 (Application): ชั้นแอปพลิเคชัน เช่น HTTP, DNS)* ไว้ในตัวเดียว (เช่น HTTP *(HyperText Transfer Protocol: protocol ของเว็บ)*, TLS *(Transport Layer Security: การเข้ารหัสการเชื่อมต่อ (รุ่นใหม่ของ SSL))*)

### Layer 6 — Presentation (นำเสนอ)

- **หน้าที่:** แปลง **รูปแบบข้อมูล** ให้ทั้งสองฝั่งเข้าใจตรงกัน
  - Encoding (ASCII, UTF-8 ที่รองรับภาษาไทย)
  - **Encryption/Decryption** (TLS/SSL มักถูกจัดไว้ที่ชั้นนี้)
  - Compression, รูปแบบไฟล์ (JPEG, MP4, JSON *(JavaScript Object Notation: รูปแบบข้อมูลแบบมีโครงสร้างที่ API นิยมใช้)*, XML *(Extensible Markup Language: รูปแบบข้อมูลแบบมีแท็ก)*)
- **ปัญหาที่พบ:** ภาษาไทยเป็นตัวต่างดาว (encoding ผิด), certificate/การเข้ารหัสไม่ตรงกัน

### Layer 7 — Application (แอปพลิเคชัน)

- **หน้าที่:** **บริการเครือข่ายที่แอปพลิเคชันเรียกใช้** (ไม่ใช่ตัวโปรแกรม เช่น Chrome แต่เป็น protocol *(ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน)* ที่ Chrome ใช้)
- **ตัวอย่าง:** HTTP/HTTPS, DNS *(Domain Name System: ระบบแปลงชื่อโดเมนเป็น IP)*, SMTP/IMAP (อีเมล), FTP/SFTP, SSH, DHCP *(Dynamic Host Configuration Protocol: แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ)*, SNMP *(Simple Network Management Protocol: protocol สำหรับ monitor/อ่านข้อมูลอุปกรณ์)*, RDP *(Remote Desktop Protocol: การควบคุมหน้าจอ Windows ระยะไกล)*
- **PDU:** **Data**
- **ปัญหาที่พบ:** DNS resolve ไม่ได้, เว็บ error 500, login ไม่ผ่าน, cert หมดอายุ

---

## 3. ตารางสรุปที่ต้องจำ

| Layer | ชื่อ | หน้าที่ (คำเดียว) | PDU | Address | อุปกรณ์/ตัวอย่าง |
|---|---|---|---|---|---|
| 7 | Application | บริการให้แอป | Data | ชื่อ (URL, DNS) | HTTP, DNS, SMTP, SSH |
| 6 | Presentation | รูปแบบ/เข้ารหัส | Data | — | TLS, UTF-8, JPEG |
| 5 | Session | คุมการสนทนา | Data | — | RPC, NetBIOS |
| 4 | Transport | ส่งระหว่างแอป | Segment/Datagram | **Port** | TCP, UDP, firewall |
| 3 | Network | ข้ามเครือข่าย | **Packet** | **IP** | Router, IP, ICMP |
| 2 | Data Link | ภายในเครือข่าย | **Frame** | **MAC** | Switch, Ethernet, Wi-Fi |
| 1 | Physical | สัญญาณ | **Bits** | — | สาย, Hub, SFP |

---

## 4. Encapsulation & De-encapsulation — ข้อมูลถูก "ห่อ" ทีละชั้น

ตอนส่ง ข้อมูลจะเดินจาก L7 *(ชั้นแอปพลิเคชัน เช่น HTTP, DNS)* ลงไป L1 *(Layer 1 (Physical): ชั้นสายสัญญาณ แสง คลื่นวิทยุ)* และ **แต่ละชั้นแปะ header *(ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ)* ของตัวเอง** เหมือนใส่ซองซ้อนกันหลายชั้น

```
 L7-5  [              DATA (เช่น HTTP GET)              ]
 L4    [TCP Hdr: port 51000→443][        DATA          ]           = Segment
 L3    [IP Hdr: 192.168.1.10→142.250.x.x][TCP][  DATA  ]          = Packet
 L2    [Eth Hdr: MAC→MAC][IP][TCP][   DATA   ][FCS]               = Frame
 L1    0101101001011100101010...                                   = Bits
```

ฝั่งรับทำกลับกัน (**De-encapsulation**) คือแกะทีละชั้นจาก L1 ขึ้นไป L7 แต่ละชั้นอ่าน header ของตัวเองแล้วส่งที่เหลือให้ชั้นบน

**อุปกรณ์กลางทางแกะถึงชั้นไหน?**

```
 PC ต้นทาง        Switch         Router          Switch       Server ปลายทาง
 L7 ─────────────────────────────────────────────────────────── L7
 L4 ─────────────────────────────────────────────────────────── L4
 L3 ─────────────────── L3 ──────── L3 ──────────────────────── L3
 L2 ──── L2 ──── L2 ─── L2          L2 ──── L2 ──── L2 ──────── L2
 L1 ──── L1 ──── L1 ─── L1          L1 ──── L1 ──── L1 ──────── L1
```

- **Switch** *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* อ่านถึง L2 (ดู MAC *(หมายเลขประจำการ์ดเครือข่าย 48 บิต)* แล้วส่งต่อ)
- **Router** *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* อ่านถึง L3 (ดู IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* แล้วเลือกเส้นทาง จากนั้น **สร้าง Frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))* L2 ใหม่** สำหรับ hop *(การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง)* ถัดไป ทำให้ MAC เปลี่ยนทุก hop แต่ IP ต้นทาง/ปลายทางคงเดิม เว้นแต่มี NAT *(Network Address Translation: แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน))*)
- **Firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* รุ่นใหม่/Load Balancer L7** อ่านลึกถึง L7

> 🔑 **ประเด็นสำคัญ:** **MAC เปลี่ยนทุก hop · IP คงที่ตลอดทาง** (ยกเว้นผ่าน NAT)

---

## 5. ใช้ OSI ในการแก้ปัญหา (Troubleshooting)

### Bottom-up (ล่างขึ้นบน) — นิยมที่สุดสำหรับมือใหม่

| ขั้น | ตรวจ | คำถาม / คำสั่ง |
|---|---|---|
| L1 | สาย, ไฟพอร์ต, Wi-Fi | ไฟติดไหม? สายเสียบแน่นไหม? สัญญาณกี่ขีด? |
| L2 | ได้เชื่อมต่อ switch/AP, VLAN | `ip link` / ดู MAC table, VLAN ถูกไหม |
| L3 | IP, gateway, route | `ipconfig` / `ip a`, `ping gateway`, `ping 8.8.8.8` |
| L4 | port เปิดไหม, firewall | `Test-NetConnection host -Port 443`, `nc -zv host 443` |
| L7 | DNS, แอป | `nslookup google.com`, เปิดเว็บ, ดู error |

### เทคนิคอื่น
- **Top-down:** เริ่มจากแอป (เหมาะเมื่อสงสัยแอป)
- **Divide & Conquer:** เริ่มที่ **L3 ด้วย ping** ถ้า ping ผ่าน ปัญหาน่าจะอยู่ชั้นบน ถ้าไม่ผ่าน ไล่ลงล่าง (เร็วที่สุดเมื่อมีประสบการณ์)

### ตัวอย่างสถานการณ์

| อาการ | น่าจะเป็น Layer |
|---|---|
| ไฟพอร์ตไม่ติด | L1 |
| ต่อ Wi-Fi ได้ แต่ได้ IP 169.254.x.x | L2/L3 (VLAN/DHCP) |
| ping 8.8.8.8 ได้ แต่เปิด google.com ไม่ได้ | L7 (DNS) |
| ping server ได้ แต่ remote desktop ไม่ได้ | L4 (port 3389 ถูกบล็อก) |
| เปิดเว็บได้แต่ขึ้นเตือน certificate | L6 (TLS/cert) |
| เว็บขึ้น error 500 | L7 (แอปฝั่ง server) |

---

## 6. OSI vs ของจริง

OSI เป็น **โมเดลอ้างอิง** โปรโตคอลจริงบนอินเทอร์เน็ตทำงานตาม **TCP/IP *(ชุด protocol หลักของอินเทอร์เน็ต และแบบจำลอง 4 ชั้น)* Model** (บทถัดไป) ซึ่งรวม L5–L7 *(ชั้นแอปพลิเคชัน เช่น HTTP, DNS)* เป็นชั้นเดียว แต่ในวงการยังพูดเลขชั้นตาม OSI เสมอ เช่น
- "**L2 *(Layer 2 (Data Link): ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address)* switch** *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))*" / "**L3 *(ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing))* switch**"
- "**L4 *(Layer 4 (Transport): ชั้นที่ใช้ port และ TCP/UDP ส่งข้อมูลระหว่างแอป)* load balancer** *(อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว)*" (ดู IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)*+port) vs "**L7 load balancer**" (ดู URL/header)
- "**L7 firewall** *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)*" (รู้จักแอปพลิเคชัน)

บาง protocol *(ข้อตกลง/กติกาที่อุปกรณ์ใช้สื่อสารกัน)* อยู่ "ระหว่างชั้น": ARP (L2/L3), TLS (L4–L6), MPLS (เรียก "Layer 2.5")

---

## 7. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| Layer 7 คือตัวโปรแกรม เช่น Chrome, Outlook | L7 คือ **protocol** ที่โปรแกรมใช้ (HTTP, SMTP) |
| Switch ทุกตัวเป็น L2 | มี **L3 switch** ที่ route ได้ด้วย |
| Router เปลี่ยน IP ปลายทางทุก hop | Router เปลี่ยน **MAC** (สร้าง frame ใหม่) แต่ IP คงเดิม |
| OSI คือสิ่งที่อินเทอร์เน็ตใช้จริง | อินเทอร์เน็ตใช้ TCP/IP; OSI ใช้เป็นกรอบอธิบาย/สื่อสาร |
| Hub ทำงานที่ L2 | Hub ทำงานที่ **L1** (แค่ทวนสัญญาณ ไม่รู้จัก MAC) |

---

## 8. Cheat Sheet

```
7 Application   Data      ชื่อ/URL   HTTP DNS SMTP SSH DHCP
6 Presentation  Data      -          TLS UTF-8 JPEG (เข้ารหัส/รูปแบบ)
5 Session       Data      -          RPC NetBIOS (เปิด/ปิดการสนทนา)
4 Transport     Segment   PORT       TCP UDP · firewall
3 Network       Packet    IP         IP ICMP OSPF BGP · ROUTER
2 Data Link     Frame     MAC        Ethernet Wi-Fi VLAN STP · SWITCH
1 Physical      Bits      -          สาย ไฟเบอร์ คลื่น · HUB

ส่ง = ห่อ (Encapsulation) 7→1 · รับ = แกะ (De-encapsulation) 1→7
MAC เปลี่ยนทุก hop · IP คงที่ (ยกเว้น NAT)
แก้ปัญหา: Bottom-up / Top-down / Divide & Conquer (เริ่ม ping ที่ L3)
```

---

## 9. แบบทดสอบ 10 ข้อ

1. เรียง OSI *(Open Systems Interconnection model: แบบจำลอง 7 ชั้นสำหรับอธิบายการสื่อสารในเครือข่าย)* จาก Layer 1 ถึง 7
2. PDU *(หน่วยข้อมูลของแต่ละ layer เช่น frame, packet, segment)* ของ Layer 2, 3 และ 4 เรียกว่าอะไร
3. Switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* ทั่วไปอ่าน header *(ส่วนหัวของข้อมูลที่บอกที่อยู่และวิธีจัดการ)* ถึงชั้นไหน Router *(อุปกรณ์ส่งข้อมูลข้ามเครือข่าย (L3) ตามตารางเส้นทาง)* ถึงชั้นไหน
4. Address ประเภทใดใช้ที่ L2 *(ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address)*, L3 *(ชั้นที่ส่งข้อมูลข้ามวงด้วย IP address (routing))*, L4 *(ชั้นที่ใช้ port และ TCP/UDP ส่งข้อมูลระหว่างแอป)*
5. ping 8.8.8.8 ได้ แต่เปิด www.google.com ไม่ได้ ปัญหาน่าจะอยู่ชั้นใด ตรวจอย่างไร
6. ข้อมูลส่งจาก PC ผ่าน router 3 ตัวถึง server: MAC *(หมายเลขประจำการ์ดเครือข่าย 48 บิต)* ปลายทางใน frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))* กับ IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ปลายทางใน packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* อะไรเปลี่ยน อะไรคงที่
7. การเข้ารหัส TLS *(การเข้ารหัสการเชื่อมต่อ (รุ่นใหม่ของ SSL))* มักถูกจัดอยู่ชั้นใด
8. Hub *(อุปกรณ์รุ่นเก่าที่กระจายสัญญาณไปทุกพอร์ต)* กับ Switch ทำงานที่ชั้นไหนตามลำดับ
9. L4 Load Balancer *(อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว)* ต่างจาก L7 *(ชั้นแอปพลิเคชัน เช่น HTTP, DNS)* Load Balancer อย่างไร
10. ผู้ใช้แจ้ง "remote desktop เข้า server ไม่ได้ แต่ ping server ได้" ควรสงสัยชั้นใด และตรวจอะไร

<details><summary><b>เฉลย</b></summary>

1. Physical, Data Link, Network, Transport, Session, Presentation, Application
2. L2 = Frame, L3 = Packet, L4 = Segment (TCP) / Datagram (UDP)
3. Switch = L2, Router = L3
4. L2 = MAC, L3 = IP, L4 = Port
5. L7 (DNS) — `nslookup www.google.com`, ตรวจ DNS server ที่เครื่องใช้
6. MAC ปลายทางเปลี่ยนทุก hop (router สร้าง frame ใหม่); IP ปลายทางคงที่ (ถ้าไม่มี NAT *(แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน))*)
7. Presentation (L6) — ในทางปฏิบัติคร่อมระหว่าง L4–L6
8. Hub = L1 *(ชั้นสายสัญญาณ แสง คลื่นวิทยุ)*, Switch = L2
9. L4 ตัดสินจาก IP/port เท่านั้น; L7 อ่านเนื้อหา HTTP (URL *(Uniform Resource Locator: ที่อยู่ของหน้าเว็บ/ทรัพยากร)*, header, cookie) แล้วเลือก server ได้ละเอียดกว่า
10. L4 — port 3389 ถูก firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* บล็อก, บริการ RDP *(การควบคุมหน้าจอ Windows ระยะไกล)* ไม่ได้เปิด, ตรวจด้วย `Test-NetConnection server -Port 3389`
</details>

---

➡️ ต่อไป: **Level 3 — TCP/IP Model** · กลับไปทำโปรเจคใน [01-foundations.md](../01-foundations.md)
