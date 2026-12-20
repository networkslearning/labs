# CCNA AI Lesson 6: SNMP lab (CCNA 5.4)

▶️ **Video:** SNMP Explained for CCNA: Get, Traps, v2c vs v3 (link coming soon)
📖 **Article:** on [networkslearning.com](https://networkslearning.com) (link coming soon)
🎓 **Full course playlist:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Poll a Cisco IOS XE router from a Linux management station, catch linkDown and linkUp traps, then move from SNMPv2c to SNMPv3 authPriv.

## Topology

```text
 R1 E0/0 ── 10.1.2.0/24 (OSPF area 0) ── E0/0 R2
 R1 E0/1 ── 192.0.2.0/24 ── NMS (Ubuntu 24.04, net-snmp) 192.0.2.50
```

| File | What it is |
|---|---|
| `ccna-ai-l6-snmp.yaml` | CML lab: R1 and R2 (IOL-XE 26.2) and the NMS, pre-configured with OSPF |
| `commands.md` | Every command used in the video, in order |

Tested on CML with IOL-XE 26.2 and Ubuntu 24.04 (December 2026).

## Steps

1. Import `ccna-ai-l6-snmp.yaml` into CML and start it.
2. On R1, check OSPF and reachability: `show ip ospf neighbor`, `ping 192.0.2.50`.
3. Follow [`commands.md`](commands.md): SNMPv2c, polling, traps, SNMPv3 authPriv, then clean-up.

> Lab passwords only (NMS login `cisco` / `cisco`, SNMPv3 keys `Auth-Pass-1` / `Priv-Pass-1`). Use your own strong credentials on a real network.
