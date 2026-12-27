# Cisco Automation: Roll back Cisco config changes with Python and NAPALM

▶️ **Video:** Stop Breaking Your Network: Rollback with Python & NAPALM (link coming soon)
🎓 **All courses and videos:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Change a Cisco router with Python, see what will change before you commit, and undo it when something goes wrong. You break OSPF on purpose, roll it back with one short script, and then let a script check OSPF and roll back by itself. At the end you replace the whole configuration with a saved copy.

New to NAPALM? Start with [Get Cisco device data](../device-data-napalm).

## Topology

```text
   internet (NAT, install only)
        │
   automation 192.0.2.10 (Ubuntu, Python scripts run here)
        │
     mgmt-sw (192.0.2.0/24)
        ├── R1  192.0.2.11   the router we change ──┐
        └── R2  192.0.2.12   OSPF neighbor of R1  ──┘ 10.0.12.0/30
```

The lab file also has SW1, SW2 and SW3 from the earlier labs. This video doesn't use them.

| File | What it is |
|---|---|
| `cisco-automation-config-rollback.yaml` | CML lab. The scripts, NAPALM and Netmiko are put on the automation node at first boot. |
| `requirements.txt` | The NAPALM and Netmiko versions used in the video |
| `syslog.txt` | Change 1: a log server, and a description on a spare port |
| `passive.txt` | Change 2: the one that breaks OSPF |
| `change_r1.py` | Script 1: show what a file would change, then commit or discard it |
| `rollback_r1.py` | Script 2: go back to the configuration from before the last commit |
| `checked_r1.py` | Script 3: commit, check OSPF, and roll back if it's down |
| `save_r1.py` | Script 4: save the whole running configuration in `r1_good.txt` |
| `replace_r1.py` | Script 5: replace the whole configuration with `r1_good.txt` |
| `commands.md` | Every command, in order, with the result to expect |

The scripts were tested in CML with Cisco IOS XE 26.2.1, Ubuntu 24.04, Python 3.12, NAPALM 5.2.0 and Netmiko 4.8.0 (December 2026).

## Steps

1. Import `cisco-automation-config-rollback.yaml` into CML and start the nodes. The automation node needs the internet connector, to install its packages on first boot.
2. Open the console of the automation node and log in as `netlab`.
3. Follow [`commands.md`](commands.md).

## Before you use it on your own network

- **These scripts change the configuration, and save it.** Practise in a lab first, and use a maintenance window on a real network.
- The router needs `ip scp server enable`, and the user needs privilege level 15. A replace also needs `archive` with a `path`. This virtual router calls its storage `unix:`. Most real routers use `flash:`.
- **You only have one step back.** The next commit writes over the rollback copy. A rollback also removes anything that somebody else changed after your commit.
- **A replace removes everything that isn't in your file.** Without the login or the management address, you can lock yourself out. Use a complete copy, saved from the same router.
- `checked_r1.py` looks for one OSPF neighbor in the FULL state, because R1 has only one. With more neighbors, check each one.
- Keep `r1_good.txt` somewhere safe. It can hold passwords and keys.
- The `ios` driver is for Cisco IOS and IOS XE. IOS XR has its own commit, and its own `commit confirmed`.

## Lab logins

| Login | Password | Starts in |
|---|---|---|
| `netlab` on automation | `NetLab-2026` | Linux shell |
| `cisco` on every Cisco device | `cisco` | Privilege level 15 |

> **These logins are for this lab only. Never use `cisco` / `cisco` on a real network.** NAPALM and Netmiko also accept unknown SSH host keys by default. That is fine in a lab, but on a real network turn on strict host key checking, so that only known devices are trusted.
