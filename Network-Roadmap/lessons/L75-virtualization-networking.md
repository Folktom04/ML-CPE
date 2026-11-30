# บทเรียน Level 75 — Virtualization Networking (ฉบับละเอียด)

> อ่านจบแล้วจะ: เข้าใจ virtual switch · VMware vSwitch/vDS, port group, VMkernel · NIC teaming · Hyper-V vSwitch/SET · Linux bridge, Open vSwitch, Proxmox · แยก traffic (mgmt/vMotion/storage/VM) · ออกแบบ uplink ไปยัง switch จริงอย่างถูกต้อง · SR-IOV · NSX/micro-segmentation · troubleshooting

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **Switch** | — | อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2) |
| **NIC** | Network Interface Card | การ์ดเครือข่ายของเครื่อง |
| **vSwitch** | — | switch เสมือนภายใน hypervisor |
| **Uplink** | — | ลิงก์จาก switch ขึ้นไปยัง switch ชั้นบน |
| **VM** | Virtual Machine | เครื่องเสมือนที่รันบน hypervisor |
| **VLAN** | Virtual LAN | การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน |
| **802.1Q** | — | มาตรฐานการติด tag VLAN บน trunk |
| **Trunk** | — | ลิงก์ที่ขน traffic หลาย VLAN พร้อมกันด้วย tag |
| **STP** | Spanning Tree Protocol | protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2 |
| **Frame** | — | หน่วยข้อมูลที่ Layer 2 (มี MAC address) |
| **LACP** | Link Aggregation Control Protocol | protocol มาตรฐานรวมลิงก์อัตโนมัติ |
| **Access port** | — | พอร์ต switch ที่อยู่ใน VLAN เดียว (ต่อเครื่องผู้ใช้) |
| **Hypervisor** | — | ซอฟต์แวร์ที่รันเครื่องเสมือนหลายเครื่องบนเครื่องจริง |
| **Bandwidth** | — | ความจุสูงสุดของลิงก์ที่ส่งข้อมูลได้ต่อวินาที |
| **MAC** | Media Access Control address | หมายเลขประจำการ์ดเครือข่าย 48 บิต |
| **EtherChannel** | — | การรวมหลายลิงก์เป็นลิงก์เดียว |
| **Hash** | — | ค่าสรุปคงที่ที่คำนวณจากข้อมูล ใช้ตรวจความถูกต้องหรือเลือกลิงก์/เส้นทาง |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **LAG** | Link Aggregation Group | กลุ่มลิงก์ที่รวมเป็นลิงก์เดียว |
| **Packet loss** | — | การที่ข้อมูลบางส่วนสูญหายระหว่างทาง |
| **Failover** | — | การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย |
| **SMB** | Server Message Block | protocol แชร์ไฟล์/เครื่องพิมพ์ของ Windows |
| **RDMA** | Remote Direct Memory Access | ส่งข้อมูลระหว่างหน่วยความจำของเครื่องโดยตรง ไม่ผ่าน CPU |
| **Kubernetes** | — | ระบบจัดการ container จำนวนมากอัตโนมัติ |
| **CNI** | Container Network Interface | ปลั๊กอินที่ทำ network ให้ container/Kubernetes |
| **SDN** | Software-Defined Networking | การควบคุมเครือข่ายจากซอฟต์แวร์/controller ศูนย์กลาง |
| **VXLAN** | Virtual Extensible LAN | การห่อ L2 ใน UDP เพื่อขยาย VLAN ข้าม L3 |
| **EVPN** | Ethernet VPN | ใช้ BGP แจ้งข้อมูล MAC/IP ให้ VXLAN |
| **GUI** | Graphical User Interface | หน้าจอแบบกราฟิกให้คลิกใช้งาน |
| **Management plane** | — | ส่วนที่ใช้จัดการอุปกรณ์ (SSH, SNMP) |
| **MTU** | Maximum Transmission Unit | ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์ |
| **Latency** | — | เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง |
| **OOB** | Out-of-Band | เครือข่ายจัดการแยกต่างหาก ใช้ได้แม้เครือข่ายหลักล่ม |
| **Throughput** | — | ปริมาณข้อมูลที่ส่งได้จริงต่อวินาที |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **NFV** | Network Functions Virtualization | การรันอุปกรณ์เครือข่ายเป็นซอฟต์แวร์บน VM |
| **Overlay** | — | เครือข่ายเสมือนที่วางบนเครือข่ายจริง |
| **Micro-segmentation** | — | การแบ่งโซนละเอียดถึงระดับแต่ละเครื่อง/แอป |
| **Subnet** | — | วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่ |
| **NAT** | Network Address Translation | แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน) |
| **Load Balancer** | — | อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ |
| **Gateway** | — | อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น |
| **Hop** | — | การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง |
| **QoS** | Quality of Service | การจัดลำดับความสำคัญของ traffic |
| **Jumbo frame** | — | frame ขนาดใหญ่กว่า 1500 bytes (มัก 9000) |
| **NetFlow** | — | ข้อมูลสรุปการไหลของ traffic (ใครคุยกับใคร เท่าไร) |
| **Container** | — | การรันแอปแบบแยกส่วนเบากว่า VM (ใช้ kernel ร่วม) |
| **Docker** | — | แพลตฟอร์มสร้างและรัน container |

