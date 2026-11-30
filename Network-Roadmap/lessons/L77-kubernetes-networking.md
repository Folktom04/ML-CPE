# บทเรียน Level 77 — Kubernetes Networking (ฉบับละเอียด)

> อ่านจบแล้วจะ: เข้าใจกฎพื้นฐาน network model ของ Kubernetes · Pod networking และ CNI (Calico, Cilium, Flannel) · Service (ClusterIP, NodePort, LoadBalancer) และ kube-proxy · CoreDNS · Ingress/Gateway API · NetworkPolicy · ทาง bare-metal (MetalLB, BGP) · วางแผน IP · troubleshooting

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **Kubernetes** | — | ระบบจัดการ container จำนวนมากอัตโนมัติ |
| **Pod** | — | หน่วยเล็กสุดใน Kubernetes (container หนึ่งหรือหลายตัว) |
| **CNI** | Container Network Interface | ปลั๊กอินที่ทำ network ให้ container/Kubernetes |
| **API** | Application Programming Interface | ช่องทางให้โปรแกรมสั่งงาน/ดึงข้อมูลจากระบบ |
| **BGP** | Border Gateway Protocol | routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้ |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **Control plane** | — | ส่วนที่คิดและตัดสินใจ (routing protocol) |
| **Container** | — | การรันแอปแบบแยกส่วนเบากว่า VM (ใช้ kernel ร่วม) |
| **NAT** | Network Address Translation | แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน) |
| **Overlay** | — | เครือข่ายเสมือนที่วางบนเครือข่ายจริง |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **MTU** | Maximum Transmission Unit | ขนาด packet ใหญ่สุดที่ส่งได้บนลิงก์ |
| **CIDR** | Classless Inter-Domain Routing | การเขียนขนาดวงแบบ /24 แทน subnet mask |
| **Cloud** | — | บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้ |
| **VPC** | Virtual Private Cloud | เครือข่ายส่วนตัวเสมือนบน cloud |
| **AWS** | Amazon Web Services | ผู้ให้บริการ cloud ของ Amazon |
| **Azure** | — | ผู้ให้บริการ cloud ของ Microsoft |
| **Subnet** | — | วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่ |
| **eBPF** | — | เทคโนโลยีรันโปรแกรมใน Linux kernel ใช้ทำ network/security |
| **L7** | Layer 7 (Application) | ชั้นแอปพลิเคชัน เช่น HTTP, DNS |
| **Service mesh** | — | ชั้นจัดการการสื่อสารระหว่าง microservice (mTLS, routing) |
| **VXLAN** | Virtual Extensible LAN | การห่อ L2 ใน UDP เพื่อขยาย VLAN ข้าม L3 |
| **Load Balancer** | — | อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว |
| **CNAME** | — | DNS record ที่ชี้ชื่อหนึ่งไปอีกชื่อ |
| **DNS** | Domain Name System | ระบบแปลงชื่อโดเมนเป็น IP |
| **DNAT** | Destination NAT | แปลง IP ปลายทาง (เช่น เปิดบริการให้ภายนอก) |
| **Hop** | — | การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง |
| **FQDN** | Fully Qualified Domain Name | ชื่อเต็มของเครื่อง เช่น www.example.com |
| **Gateway** | — | อุปกรณ์ที่เป็นทางออกไปยังเครือข่ายอื่น |
| **HTTP** | HyperText Transfer Protocol | protocol ของเว็บ |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย |
| **Zero Trust** | — | แนวคิดไม่ไว้ใจโดยปริยาย ตรวจสอบทุกครั้ง |
| **L2** | Layer 2 (Data Link) | ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน |
| **VIP** | Virtual IP | IP เสมือนที่ผู้ใช้เชื่อมต่อ (เช่น บน load balancer) |
| **Failover** | — | การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย |
| **ECMP** | Equal-Cost Multi-Path | ใช้หลายเส้นทางที่ต้นทุนเท่ากันพร้อมกัน |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ |
| **SNAT** | Source NAT | แปลง IP ต้นทาง |
| **UDP** | User Datagram Protocol | protocol ส่งข้อมูลแบบเร็ว ไม่รับประกันการถึง |
| **TLS** | Transport Layer Security | การเข้ารหัสการเชื่อมต่อ (รุ่นใหม่ของ SSL) |
| **L4** | Layer 4 (Transport) | ชั้นที่ใช้ port และ TCP/UDP ส่งข้อมูลระหว่างแอป |
| **IPAM** | IP Address Management | ระบบจัดการและจองการใช้ IP |

