# Cisco Automation: Configure a Cisco router with Python (Netmiko)

▶️ **Video:** Configure a Cisco Router with Python (Netmiko Step by Step) (link coming soon)
🎓 **All courses and videos:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Configure a Cisco router with Python, one small step at a time. Set up a new interface, save the change, and replace an old NTP server with commands from a text file. Three runs go wrong on purpose, so you can see why they happen and how to fix them.

New to Netmiko? Start with [Connect to Cisco routers with Python and Netmiko](../lesson-01-connect-netmiko). Before you change a real router, take a backup with the [config backup script](../config-backup-netmiko).

## Topology

```text
   internet (NAT, install only)
        │
   automation 192.0.2.10 (Ubuntu, Python scripts run here, new NTP server)
        │
     mgmt-sw (192.0.2.0/24)
        ├── R1  192.0.2.11   ← the router you change
        ├── R2  192.0.2.12
        ├── SW1 192.0.2.21
        ├── SW2 192.0.2.22
        └── SW3 192.0.2.23
```

Only R1 and the automation node are used here. The start check also tests the other four devices, so start every node.

| File | What it is |
|---|---|
| `cisco-automation-configure-router.yaml` | CML lab: R1, R2 (IOL-XE), SW1-SW3 (IOL-L2-XE), the automation node and mgmt-sw. The five scripts and Netmiko are put on the automation node at first boot. |
| `requirements.txt` | The Netmiko version used in the video |
| `config_set_r1.py` | Script 1: send a list of commands with `send_config_set`, and read the router's reply |
| `send_command_r1.py` | Script 2: the same kind of change with `send_command`. **It fails on purpose.** |
| `config_save_r1.py` | Script 3: script 1, plus saving the configuration and checking that it was saved |
| `config_file_r1.py` | Script 4: send the commands from a text file with `send_config_from_file` |
| `config_anywhere_r1.py` | Script 5: script 4, but it works from any folder. **Use this one.** |
| `new_ntp.txt` | The commands that scripts 4 and 5 send. You add a line to it in step 4. |
| `commands.md` | Every command, in order, with the result to expect |

Tested on CML with Cisco IOS XE 26.2.1, Ubuntu 24.04, Python 3.12 and Netmiko 4.8.0 (December 2026).

## Steps

1. Import `cisco-automation-configure-router.yaml` into CML and start every node. The automation node needs the internet connector on first boot, to install its packages and Netmiko.
2. Open the console of the automation node and log in as `netlab`.
3. Follow [`commands.md`](commands.md).

## Use it on your own lab

Change the address and username at the top of `config_anywhere_r1.py`, put your own commands in `new_ntp.txt`, then run it. Some commands replace the old setting, and some add to it. For the ones that add, such as `ntp server`, remove the old line with `no`.

## Lab logins

| Login | Password | Starts in |
|---|---|---|
| `netlab` on automation | `NetLab-2026` | Linux shell |
| `cisco` on all five devices | `cisco` | Privilege level 15 |

> **These logins are for this lab only. Never use `cisco` / `cisco` on a real network.** Netmiko also accepts unknown SSH host keys by default. That is fine in a lab, but on a real network set `ssh_strict` and `system_host_keys` to `True`, so that only known devices are trusted.
