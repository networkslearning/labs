# CCNA AI Lesson 8: Ansible lab (CCNA 5.5)

▶️ **Video:** [Ansible Explained for CCNA: Inventory, Playbooks, Real Lab](https://youtu.be/7smnx_MjYqU) (premieres 28 December 2026)
📖 **Article:** on [networkslearning.com](https://networkslearning.com) (link coming soon)
🎓 **Full course playlist:** https://youtube.com/playlist?list=PLfbnAkE0WQOw

Use Ansible from a Linux control node to run show commands on two routers, then add VLAN 30 to three switches with check mode, a real run and a second run that changes nothing (idempotency). Finally, catch a made-up module in an AI-written playbook with `--syntax-check`.

## Topology

```text
                 automation 192.0.2.10 (Ubuntu, Ansible control node)
                          │
   internet ── (install only)        mgmt-sw (192.0.2.0/24)
                          │
   R1 192.0.2.11   R2 192.0.2.12   SW1 192.0.2.21   SW2 192.0.2.22   SW3 192.0.2.23
```

SW3 already has VLAN 30, so it reports `ok` while SW1 and SW2 report `changed`.

| File | What it is |
|---|---|
| `ccna-ai-l8-ansible.yaml` | CML lab: R1, R2 (IOL-XE), SW1-SW3 (IOL-L2-XE), the automation node and mgmt-sw. Ansible and the files below are installed on first boot. |
| `ansible/inventory.yml` | The inventory: groups `routers` and `switches`, with each `ansible_host` |
| `ansible/group_vars/all.yml` | Lab-only password, kept out of the inventory |
| `ansible/ansible.cfg` | Points Ansible at the inventory and turns off host key checking (lab only) |
| `ansible/show-commands.yml` | Playbook 1: `ios_command` runs `show ip interface brief` on the routers |
| `ansible/add-vlan.yml` | Playbook 2: `ios_config` adds VLAN 30 named USERS on the switches |
| `ansible/ai-playbook.yml` | The AI-written playbook, with an invented module, for the syntax check |
| `commands.md` | Every command used in the video, in order |

Tested on CML with ansible-core 2.16, cisco.ios 5.3.0 and ansible.netcommon 5.3.0 (December 2026).

## Steps

1. Import `ccna-ai-l8-ansible.yaml` into CML and start it. The automation node needs the internet connector once, to install Ansible on first boot.
2. Log in to the automation node as `netlab`, then `cd ~/ansible`.
3. Follow [`commands.md`](commands.md).

> Lab passwords only (devices `admin` / `NetLab-2026`, automation node `netlab` / `NetLab-2026`). Use your own strong credentials, and Ansible Vault, on a real network.
