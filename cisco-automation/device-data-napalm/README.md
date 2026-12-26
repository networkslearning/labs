# Cisco Automation: Get Cisco device data with Python and NAPALM

▶️ **Video:** Stop Wasting Time on show Commands | Cisco + NAPALM Tutorial (link coming soon)
🎓 **All courses and videos:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Read the hostname, serial number, uptime and interface state from a Cisco router and a Cisco switch, as organised data your script can use straight away. You first see why plain text is hard work for a script, then what a Python dictionary is, and then NAPALM does the reading. Two runs go wrong on purpose, so you can see why they happen and how to fix them.

New to Netmiko? Start with [Connect to Cisco routers with Python and Netmiko](../lesson-01-connect-netmiko).

## Topology

```text
   internet (NAT, install only)
        │
   automation 192.0.2.10 (Ubuntu, Python scripts run here)
        │
     mgmt-sw (192.0.2.0/24)
        ├── R1  192.0.2.11   router
        └── SW1 192.0.2.21   switch
```

This is the same lab as [Configure multiple Cisco devices](../configure-devices-netmiko), with different scripts, so the lab file also has R2, SW2 and SW3. This video doesn't use them.

| File | What it is |
|---|---|
| `cisco-automation-device-data.yaml` | CML lab. The scripts and Netmiko are put on the automation node at first boot. You install NAPALM yourself in step 3. |
| `requirements.txt` | The NAPALM and Netmiko versions used in the video |
| `text_r1.py` | Script 1: read R1 with Netmiko, as plain text |
| `dictionary.py` | Script 2: a small Python dictionary. It doesn't connect to anything. |
| `facts_r1.py` | Script 3: get the facts from R1 with NAPALM |
| `facts_both.py` | Script 4: get the same facts from a router and a switch |
| `interfaces_both.py` | Script 5: script 4, plus which interfaces are up or down |
| `commands.md` | Every command, in order, with the result to expect |

Tested on CML with Cisco IOS XE 26.2.1, Ubuntu 24.04, Python 3.12, NAPALM 5.2.0 and Netmiko 4.8.0 (December 2026).

## Steps

1. Import `cisco-automation-device-data.yaml` into CML and start the nodes. The automation node needs the internet connector, to install its packages on first boot and NAPALM in step 3.
2. Open the console of the automation node and log in as `netlab`.
3. Follow [`commands.md`](commands.md).

## Use it on your own lab

Change the names and addresses in the `devices` list at the top of `facts_both.py` or `interfaces_both.py`. The `ios` driver works with Cisco IOS and IOS XE. Other systems, such as Cisco NX-OS, Arista EOS and Juniper Junos, have their own drivers.

The scripts only read information. They don't change any configuration. They're kept short, so if a device doesn't answer, the script stops with an error. The [config backup lab](../config-backup-netmiko) shows how to catch that.

The model shows as `Unknown` on these virtual devices, because their `show version` has no model number to read. Real equipment normally shows it.

## Lab logins

| Login | Password | Starts in |
|---|---|---|
| `netlab` on automation | `NetLab-2026` | Linux shell |
| `cisco` on every Cisco device | `cisco` | Privilege level 15 |

> **These logins are for this lab only. Never use `cisco` / `cisco` on a real network.** NAPALM and Netmiko also accept unknown SSH host keys by default. That is fine in a lab, but on a real network turn on strict host key checking, so that only known devices are trusted.
