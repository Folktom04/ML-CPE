---
name: netcollect
description: Use, extend or test netcollect (Network-Roadmap/tools/netcollect) — the Python tool that collects data from Cisco/FortiGate/Palo Alto/REST devices over SSH/API in one run, discovers devices on a LAN via SNMP (name, model, serial, version, CDP/LLDP crawl, Excel/CSV, auto inventory.yaml) and ships a simulated LAN lab. Use for "กวาดข้อมูล", "หา serial", "discover", "inventory", "lab จำลอง", adding a vendor/check, or fixing its tests.
---

# netcollect

Location: `Network-Roadmap/tools/netcollect/` · docs: `README.md` (collect), `DISCOVER.md` (SNMP discovery), `LAB.md` (simulated LAN).

```bash
cd Network-Roadmap/tools/netcollect
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python -m pytest -q                                    # all tests must pass (44 at last count)

python -m netcollect list    -i inventory.example.yaml
python -m netcollect collect -i inventory.example.yaml --mock          # no network needed
python -m netcollect collect -i inventory.yaml --tag site=CNX --platform fortigate --device fgt-hq --raw -w 20 --thresholds thresholds.example.yaml
python -m netcollect discover --mock --subnet 10.0.10.0/24 --seed 10.0.10.2 --ping --arp
python -m netcollect discover --snmp-version 3 --subnet 10.0.10.0/24 --seed 10.0.10.2 --max-hops 3 --inventory-out inventory.yaml
python -m netcollect lab selftest                       # 9 fake devices: SNMP, Cisco SSH, FortiGate/PA HTTPS API → discover → collect
python -m netcollect lab start   # then discover --snmp-version 3 --snmp-port 1161 … / collect -i lab-run/inventory.yaml
```

Secrets only from environment variables (names set in inventory, e.g. `FGT_HQ_TOKEN`, `SNMP_COMMUNITY`, `SNMP_USER`/`SNMP_AUTH_PASS`/`SNMP_PRIV_PASS`) — never in YAML, code, logs or commits.

## Layout
- `netcollect/model.py` (data classes), `inventory.py` (YAML + groups/defaults + env secrets), `transport.py` (requests/netmiko), `runner.py` (thread pool), `checks.py` (health thresholds), `report.py` (JSON/CSV/xlsx), `cli.py`.
- `collectors/`: `base.py`, `cisco.py` (Netmiko + ntc-templates TextFSM), `fortigate.py`, `paloalto.py`, `rest.py`, `probe.py`; sample outputs in `fixtures/*.json` used by `--mock` and tests.
- `discovery/`: `snmp.py` (pysnmp 7 asyncio: `get_cmd`, `bulk_walk_cmd`, `lookupMib=False`), `mibs.py` (SNMPv2-MIB, ENTITY-MIB serial/model, LLDP-MIB, CDP-MIB, ARP), `engine.py` (sweep + crawl), `output.py` (devices.csv/xlsx, inventory.yaml).
- `lab/`: `topology.yaml`, `snmp_agent.py`, `ssh_server.py` (paramiko, Cisco-like CLI from `cli_outputs.py`), `api_server.py` (HTTPS FortiGate/PA APIs), `certs.py` (lab CA via cryptography), `selftest.py`. Devices bind 127.0.10.x (Linux loopback; macOS needs `lab aliases`).

## Gotchas already solved (don't regress)
- ntc-templates field names: `bgp_neighbor`, `neighbor_as`, `virtual_ip_address` (check the template, not guesses).
- Lab certs need SubjectKeyIdentifier/AuthorityKeyIdentifier (Python 3.13 strict verification).
- SNMP: compare numeric OIDs (`lookupMib=False`), not MIB-resolved names.
- Crawl: `--max-hops 0` = read neighbours but don't follow; dedupe a device reached via several IPs (by sysName/serial).
- Sweep > 1024 addresses requires `--allow-large`; `--exclude` never queried.

## Adding a vendor / data item
New collector in `collectors/` (subclass base), register platform, add fixture JSON for `--mock`, add a test in `tests/test_netcollect.py`, document the command mapping table in README.md (manual command ↔ what netcollect calls), and add a lab device if feasible.

⚠️ Scanning/discovery only on networks you own or are authorized to scan — keep that warning in docs and examples.