<!-- glossary:end -->

---

## 1. Virtual Switch คืออะไร

host เครื่องเดียวมี VM *(Virtual Machine: เครื่องเสมือนที่รันบน hypervisor)* หลายสิบตัว → ต้องมี **switch ในซอฟต์แวร์** เชื่อม vNIC ของ VM กับ NIC *(Network Interface Card: การ์ดเครือข่ายของเครื่อง)* จริงของ host
```
 ┌──────────────────── ESXi / Hyper-V / KVM Host ─────────────────────┐
 │  [VM1 vNIC]  [VM2 vNIC]  [VM3 vNIC]   [vmk0 mgmt] [vmk1 vMotion]   │
 │      │           │           │            │            │           │
 │  ┌───┴───────────┴───────────┴────────────┴────────────┴───────┐   │
 │  │             Virtual Switch (port groups/VLANs)              │   │
 │  └──────────────────┬──────────────────────┬───────────────────┘   │
 │               uplink vmnic0           uplink vmnic1                │
 └──────────────────────┼──────────────────────┼──────────────────────┘
                        │ trunk                │ trunk
                   [ToR Leaf A]           [ToR Leaf B]
```
- VM ใน host เดียวกัน VLAN *(Virtual LAN: การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* เดียวกัน → คุยกันในหน่วยความจำ **ไม่ออก NIC จริงเลย** (switch ภายนอกมองไม่เห็น traffic นี้)
- ลิงก์ host ↔ switch จริง เป็น **802.1Q *(มาตรฐานการติด tag VLAN บน trunk)* trunk** *(ลิงก์ที่ขน traffic หลาย VLAN พร้อมกันด้วย tag)* ที่มีหลาย VLAN
- virtual switch **ไม่รัน STP** *(Spanning Tree Protocol: protocol ปิดเส้นทางซ้ำเพื่อป้องกัน loop ใน L2)* และไม่ส่ง frame *(หน่วยข้อมูลที่ Layer 2 (มี MAC address))* จาก uplink *(ลิงก์จาก switch ขึ้นไปยัง switch ชั้นบน)* หนึ่งไปอีก uplink → ไม่เกิด loop

---

## 2. VMware vSphere

### Standard vSwitch (vSS) vs Distributed vSwitch (vDS)

| | **vSS** | **vDS** ⭐ |
|---|---|---|
| ตั้งค่าที่ | ทีละ host | **vCenter ที่เดียว** ใช้กับทุก host |
| ความสม่ำเสมอ | config อาจต่างกันระหว่าง host → vMotion ล้ม | เหมือนกันทุก host |
| ฟีเจอร์ | พื้นฐาน | LACP, NetFlow/IPFIX, port mirroring, NIOC, LBT, private VLAN |
| License | ทุกระดับ | ระดับสูง |

### Port Group
"กลุ่มพอร์ต" ที่มีนโยบายเดียวกัน — สำคัญที่สุดคือ **VLAN ID**

| VLAN setting | ความหมาย |
|---|---|
| **VST (VLAN 10)** ⭐ | vSwitch ติด/ถอด tag ให้ VM (VM ไม่รู้เรื่อง VLAN) |
| EST (None/0) | switch จริงเป็น access port |
| VGT (4095 / trunk) | ส่ง tag เข้า VM (VM จัดการ VLAN เอง เช่น virtual firewall/router) |

### VMkernel Adapter (vmk) — NIC ของ hypervisor เอง

| vmk | traffic |
|---|---|
| vmk0 | **Management** (vCenter คุยกับ host) |
| vmk1 | **vMotion** (ย้าย VM — memory เยอะ ต้องการ bandwidth สูง) |
| vmk2 | **Storage**: iSCSI/NFS/**vSAN** |
| อื่น ๆ | Fault Tolerance, replication, backup |

### Security Policy ของ Port Group

| ตัวเลือก | ค่าแนะนำ | หมายเหตุ |
|---|---|---|
| Promiscuous mode | Reject | เปิดเฉพาะ IDS/nested lab |
| MAC address changes | Reject | |
| Forged transmits | Reject | (บาง appliance/nested ต้อง Accept) |

---

## 3. NIC Teaming / Load Balancing ไปยัง Uplink

| วิธี (vSphere) | หลักการ | ฝั่ง switch จริง |
|---|---|---|
| **Route based on originating virtual port** ⭐ (ค่าเริ่มต้น) | VM แต่ละตัวผูกกับ uplink หนึ่ง | trunk ธรรมดา (**ไม่ทำ port-channel**) |
| Route based on source MAC hash | คล้ายข้างบน | trunk ธรรมดา |
| **Route based on physical NIC load (LBT)** (vDS) | ย้าย VM ไป uplink อื่นเมื่อ uplink ใช้ >75% | trunk ธรรมดา |
| **Route based on IP hash** | กระจายต่อ flow | **ต้องเป็น static EtherChannel** (mode on) |
| **LACP (vDS LAG)** | | port-channel **mode active** |

⚠️ **ความผิดพลาดคลาสสิก:** ตั้ง port-channel ที่ switch จริง แต่ vSwitch *(switch เสมือนภายใน hypervisor)* ใช้ "originating port" (หรือกลับกัน) → **MAC flapping, packet loss *(การที่ข้อมูลบางส่วนสูญหายระหว่างทาง)*, host หลุด**
**Failover *(การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย)* order:** active / standby / unused uplinks · **Beacon probing** ต้องมี ≥3 uplink · **Notify switches = Yes** (ส่ง RARP เมื่อ VM ย้ายเพื่อให้ switch อัปเดต MAC table)

### ฝั่ง Switch จริง (ToR) สำหรับ host
```
interface Ethernet1/10
  description ESXi-01 vmnic0
  switchport mode trunk
  switchport trunk allowed vlan 10,20,30,100-110   ! เฉพาะ VLAN ที่ต้องใช้
  spanning-tree port type edge trunk               ! PortFast สำหรับ trunk ไป host
  mtu 9216
  no shutdown
```

---

## 4. Microsoft Hyper-V

- **Hyper-V Virtual Switch** *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* 3 แบบ: **External** (ผูกกับ NIC *(การ์ดเครือข่ายของเครื่อง)* จริง), **Internal** (VM *(เครื่องเสมือนที่รันบน hypervisor)* ↔ host), **Private** (VM ↔ VM เท่านั้น)
- **SET (Switch Embedded Teaming)** — teaming ในตัว vSwitch (แนะนำแทน LBFO แบบเก่า) — switch-independent (ไม่ต้องทำ port-channel *(การรวมหลายลิงก์เป็นลิงก์เดียว)*)
- **Host vNIC** สำหรับ Management, Live Migration, Cluster, **SMB *(Server Message Block: protocol แชร์ไฟล์/เครื่องพิมพ์ของ Windows)* Direct (RDMA)** สำหรับ Storage Spaces Direct/Azure Local
```powershell
New-VMSwitch -Name "SETswitch" -NetAdapterName "NIC1","NIC2" -EnableEmbeddedTeaming $true -AllowManagementOS $false
Add-VMNetworkAdapter -ManagementOS -SwitchName "SETswitch" -Name "Mgmt"
Set-VMNetworkAdapterVlan -ManagementOS -VMNetworkAdapterName "Mgmt" -Access -VlanId 10
Set-VMNetworkAdapterVlan -VMName "Web01" -Access -VlanId 20
Get-VMSwitchTeam ; Get-VMNetworkAdapterVlan -ManagementOS
```

---

## 5. Linux/KVM, Proxmox

### Linux Bridge
```bash
# /etc/network/interfaces (Debian/Proxmox) — bridge ที่รู้จัก VLAN + bond
auto bond0
iface bond0 inet manual
    bond-slaves eno1 eno2
    bond-mode 802.3ad            # LACP (ต้องตั้ง port-channel active ที่ switch)
    bond-xmit-hash-policy layer3+4
    bond-miimon 100
auto vmbr0
iface vmbr0 inet manual
    bridge-ports bond0
    bridge-stp off
    bridge-fd 0
    bridge-vlan-aware yes
    bridge-vids 2-4094
auto vmbr0.10
iface vmbr0.10 inet static
    address 10.0.10.21/24        # management ของ host บน VLAN 10
    gateway 10.0.10.1
```
```bash
bridge vlan show ; bridge fdb show ; cat /proc/net/bonding/bond0 ; ip -d link show
```

### Open vSwitch (OVS)
virtual switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* แบบ programmable: รองรับ **OpenFlow**, VXLAN/Geneve tunnel, ใช้ใน **OpenStack**, OVN, บาง Kubernetes *(ระบบจัดการ container จำนวนมากอัตโนมัติ)* CNI *(Container Network Interface: ปลั๊กอินที่ทำ network ให้ container/Kubernetes)*
```bash
ovs-vsctl add-br br0
ovs-vsctl add-port br0 eno1
ovs-vsctl add-port br0 vm1-tap tag=20       # access VLAN 20
ovs-vsctl show ; ovs-ofctl dump-flows br0
```
**Proxmox VE** มี **SDN** (zones: VLAN *(การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)*, QinQ, VXLAN *(Virtual Extensible LAN: การห่อ L2 ใน UDP เพื่อขยาย VLAN ข้าม L3)*, EVPN *(Ethernet VPN: ใช้ BGP แจ้งข้อมูล MAC/IP ให้ VXLAN)*) ให้จัดการผ่าน GUI *(Graphical User Interface: หน้าจอแบบกราฟิกให้คลิกใช้งาน)*

---

## 6. แยก Traffic ประเภทต่าง ๆ

| Traffic | VLAN ตัวอย่าง | หมายเหตุ |
|---|---|---|
| Management | 10 | เข้าถึงจาก admin เท่านั้น (management plane hardening) |
| vMotion/Live Migration | 11 | bandwidth สูง, ไม่ route ออกนอก (มัก non-routable) |
| Storage (iSCSI/NFS/vSAN/Ceph) | 12, 13 | **jumbo MTU**, latency ต่ำ, iSCSI ใช้ **multipathing** (2 subnet/2 NIC) ไม่ใช่ teaming |
| VM networks | 100+ | ตาม segment ของแอป/tenant |
| Backup | 14 | อาจแยก NIC |
| OOB (iDRAC/iLO) | แยก switch | |

**NIOC/QoS:** กำหนด share/reservation ไม่ให้ vMotion กิน bandwidth ของ storage/VM
**ความเร็ว:** ปัจจุบัน host ใช้ 2 × 25G ขึ้นไป (HCI นิยม 25/100G)

---

## 7. ประสิทธิภาพสูง: SR-IOV, DPDK, SmartNIC

| เทคโนโลยี | หลักการ | แลกกับ |
|---|---|---|
| **SR-IOV** | NIC จริงแบ่งเป็น **Virtual Function (VF)** ส่งให้ VM ตรง ข้าม vSwitch → latency ต่ำ throughput สูง | vMotion/ฟีเจอร์ vSwitch ใช้ไม่ได้/จำกัด, firewall ของ vSwitch ไม่เห็น |
| **DPDK** | ประมวลผล packet ใน user space แบบ poll (OVS-DPDK, virtual router/firewall ของ telco — NFV) | ใช้ CPU core เฉพาะ |
| **SmartNIC/DPU** (NVIDIA BlueField, AMD Pensando) | ย้ายงาน vSwitch/firewall/encryption ไปบน NIC | ราคา/ระบบนิเวศ |
| **RDMA (RoCE/iWARP)** | storage/AI ส่งข้อมูลตรงระหว่าง memory | ต้องตั้ง lossless (PFC/ECN) — Level 98 |

---

## 8. Network Virtualization: VMware NSX (และทางเลือก)

**NSX** = overlay (**Geneve**) + distributed routing + **distributed firewall (DFW)** ใน hypervisor *(ซอฟต์แวร์ที่รันเครื่องเสมือนหลายเครื่องบนเครื่องจริง)*
- **Micro-segmentation *(การแบ่งโซนละเอียดถึงระดับแต่ละเครื่อง/แอป)*:** firewall อยู่ที่ vNIC ของทุก VM *(เครื่องเสมือนที่รันบน hypervisor)* → ควบคุม east-west ระหว่าง VM แม้อยู่ subnet *(วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่)* เดียวกัน (Level 67)
- นโยบายผูกกับ **tag/กลุ่ม** (เช่น "Web-PROD") ไม่ใช่ IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* → VM ย้าย/สร้างใหม่ได้นโยบายตาม
- Edge node ทำ north-south routing, NAT *(Network Address Translation: แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน))*, LB *(อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว)*, VPN *(Virtual Private Network: อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)*
- ทางเลือก/คล้ายกัน: Cisco ACI, OpenStack Neutron/OVN, Nutanix Flow, Proxmox SDN *(Software-Defined Networking: การควบคุมเครือข่ายจากซอฟต์แวร์/controller ศูนย์กลาง)* + firewall, Kubernetes *(ระบบจัดการ container จำนวนมากอัตโนมัติ)* network policy (บทถัดไป)

---

## 9. Troubleshooting

| อาการ | สาเหตุที่พบบ่อย |
|---|---|
| VM ใหม่ไม่ได้ IP/ping gateway ไม่ได้ | port group VLAN ผิด, VLAN ไม่อยู่ใน allowed list ของ trunk ที่ switch, VLAN ไม่มีใน switch |
| Host หลุดเป็นระยะ/MAC flapping | teaming policy ไม่ตรงกับ port-channel ของ switch |
| vMotion ล้มเหลว | vmk vMotion คนละ subnet/VLAN, MTU ไม่ตรง, port group ชื่อไม่เหมือนกัน (vSS) |
| Storage ช้า/หลุด | MTU jumbo ไม่ครบทุก hop, ไม่มี multipathing, NIC shared กับ vMotion โดยไม่มี QoS |
| VM บน host เดียวกันคุยได้แต่ข้าม host ไม่ได้ | ปัญหาที่ uplink/switch จริง (VLAN/trunk) |
| Nested/virtual appliance ไม่ทำงาน | ต้องเปิด promiscuous/forged transmits (หรือ MAC learning) |

```
# ESXi
esxcli network nic list
esxcli network vswitch standard list
esxcli network vswitch dvs vmware list
esxcli network ip interface ipv4 get
vmkping -I vmk1 -d -s 8972 10.0.11.22      # ทดสอบ jumbo บน vmk (-d = DF)
# ดู CDP/LLDP ว่า vmnic ต่ออยู่กับ port ไหนของ switch (ใน vCenter หรือ esxcli)
```

---

## 10. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| ต้องทำ port-channel กับทุก host เพื่อใช้ 2 uplink | ค่าเริ่มต้น (originating port) ใช้ trunk ธรรมดา ไม่ต้อง port-channel — ต้องตั้งให้ตรงกันสองฝั่ง |
| VM ใน host เดียวกันคุยกันผ่าน switch จริง | คุยกันใน vSwitch ไม่ออก NIC |
| iSCSI ใช้ NIC teaming ได้ประสิทธิภาพดีสุด | ใช้ multipathing (port binding/MPIO) |
| SR-IOV ดีกว่าทุกกรณี | เสีย vMotion/ฟีเจอร์ vSwitch/การมองเห็น |
| vSwitch ต้องรัน STP | ไม่รัน — ไม่ forward ระหว่าง uplink จึงไม่เกิด loop |

---

## 11. Cheat Sheet

```
vSwitch เชื่อม vNIC ↔ NIC จริง · uplink = 802.1Q trunk · edge trunk + jumbo ที่ switch
VMware: vSS (ต่อ host) vs vDS (vCenter, LACP, NetFlow, LBT) · port group = VLAN (VST)
vmk: mgmt · vMotion · storage (iSCSI/NFS/vSAN)
Teaming: originating port/LBT → trunk ธรรมดา · IP hash → static EtherChannel · LACP → active
Hyper-V: External/Internal/Private · SET · host vNIC + VLAN
Linux: bridge vlan-aware + bond 802.3ad · OVS (OpenFlow, tunnel) · Proxmox SDN
แยก traffic ด้วย VLAN + NIOC · storage = jumbo + multipath
SR-IOV/DPDK/SmartNIC/RDMA เพื่อประสิทธิภาพ · NSX = overlay + DFW micro-segmentation
vmkping -d -s 8972 · esxcli network ...
```

---

## 12. แบบทดสอบ 10 ข้อ

1. VM *(เครื่องเสมือนที่รันบน hypervisor)* 2 ตัวบน host เดียวกัน VLAN *(การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน)* เดียวกัน traffic ออกไป switch *(อุปกรณ์เชื่อมเครื่องในวงเดียวกัน ส่งต่อตาม MAC address (L2))* จริงไหม
2. vSS กับ vDS ต่างกันอย่างไร
3. Port group VLAN 4095 ใน vSphere หมายถึงอะไร
4. ถ้าใช้ teaming "Route based on originating virtual port" ฝั่ง switch ควรตั้งอย่างไร
5. อาการเมื่อ teaming ของ vSwitch *(switch เสมือนภายใน hypervisor)* ไม่ตรงกับ port-channel *(การรวมหลายลิงก์เป็นลิงก์เดียว)* ของ switch
6. VMkernel adapter ใช้ทำอะไร ยกตัวอย่าง 3 ประเภท
7. ทำไม iSCSI ควรใช้ multipathing แทน NIC *(การ์ดเครือข่ายของเครื่อง)* teaming
8. คำสั่งทดสอบ jumbo frame *(frame ขนาดใหญ่กว่า 1500 bytes (มัก 9000))* บน vmk ของ ESXi
9. SR-IOV ให้ประโยชน์อะไร และเสียอะไร
10. Micro-segmentation *(การแบ่งโซนละเอียดถึงระดับแต่ละเครื่อง/แอป)* ใน NSX ต่างจาก firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* แบบเดิมอย่างไร

<details><summary><b>เฉลย</b></summary>

1. ไม่ — คุยกันภายใน vSwitch ในหน่วยความจำ
2. vSS ตั้งค่าทีละ host; vDS จัดการจาก vCenter ใช้ร่วมทุก host และมีฟีเจอร์มากกว่า (LACP *(Link Aggregation Control Protocol: protocol มาตรฐานรวมลิงก์อัตโนมัติ)*, NetFlow *(ข้อมูลสรุปการไหลของ traffic (ใครคุยกับใคร เท่าไร))*, LBT, mirroring)
3. ส่ง VLAN tag เข้า VM (VGT) ให้ VM จัดการ VLAN เอง
4. Trunk *(ลิงก์ที่ขน traffic หลาย VLAN พร้อมกันด้วย tag)* ธรรมดา (ไม่ทำ port-channel) ตั้ง edge trunk/PortFast และ allowed VLAN ให้ครบ
5. MAC *(Media Access Control address: หมายเลขประจำการ์ดเครือข่าย 48 บิต)* flapping, packet loss *(การที่ข้อมูลบางส่วนสูญหายระหว่างทาง)*, host/VM หลุดเป็นระยะ
6. Interface ของ hypervisor *(ซอฟต์แวร์ที่รันเครื่องเสมือนหลายเครื่องบนเครื่องจริง)* เอง เช่น management, vMotion, storage (iSCSI/NFS/vSAN), FT, replication
7. Multipathing ใช้ทุกเส้นทางพร้อมกันและ failover *(การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย)* ที่ระดับ storage ได้ถูกต้อง teaming กระจายต่อ flow/VM ทำให้ไม่ได้ประโยชน์เต็มที่
8. `vmkping -I vmk1 -d -s 8972 <IP ปลายทาง>`
9. Latency *(เวลาหน่วงที่ข้อมูลใช้เดินทางจากต้นทางถึงปลายทาง)* ต่ำ/throughput สูงเพราะข้าม vSwitch — แต่เสีย vMotion, ฟีเจอร์และ visibility/firewall ของ vSwitch
10. Firewall อยู่ที่ vNIC ของทุก VM ควบคุม east-west ได้แม้ใน subnet *(วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่)* เดียวกัน และนโยบายผูกกับ tag/กลุ่ม ไม่ใช่ IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)*
</details>

---

➡️ ต่อไป: **Level 76 — Container Networking (Docker)**