<!-- glossary:end -->

---

## 1. ส่วนประกอบที่ต้องรู้

| คำ | ความหมาย |
|---|---|
| **Cluster** | กลุ่มเครื่อง (node) ที่ Kubernetes จัดการ |
| **Node** | เครื่อง (VM/bare metal) ที่รัน workload — control plane node + worker node |
| **Pod** | หน่วยเล็กสุด: container 1 ตัวขึ้นไปที่ **ใช้ network namespace เดียวกัน (IP เดียวกัน)** |
| **Deployment** | ควบคุมจำนวน pod replica — pod ถูกสร้าง/ลบได้ตลอด **IP ของ pod จึงเปลี่ยนเสมอ** |
| **Service** | IP/ชื่อคงที่ที่กระจายโหลดไปยังกลุ่ม pod |
| **Namespace** (ของ K8s) | แบ่งกลุ่ม resource (dev, prod, team-a) — **ไม่ใช่** network namespace ของ Linux |

---

## 2. Kubernetes Network Model — กฎ 4 ข้อ

1. **ทุก Pod *(หน่วยเล็กสุดใน Kubernetes (container หนึ่งหรือหลายตัว))* มี IP *(Internet Protocol: protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ของตัวเอง** (unique ทั้ง cluster)
2. **Pod คุยกับ Pod ใดก็ได้โดยไม่ต้อง NAT** (ข้าม node ก็ตาม)
3. Node คุยกับ Pod ทุกตัวได้โดยไม่ NAT
4. IP ที่ pod เห็นว่าเป็นของตัวเอง = IP ที่ผู้อื่นเห็น

→ **Kubernetes ไม่ได้ implement เอง** — ให้ **CNI *(Container Network Interface: ปลั๊กอินที่ทำ network ให้ container/Kubernetes)* plugin** เป็นผู้ทำ

### 4 ปัญหาการสื่อสาร

| ระดับ | แก้ด้วย |
|---|---|
| Container ↔ container ใน pod เดียวกัน | `localhost` (namespace เดียวกัน) |
| Pod ↔ Pod | **CNI** |
| Pod ↔ Service | **Service + kube-proxy/eBPF** |
| ภายนอก ↔ Service | **NodePort/LoadBalancer/Ingress/Gateway** |

---

## 3. CNI (Container Network Interface)

```
 Node 1 (10.0.5.11)                         Node 2 (10.0.5.12)
 ┌───────────────────────────┐              ┌───────────────────────────┐
 │ Pod A 10.244.1.5          │              │ Pod C 10.244.2.8          │
 │ Pod B 10.244.1.6          │              │                           │
 │   (Pod CIDR 10.244.1.0/24)│              │   (Pod CIDR 10.244.2.0/24)│
 └──────────────┬────────────┘              └──────────────┬────────────┘
                └────── Pod A → Pod C ข้าม node: 2 วิธี ────┘
```

| วิธีส่งข้าม node | หลักการ | ข้อดี/ข้อเสีย |
|---|---|---|
| **Overlay (VXLAN/Geneve/IP-in-IP)** | ห่อ packet ของ pod ใน IP ของ node | ✅ ไม่ต้องแก้ network จริง ❌ overhead, MTU ลด |
| **Native routing (BGP/direct route)** | ประกาศ Pod CIDR ของแต่ละ node ให้ network จริง (เช่น BGP กับ ToR) | ✅ ประสิทธิภาพดี, มองเห็น IP pod ได้ตรง ❌ ต้องร่วมมือกับทีม network |
| **Cloud native (VPC IP)** | pod ได้ IP จาก VPC ตรง (AWS VPC CNI, Azure CNI) | ✅ pod เป็น first-class ใน VPC ❌ ใช้ IP ใน subnet เยอะ |

### CNI ยอดนิยม

| CNI | จุดเด่น |
|---|---|
| **Calico** | BGP native routing หรือ VXLAN/IP-in-IP, NetworkPolicy แข็งแรง, มี eBPF dataplane |
| **Cilium** | **eBPF** (แทน iptables/kube-proxy), NetworkPolicy ระดับ L7, observability (**Hubble**), service mesh, BGP — ได้รับความนิยมสูง (Level 80) |
| **Flannel** | ง่าย (VXLAN) แต่ **ไม่รองรับ NetworkPolicy** ด้วยตัวเอง |
| AWS VPC CNI / Azure CNI / GKE Dataplane V2 | managed cloud |
| Multus | ให้ pod มีหลาย interface (telco/NFV) |

---

## 4. Service — IP คงที่สำหรับกลุ่ม Pod

Pod เกิดและตายตลอด → client ไม่ควรจำ IP ของ pod → **Service** เลือก pod ด้วย **label selector** และให้ IP/ชื่อคงที่
```yaml
apiVersion: v1
kind: Service
metadata: { name: web, namespace: shop }
spec:
  type: ClusterIP
  selector: { app: web }         # ส่งไป pod ที่มี label app=web
  ports:
  - port: 80                     # port ของ Service
    targetPort: 8080             # port ของ container
```

| ประเภท | เข้าถึงจาก | การทำงาน |
|---|---|---|
| **ClusterIP** (ค่าเริ่มต้น) | ภายใน cluster เท่านั้น | IP เสมือน (เช่น 10.96.x.x) |
| **NodePort** | ภายนอก: `<IP ของ node ใดก็ได้>:30000–32767` | เปิด port บนทุก node |
| **LoadBalancer** | ภายนอกผ่าน LB | cloud สร้าง LB ให้ (NLB/ALB/Azure LB) หรือ **MetalLB** บน bare metal |
| ExternalName | — | CNAME ไปชื่อภายนอก |
| Headless (`clusterIP: None`) | DNS คืน IP ของ pod ตรง | StatefulSet (DB cluster) |

### kube-proxy
ทำให้ ClusterIP ใช้งานได้บนทุก node: เขียน rule **iptables** (หรือ **IPVS**, หรือแทนด้วย **eBPF *(เทคโนโลยีรันโปรแกรมใน Linux kernel ใช้ทำ network/security)* ของ Cilium**) ให้ DNAT *(Destination NAT: แปลง IP ปลายทาง (เช่น เปิดบริการให้ภายนอก))* จาก ClusterIP → IP ของ pod ปลายทาง
- **EndpointSlice** = รายการ IP ของ pod ที่ **Ready** (ผ่าน readinessProbe) — pod ไม่ ready ไม่ถูกส่ง traffic
- `externalTrafficPolicy: Local` — ส่งเฉพาะ pod บน node ที่รับ traffic (**เห็น IP จริงของ client**, ไม่ hop *(การผ่านอุปกรณ์ L3 (router) หนึ่งครั้งระหว่างทาง)* ข้าม node) แต่กระจายโหลดไม่สม่ำเสมอ

---

## 5. DNS ใน Cluster (CoreDNS)

```
 <service>.<namespace>.svc.cluster.local
 web.shop.svc.cluster.local → ClusterIP ของ service web
```
- pod *(หน่วยเล็กสุดใน Kubernetes (container หนึ่งหรือหลายตัว))* ใน namespace เดียวกันเรียกแค่ `web` ได้, ข้าม namespace ใช้ `web.shop`
- `/etc/resolv.conf` ของ pod มี `search shop.svc.cluster.local svc.cluster.local cluster.local` และ **`ndots:5`** → ชื่อภายนอกเช่น `api.github.com` จะถูกลองต่อท้าย search domain ก่อน → DNS query เพิ่มหลายเท่า (แก้: ใช้ FQDN *(Fully Qualified Domain Name: ชื่อเต็มของเครื่อง เช่น www.example.com)* มีจุดท้าย `api.github.com.` หรือปรับ ndots, NodeLocal DNSCache)
- ปัญหา DNS เป็นสาเหตุอันดับต้นของ "แอปช้า/timeout" ใน K8s *(ระบบจัดการ container จำนวนมากอัตโนมัติ)*

---

## 6. Ingress และ Gateway API — HTTP(S) จากภายนอก

**Ingress** = กฎ L7 (host/path → service) ที่ **Ingress Controller** (NGINX Ingress, Traefik, HAProxy, cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)* ALB) นำไปทำ
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: shop
  namespace: shop
