# Lesson 8 commands, in order

Run these on the automation node, in `~/ansible`.

## 1. Look at the files

```bash
ls -l
cat -n inventory.yml
cat -n show-commands.yml
```

## 2. Show commands

Ad hoc, with no playbook:

```bash
ansible routers -m cisco.ios.ios_command -a "commands='show ip interface brief'"
```

The same thing as a playbook:

```bash
ansible-playbook show-commands.yml
```

## 3. Configuration commands

```bash
cat -n add-vlan.yml
ansible-playbook add-vlan.yml --check   # check mode: nothing is sent
ansible-playbook add-vlan.yml           # SW1 and SW2 changed, SW3 ok
ansible-playbook add-vlan.yml           # run again: changed=0 everywhere (idempotency)
```

Check on the device itself (SW1 console):

```text
SW1# show vlan brief
```

## 4. Check an AI-written playbook

```bash
cat -n ai-playbook.yml
ansible-playbook ai-playbook.yml --syntax-check
```

It fails with `couldn't resolve module/action 'cisco.ios.ios_vlan_create'`, because that module doesn't exist. `add-vlan.yml` shows the working version.
