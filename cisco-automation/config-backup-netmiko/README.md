# Cisco Automation: Backup all Cisco routers with one Python script (Netmiko)

▶️ **Video:** [Backup All Cisco Routers with One Python Script (Netmiko)](https://youtu.be/4zmEFoAUeWk)
📖 **Article:** [Backup All Cisco Routers with One Python Script](https://networkslearning.com/automation/backup-cisco-routers/)
🎓 **All courses and videos:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Save the running configuration of five Cisco routers and switches with one Python script. Start with one router and one file, then add a list of devices and a loop. Next, make the script carry on when a device is down. Finally, make it check that each backup really holds a configuration before it saves it.

New to Netmiko? Start with [Connect to Cisco routers with Python and Netmiko](../lesson-01-connect-netmiko).

## Topology

```text
   internet (NAT, install only)
        │
   automation 192.0.2.10 (Ubuntu, Python scripts run here)
        │
     mgmt-sw (192.0.2.0/24)
        ├── R1  192.0.2.11
        ├── R2  192.0.2.12
        ├── SW1 192.0.2.21
        ├── SW2 192.0.2.22
        └── SW3 192.0.2.23
```

| File | What it is |
|---|---|
| `cisco-automation-config-backup.yaml` | CML lab: R1, R2 (IOL-XE), SW1-SW3 (IOL-L2-XE), the automation node and mgmt-sw. The four scripts and Netmiko are put on the automation node at first boot. |
| `requirements.txt` | The Netmiko version used in the video |
| `backup_r1.py` | Script 1: save R1's running configuration in a file with the date and time in its name |
| `backup_all.py` | Script 2: the same for five devices, with a list and a loop. It stops if a device is down. |
| `backup_report.py` | Script 3: carry on when a device is down, and report it at the end |
| `backup_checked.py` | Script 4: also check that each configuration is complete before saving it. **Use this one.** |
| `commands.md` | Every command, in order, with the result to expect |

Tested on CML with Cisco IOS XE, Ubuntu, Python 3.12 and Netmiko 4.8.0 (December 2026).

## Steps

1. Import `cisco-automation-config-backup.yaml` into CML and start every node. The automation node needs the internet connector on first boot, to install its packages and Netmiko.
2. Open the console of the automation node and log in as `netlab`.
3. Follow [`commands.md`](commands.md).

## Use it on your own lab

Change the list of devices at the top of `backup_checked.py`, then run it. Every device in the list must accept the same login, with rights to see the running configuration.

## Lab logins

| Login | Password | Starts in |
|---|---|---|
| `netlab` on automation | `NetLab-2026` | Linux shell |
| `cisco` on all five devices | `cisco` | Privilege level 15 |
| `viewer` on all five devices | `ViewOnly-2026` | Privilege level 1 |

> **These logins are for this lab only. Never use `cisco` / `cisco` on a real network.** Netmiko also accepts unknown SSH host keys by default. That is fine in a lab, but on a real network set `ssh_strict` and `system_host_keys` to `True`, so that only known devices are trusted.

> **Look after your backups.** A running configuration contains password hashes. Keep the `backups` folder private and never put it on GitHub.