spec:
  ingressClassName: nginx
  tls:
  - hosts: [shop.example.com]
    secretName: shop-tls               # cert (มักจัดการโดย cert-manager + ACME)
  rules:
  - host: shop.example.com
    http:
      paths:
      - { path: /api, pathType: Prefix, backend: { service: { name: api, port: { number: 80 } } } }
      - { path: /,    pathType: Prefix, backend: { service: { name: web, port: { number: 80 } } } }
```
**Gateway API** = ผู้สืบทอดของ Ingress (GatewayClass → Gateway → HTTPRoute/TCPRoute/GRPCRoute) — แยกบทบาทระหว่างทีม infra (Gateway) กับทีมแอป (Route) ชัดเจนกว่า รองรับ traffic splitting/header matching ในตัว — แนะนำสำหรับระบบใหม่

```
 ผู้ใช้ → DNS → LoadBalancer (VIP) → Ingress/Gateway controller pods → Service → Pods
```

---

## 7. NetworkPolicy — Firewall ระหว่าง Pod

**ค่าเริ่มต้น: ทุก pod คุยกับทุก pod ได้** (flat network) → ต้องกำหนด NetworkPolicy (CNI *(ปลั๊กอินที่ทำ network ให้ container/Kubernetes)* ต้องรองรับ)
```yaml
# 1) default deny ingress ทั้ง namespace
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: default-deny, namespace: shop }
spec:
  podSelector: {}
  policyTypes: [Ingress, Egress]
