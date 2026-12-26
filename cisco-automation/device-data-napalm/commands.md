# Get Cisco device data: commands, in order

Run these on the automation node. Every script that connects to a device asks for a username and a password. Type `cisco` for both. Nothing shows while you type the password.

## Check that the lab is ready

```bash
cloud-init status --wait
cd ~/automation
source .venv/bin/activate
python tools/start_check.py
```

Every line of the check should say `PASS`, followed by `Ready to start.` Netmiko is already installed in `.venv`.

## 1. Read R1 as text

```bash
cat text_r1.py
python text_r1.py
```

You get the whole `show version` page. To Python, it's one long piece of text.

**The next run fails on purpose.** Ask that text for the hostname. Open the script:

```bash
nano text_r1.py
```

Change the last line **inside the file** to this one. Save with Ctrl+O and Enter, then leave with Ctrl+X.

```python
print(reply["hostname"])
```

Run it again:

```bash
python text_r1.py
```

The last line of the error is the one that matters:

```text
TypeError: string indices must be integers, not 'str'
```

A string is Python's word for text. Python can give you a character by its position, but it can't look anything up by name.

## 2. Try a dictionary

```bash
cat dictionary.py
python dictionary.py
```

```text
192.0.2.11
London
```

Each value was found by its label. Python calls the label a key.

## 3. Get the facts with NAPALM

```bash
pip install napalm==5.2.0
cat facts_r1.py
python facts_r1.py
```

You get one dictionary with a label on every fact. Your serial number and uptime will be different:

```text
{'fqdn': 'R1.lab.local',
 'hostname': 'R1',
 'interface_list': ['Ethernet0/0',
                    'Ethernet0/1',
                    'Ethernet0/2',
                    'Ethernet0/2.10',
                    'Ethernet0/3',
                    'Loopback0'],
 'model': 'Unknown',
 'os_version': 'Linux Software (X86_64BI_LINUX-ADVENTERPRISEK9-M), Version '
               '26.02.1, RELEASE SOFTWARE (fc3)',
 'serial_number': '2039834',
 'uptime': 98580.0,
 'vendor': 'Cisco'}
```

`'model': 'Unknown'` is normal here. These virtual devices have no model number in `show version`.

**The next run fails on purpose too.** Open the script with `nano facts_r1.py` and change the last line to:

```python
print(facts["version"])
```

Run it again:

```bash
python facts_r1.py
```

```text
KeyError: 'version'
```

There's no label with that name. Look at the facts above: the label is `os_version`. Open the file again and change the last line to:

```python
print(facts["os_version"])
```

Run it once more, and you get the software version.

## 4. Read a router and a switch

```bash
cat facts_both.py
python facts_both.py
```

You get the hostname, serial number and uptime of R1, and then of SW1, with the same labels.

## 5. See which interfaces are up

```bash
cat interfaces_both.py
python interfaces_both.py
```

On R1, only Ethernet0/3 is down. On SW1, all four interfaces are up.

Check R1 yourself. If SSH asks whether to continue connecting, type `yes`.

```bash
ssh cisco@192.0.2.11
```

At the `R1#` prompt:

```text
show ip interface brief
exit
```

Ethernet0/3 is `administratively down`, and its line protocol is `down`. That matches the script.

## Start again

```bash
deactivate
cd ~ && bash ~/automation/tools/reset.sh
cd ~/automation && source .venv/bin/activate && python tools/start_check.py
```

It keeps a copy of your files in `~/saved-runs`, then puts the starter files back. NAPALM stays installed, and no Cisco device is touched.
