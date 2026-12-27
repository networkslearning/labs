# Roll back Cisco config changes: commands, in order

Run these on the automation node, unless the text says **On R1**. Every script asks for a username and a password. Type `cisco` for both. Nothing shows while you type the password. If SSH asks whether to continue connecting, type `yes`.

## 1. Check that the lab is ready

```bash
cloud-init status --wait
cd ~/automation
source .venv/bin/activate
python tools/start_check.py
```

Every line should say `PASS`, followed by `Ready to start.`

## 2. Let R1 accept files

```bash
python change_r1.py
```

Answer `syslog.txt`, `cisco` and `cisco`. **This run fails on purpose.** The last line of the error is the one that matters:

```text
SCP file transfers are not enabled. Configure 'ip scp server enable' on the device.
```

NAPALM copies your file to the router with SCP, and R1 doesn't allow that yet. Log in to R1:

```bash
ssh cisco@192.0.2.11
```

**On R1:**

```text
configure terminal
ip scp server enable
end
exit
```

## 3. Look first, then commit

```bash
cat syslog.txt
python change_r1.py
```

Give the same answers. A plus sign means that the line would be added:

```text
+logging host 192.0.2.10
+interface Ethernet0/3
+ description Spare port
```

Type `no`, and you get `Discarded.` Run it again, type `yes`, and you get `Committed, and saved.` Check it on the router:

```bash
ssh cisco@192.0.2.11 "show running-config interface Ethernet0/3"
```

## 4. Break OSPF

```bash
ssh cisco@192.0.2.11 "show ip ospf neighbor"
```

The adjacency with R2 (10.255.0.2) is in the FULL state. Now commit the other file:

```bash
python change_r1.py
```

Answer `passive.txt`, `cisco`, `cisco` and `yes`. There's no error and no warning. Look again:

```bash
ssh cisco@192.0.2.11 "show ip ospf neighbor"
```

**The list is empty on purpose.** The change made every interface passive, including the link to R2.

## 5. Roll it back

```bash
python rollback_r1.py
ssh cisco@192.0.2.11 "show ip ospf neighbor"
```

You get `Rolled back, and saved.`, and the adjacency goes back to the FULL state. If it isn't there yet, wait a few seconds and check again.

## 6. Let the script check OSPF

```bash
python checked_r1.py
```

Answer `passive.txt`, `cisco`, `cisco` and `yes`. The script waits 45 seconds, sees that OSPF is down, and rolls back by itself.

Now fix the change. Open the file:

```bash
nano passive.txt
```

Add this line at the bottom, **inside the file**. Keep the space at the start. Save with Ctrl+O and Enter, then leave with Ctrl+X.

```text
 no passive-interface Ethernet0/1
```

Run it again with the same answers:

```bash
python checked_r1.py
```

NAPALM shows a minus sign in front of any command that starts with `no`. The command is still sent. This time you get `OSPF is still up. Keeping the change.`

## 7. Put back a whole configuration

A replace needs the archive feature. Turn it on before you save the good copy, so that it's in the file too.

```bash
ssh cisco@192.0.2.11
```

**On R1:**

```text
configure terminal
archive
path unix:r1-backup
end
exit
```

Save the good copy, and log in to R1 again:

```bash
python save_r1.py
ssh cisco@192.0.2.11
```

**On R1**, make a mess:

```text
configure terminal
no router ospf 1
interface Loopback99
description Test
end
exit
```

Put the good copy back:

```bash
python replace_r1.py
```

Lines with a plus will be put back, and lines with a minus will be removed. Type `yes`, and you get `Replaced, and saved.` Check it:

```bash
ssh cisco@192.0.2.11 "show ip ospf neighbor"
ssh cisco@192.0.2.11 "show ip interface brief"
```

The adjacency with R2 is in the FULL state again, and Loopback99 is gone.

## Start again

```bash
bash ~/automation/tools/reset.sh
cd ~/automation && source .venv/bin/activate && python tools/start_check.py
```

It puts R1 back to its starting point, keeps a copy of your files in `~/saved-runs`, and puts the starter files back.