---
# 2) อนุญาต api → db port 5432 เท่านั้น
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: db-allow-api, namespace: shop }
spec:
  podSelector: { matchLabels: { app: db } }
  policyTypes: [Ingress]
  ingress:
  - from: [ { podSelector: { matchLabels: { app: api } } } ]
    ports: [ { protocol: TCP, port: 5432 } ]
---
# 3) อย่าลืม egress DNS เมื่อ default deny egress
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: allow-dns, namespace: shop }
spec:
  podSelector: {}
  policyTypes: [Egress]
  egress:
  - to: [ { namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: kube-system } } } ]
    ports: [ { protocol: UDP, port: 53 }, { protocol: TCP, port: 53 } ]
```
- นโยบายเป็น **allowlist แบบรวมกัน (additive)** — ไม่มี rule "deny" ใน API *(Application Programming Interface: ช่องทางให้โปรแกรมสั่งงาน/ดึงข้อมูลจากระบบ)* มาตรฐาน (Calico/Cilium มี policy ขยาย เช่น deny, L7 *(Layer 7 (Application): ชั้นแอปพลิเคชัน เช่น HTTP, DNS)*, FQDN *(ชื่อเต็มของเครื่อง เช่น www.example.com)*)
- **Zero trust *(แนวคิดไม่ไว้ใจโดยปริยาย ตรวจสอบทุกครั้ง)* ใน cluster:** default deny + อนุญาตเฉพาะ flow ที่ต้องใช้ (Level 66/67)

---

## 8. Kubernetes บน Bare Metal/On-premises

ไม่มี cloud *(บริการ server/เครือข่าย/ซอฟต์แวร์ผ่านอินเทอร์เน็ตแบบจ่ายตามใช้)* LB *(อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว)* → ต้องมีทาง:
- **MetalLB** หรือ **Cilium LB IPAM/BGP**: แจก IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* จาก pool ให้ Service type LoadBalancer และประกาศด้วย
  - **L2 *(Layer 2 (Data Link): ชั้นที่ส่งข้อมูลในวงเดียวกันด้วย MAC address)* mode:** ตอบ ARP *(Address Resolution Protocol: หา MAC address จาก IP ในวงเดียวกัน)* แทน VIP (node เดียวรับ — failover *(การสลับไปใช้ตัวสำรองอัตโนมัติเมื่อตัวหลักเสีย)* ด้วยการย้าย)
  - **BGP *(Border Gateway Protocol: routing protocol ระหว่างองค์กร/ISP ที่อินเทอร์เน็ตใช้)* mode** ⭐: ประกาศ VIP ไปยัง ToR/router → ECMP *(Equal-Cost Multi-Path: ใช้หลายเส้นทางที่ต้นทุนเท่ากันพร้อมกัน)* กระจายหลาย node
- **Calico/Cilium BGP กับ ToR:** ประกาศ Pod *(หน่วยเล็กสุดใน Kubernetes (container หนึ่งหรือหลายตัว))* CIDR/Service IP ให้ network จริง
```
 ToR (AS 65101) ◄── eBGP ── node1, node2, node3 (AS 64512)  ประกาศ 10.50.0.0/24 (LB pool)
 → ทีม network ต้องรับ route, ตั้ง prefix-list จำกัดสิ่งที่ยอมรับ, maximum-prefix
