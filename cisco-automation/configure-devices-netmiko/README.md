# Cisco Automation: Configure multiple Cisco devices with one Python script (Netmiko)

▶️ **Video:** Configure Multiple Cisco Devices with One Python Script (Netmiko) (link coming soon)
🎓 **All courses and videos:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Configure five Cisco routers and switches with one Python script, one small block at a time. Every device gets the same NTP server, each site gets its own time zone, and nothing is saved until it has been checked. Three runs go wrong on purpose, so you can see why they happen and how to fix them.

New to Netmiko? Start with [Connect to Cisco routers with Python and Netmiko](../lesson-01-connect-netmiko). Before you change real devices, take a backup with the [config backup script](../config-backup-netmiko).

## Topology

```text
   internet (NAT, install only)
        │
   automation 192.0.2.10 (Ubuntu, Python scripts run here, NTP server)
        │
     mgmt-sw (192.0.2.0/24)
        ├── R1  192.0.2.11   site A, London
        ├── SW1 192.0.2.21   site A, London
        ├── R2  192.0.2.12   site B, Paris
        ├── SW2 192.0.2.22   site B, Paris
        └── SW3 192.0.2.23   site B, Paris
```

| File | What it is |
|---|---|
| `cisco-automation-five-devices.yaml` | CML lab: R1, R2 (IOL-XE), SW1-SW3 (IOL-L2-XE), the automation node and mgmt-sw. The scripts, the text files and Netmiko are put on the automation node at first boot. |
| `requirements.txt` | The Netmiko version used in the video |
| `config_all.py` | Script 1: send the same commands to every device. **It reports success even when a command was rejected.** |
| `config_stop.py` | Script 2: script 1, but it stops at the first rejected command |
| `config_sites.py` | Script 3: script 2, plus different commands for each site |
| `config_checked.py` | Script 4: script 3, plus a check of the running configuration before saving. **Use this one.** |
| `all.txt` | The commands for every device. **It has a spelling mistake on purpose.** You fix it in step 2. |
| `site_a.txt`, `site_b.txt` | The time zone for each site. You correct `site_b.txt` in step 4. |
| `commands.md` | Every command, in order, with the result to expect |

Tested on CML with Cisco IOS XE 26.2.1, Ubuntu 24.04, Python 3.12 and Netmiko 4.8.0 (December 2026).

## Steps

1. Import `cisco-automation-five-devices.yaml` into CML and start every node. The automation node needs the internet connector on first boot, to install its packages and Netmiko.
2. Open the console of the automation node and log in as `netlab`.
3. Follow [`commands.md`](commands.md).

## Use it on your own lab

Change the names, addresses and sites in the `devices` list at the top of `config_checked.py`. Put the commands for every device in `all.txt`, and the commands for each site in `site_a.txt` and `site_b.txt`.

Write each command in full, exactly as it appears in `show running-config`, because the script compares whole lines. Indented lines, such as the ones under an interface, need their leading space in the text file. Commands that start with `no` usually don't appear in the running configuration at all, so the script reports them as missing.

When a command is rejected, the script stops, but it doesn't undo anything. The commands before the mistake are already in the running configuration of that device.

## Lab logins

| Login | Password | Starts in |
|---|---|---|
| `netlab` on automation | `NetLab-2026` | Linux shell |
| `cisco` on all five devices | `cisco` | Privilege level 15 |

> **These logins are for this lab only. Never use `cisco` / `cisco` on a real network.** Netmiko also accepts unknown SSH host keys by default. That is fine in a lab, but on a real network set `ssh_strict` and `system_host_keys` to `True`, so that only known devices are trusted.
