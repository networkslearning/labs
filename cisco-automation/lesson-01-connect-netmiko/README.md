# Cisco Automation Lesson 1: Connect to Cisco routers with Python and Netmiko

▶️ **Video:** [Connect to Cisco Routers with Python & Netmiko (Step by Step)](https://youtu.be/K6fZU0zehpE)
📖 **Article:** [Python Netmiko: Connect to Cisco Routers](https://networkslearning.com/automation/python-netmiko/)
🎓 **All courses and lessons:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Log in to a Cisco router by hand, then do the same job in Python with Netmiko: connect, log in, send a command and read the reply. Next, save three show commands to three files. Finally, use a session log to find out why a script finished without getting what you asked for, and fix it with the enable secret. No Python experience needed.

## Topology

```text
   internet (NAT, install only)
        │
   automation 192.0.2.10 (Ubuntu, Python scripts run here)
        │
     mgmt-sw (192.0.2.0/24)
        ├── R1 192.0.2.11 ──┐
        │                   │ OSPF area 0, 10.0.12.0/30
        └── R2 192.0.2.12 ──┘
```

The lab file also contains three switches (SW1 to SW3). This lesson doesn't use them, so leave them stopped.

| File | What it is |
|---|---|
| `cisco-automation-connect-netmiko.yaml` | CML lab: R1, R2 (IOL-XE), SW1-SW3 (IOL-L2-XE), the automation node and mgmt-sw. The first three scripts are put on the automation node at first boot. |
| `requirements.txt` | The Netmiko version used in the video |
| `connect_r1.py` | Script 1: connect to R1, send `show ip interface brief` and print the reply |
| `show_r1.py` | Script 2: send three show commands and save each reply in its own file |
| `viewer_r1.py` | Script 3: log in as a low-privilege user, with a session log |
| `viewer_enable_r1.py` | Script 4: the same user, plus the enable secret, so `show running-config` works |
| `commands.md` | Every command, in order, with the result to expect |

Tested on CML with IOS XE 26.2.1, Ubuntu 24.04, Python 3.12.3 and Netmiko 4.8.0 (December 2026).

## Steps

1. Import `cisco-automation-connect-netmiko.yaml` into CML. Start R1, R2, automation, mgmt-sw and internet. The automation node needs the internet connector to install its packages on first boot, and again when you install Netmiko.
2. Open the console of the automation node, log in as `netlab`, and wait for `cloud-init status --wait` to say `done`.
3. Follow [`commands.md`](commands.md).

## Lab logins

| Login | Password | Starts in |
|---|---|---|
| `netlab` on automation | `NetLab-2026` | Linux shell |
| `cisco` on R1 and R2 | `cisco` | Privileged EXEC mode, `R1#` |
| `viewer` on R1 | `ViewOnly-2026` | User EXEC mode, `R1>` |
| Enable secret on R1 | `Enable-2026` | |

> **These logins are for this lab only. Never use `cisco` / `cisco` on a real network.** Netmiko also accepts unknown SSH host keys by default. That is fine in a lab, but on a real network set `ssh_strict` and `system_host_keys` to `True`, so that only known devices are trusted.