```

---

## 9. วางแผน IP สำหรับ Cluster

| ช่วง | ตัวอย่าง | หมายเหตุ |
|---|---|---|
| Node subnet | 10.0.5.0/24 | VLAN/subnet ของ node จริง |
| **Pod CIDR** | 10.244.0.0/16 | แบ่ง /24 ต่อ node (ค่าเริ่มต้น ~110 pod ต่อ node) |
| **Service CIDR** | 10.96.0.0/12 | IP เสมือน (ไม่ route ออกนอก) |
| LoadBalancer pool | 10.0.50.0/24 | ต้องประกาศ/route ได้จากผู้ใช้ |

⚠️ **ห้ามชน** กับ IP ขององค์กร, VPN *(Virtual Private Network: อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)*, cluster อื่น (ถ้าต้องเชื่อมกัน) — เปลี่ยนภายหลังยากมาก
**Egress:** pod ออกนอก cluster มักถูก SNAT *(Source NAT: แปลง IP ต้นทาง)* เป็น IP ของ node → firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* ภายนอกแยกไม่ออกว่า pod ไหน → ใช้ **egress gateway** (Cilium/Calico/Istio) ให้ IP ออกคงที่ต่อ namespace/แอป

---

## 10. Troubleshooting

```bash
kubectl get pods -o wide -n shop                  # IP และ node ของ pod
kubectl get svc,endpointslices -n shop            # service มี endpoint ไหม (ไม่มี = selector ผิด/pod ไม่ ready)
kubectl describe svc web -n shop
kubectl get ingress -n shop ; kubectl describe ingress shop -n shop
kubectl get networkpolicy -A
kubectl run tmp --rm -it --image=nicolaka/netshoot -n shop -- bash
#   ภายใน: nslookup web ; curl -v http://web ; curl -v http://10.244.2.8:8080
kubectl debug -it pod/web-xxx --image=nicolaka/netshoot --target=web   # ephemeral container
kubectl logs -n kube-system -l k8s-app=kube-dns
cilium status ; hubble observe --namespace shop --verdict DROPPED       # ถ้าใช้ Cilium
```

| อาการ | ตรวจ |
|---|---|
| Service ไม่ตอบ | EndpointSlice ว่าง → **selector/label ไม่ตรง** หรือ pod ไม่ Ready, targetPort ผิด |
| ชื่อ service resolve ไม่ได้ | CoreDNS, namespace ผิด, NetworkPolicy บล็อก DNS egress |
| Pod ข้าม node คุยไม่ได้ | CNI, MTU overlay, firewall ระหว่าง node บล็อก VXLAN (UDP 4789/8472) หรือ BGP |
| ภายนอกเข้าไม่ได้ | LB ไม่ได้ IP (MetalLB pool), Ingress class ผิด, cert, DNS |
| เข้าได้บางครั้ง | readiness probe, pod บางตัวเสีย |
| ทุกอย่างพังหลังใส่ policy | ลืมอนุญาต DNS/egress |

---

## 11. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| ควรเรียกแอปด้วย IP ของ pod | ใช้ Service/DNS — IP ของ pod เปลี่ยนตลอด |
| Pod แยกกันโดยอัตโนมัติ | ค่าเริ่มต้นคุยกันได้หมด ต้องใช้ NetworkPolicy |
| ทุก CNI รองรับ NetworkPolicy | Flannel ไม่รองรับด้วยตัวเอง |
| ClusterIP ping ได้ | เป็น IP เสมือน (iptables/IPVS/eBPF) — ping มักไม่ได้ ทดสอบด้วย curl/port |
| K8s namespace = network namespace | คนละเรื่อง — K8s namespace เป็นการจัดกลุ่ม resource |

---

## 12. Cheat Sheet

```
Model: ทุก pod มี IP · pod↔pod ไม่ NAT · implement โดย CNI
CNI: overlay (VXLAN) / native BGP / cloud VPC · Calico · Cilium (eBPF, Hubble) · Flannel (ไม่มี policy)
Service: ClusterIP · NodePort (30000-32767) · LoadBalancer · Headless · selector → EndpointSlice (Ready)
kube-proxy: iptables / IPVS / eBPF · externalTrafficPolicy: Local = เห็น client IP
DNS: svc.ns.svc.cluster.local · ndots:5
Ingress (host/path) → Gateway API (ใหม่) · cert-manager
NetworkPolicy: default deny + allow + อย่าลืม DNS
Bare metal: MetalLB/Cilium (L2 หรือ BGP กับ ToR)
IP plan: node / pod CIDR / service CIDR / LB pool — ห้ามชน · egress gateway
Debug: get svc,endpointslices · netshoot · kubectl debug · hubble observe
```

---

## 13. แบบทดสอบ 10 ข้อ

1. กฎพื้นฐานของ Kubernetes *(ระบบจัดการ container จำนวนมากอัตโนมัติ)* network model มีอะไรบ้าง
2. CNI *(ปลั๊กอินที่ทำ network ให้ container/Kubernetes)* แบบ overlay *(เครือข่ายเสมือนที่วางบนเครือข่ายจริง)* กับ native routing (BGP) ต่างกันอย่างไร
3. ทำไมต้องมี Service
4. ClusterIP, NodePort, LoadBalancer ต่างกันอย่างไร
5. Service มีแต่ไม่มี endpoint สาเหตุที่พบบ่อยคืออะไร
6. ชื่อ DNS *(Domain Name System: ระบบแปลงชื่อโดเมนเป็น IP)* เต็มของ service `api` ใน namespace `shop` คืออะไร
7. Ingress ต่างจาก Service type LoadBalancer อย่างไร
8. เขียนแนวทาง NetworkPolicy แบบ zero trust *(แนวคิดไม่ไว้ใจโดยปริยาย ตรวจสอบทุกครั้ง)* และสิ่งที่มักลืม
9. บน bare metal จะให้ Service type LoadBalancer ได้ IP *(protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย)* ภายนอกอย่างไร
10. ต้องวางแผน IP range อะไรบ้างก่อนสร้าง cluster และทำไมต้องระวัง

<details><summary><b>เฉลย</b></summary>

1. ทุก pod *(หน่วยเล็กสุดใน Kubernetes (container หนึ่งหรือหลายตัว))* มี IP ของตัวเอง, pod คุยกับ pod ได้โดยไม่ NAT *(Network Address Translation: แปลง IP ภายในเป็น IP สาธารณะ (หรือกลับกัน))*, node คุยกับ pod ได้โดยไม่ NAT, IP ที่ pod เห็นของตนตรงกับที่ผู้อื่นเห็น
2. Overlay ห่อ packet *(หน่วยข้อมูลที่ Layer 3 (มี IP address))* ใน IP ของ node (ไม่ต้องแก้ network จริง แต่มี overhead/MTU); native routing ประกาศ Pod CIDR *(Classless Inter-Domain Routing: การเขียนขนาดวงแบบ /24 แทน subnet mask)* ให้ network จริง (ประสิทธิภาพดี แต่ต้องตั้งค่ากับ router/ToR)
3. Pod ถูกสร้าง/ลบตลอด IP เปลี่ยน — Service ให้ IP/ชื่อคงที่และกระจายโหลดไปยัง pod ที่ ready
4. ClusterIP ใช้ภายใน cluster; NodePort เปิด port บนทุก node; LoadBalancer ได้ IP ภายนอกผ่าน LB *(อุปกรณ์กระจายผู้ใช้ไปยัง server หลายตัว)*
5. Label selector ไม่ตรงกับ label ของ pod หรือ pod ไม่ผ่าน readiness probe
6. `api.shop.svc.cluster.local`
7. Ingress เป็นกฎ L7 (host/path, TLS *(Transport Layer Security: การเข้ารหัสการเชื่อมต่อ (รุ่นใหม่ของ SSL))*) ที่ใช้ LB/IP เดียวกระจายหลาย service; LoadBalancer ให้ IP แยกต่อ service ระดับ L4 *(Layer 4 (Transport): ชั้นที่ใช้ port และ TCP/UDP ส่งข้อมูลระหว่างแอป)*
8. Default deny ingress/egress ทั้ง namespace แล้วอนุญาตเฉพาะ flow ที่ต้องใช้ — มักลืมอนุญาต DNS (UDP/TCP 53 ไป kube-system)
9. ใช้ MetalLB หรือ Cilium LB IPAM *(IP Address Management: ระบบจัดการและจองการใช้ IP)* แจก IP จาก pool และประกาศด้วย L2 (ARP) หรือ BGP กับ ToR
10. Node subnet *(วงเครือข่ายย่อยที่แบ่งจาก IP วงใหญ่)*, Pod CIDR, Service CIDR, LoadBalancer pool — ต้องไม่ชนกับเครือข่ายองค์กร/VPN/cluster อื่น เพราะเปลี่ยนภายหลังยากมาก
</details>

---

➡️ ต่อไป: **Level 78 — Cloud Networking (AWS VPC)**
