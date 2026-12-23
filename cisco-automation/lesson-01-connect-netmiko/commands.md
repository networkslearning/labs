# Lesson 1 commands, in order

Run these on the automation node.

## 1. Check that the lab is ready

```bash
cloud-init status --wait
cd ~/automation
python3 tools/start_check.py
```

Every line should say `PASS`.

## 2. Do the job by hand

```bash
ssh cisco@192.0.2.11
```

```text
R1# show ip interface brief
R1# exit
```

Four actions: connect, log in, send a command, read the reply. The first script does the same four.

Ethernet0/2 on R1 is down because it leads to a switch this lesson doesn't use.

## 3. Create the virtual environment and install Netmiko

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install netmiko==4.8.0
pip show netmiko
```

`pip install -r requirements.txt` installs the same version. Nothing after this step needs the internet connector.

## 4. Line by line in Python

Type `python` to start it, then enter these one at a time. The password is `cisco`.

```python
from getpass import getpass
from netmiko import ConnectHandler
password = getpass()
connection = ConnectHandler(device_type="cisco_ios", host="192.0.2.11", username="cisco", password=password)
connection.find_prompt()
reply = connection.send_command("show ip interface brief")
reply
print(reply)
connection.disconnect()
exit()
```

`find_prompt()` returns `'R1#'`. Typing `reply` shows the raw text on one line, and `print(reply)` shows it as the usual table.

## 5. The first script

```bash
cat connect_r1.py
python connect_r1.py
```

It asks for the password, then prints `Connected to: R1#` and the interface list.

Now see how the two common errors differ. First, run it again and type a wrong password:

```bash
python connect_r1.py
```

It ends with `NetmikoAuthenticationException`: R1 answered, but refused the login.

Then try an address that doesn't exist, with the correct password:

```bash
sed 's/192.0.2.11/192.0.2.99/' connect_r1.py > /tmp/wrong_address.py
python /tmp/wrong_address.py
```

It ends with `NetmikoTimeoutException`: no SSH connection was made at all.

## 6. Three commands, three files

```bash
cat show_r1.py
python show_r1.py
ls output
cat output/R1-show-ip-ospf-neighbor.txt
```

The OSPF adjacency with R2 is in the FULL state. It shows as `FULL/  -` because a point-to-point link has no designated router.

## 7. The quiet failure

```bash
cat viewer_r1.py
python viewer_r1.py
cat logs/viewer.log
```

`show ip interface brief` works, but `show running-config` comes back as `% Invalid input detected at '^' marker.` Python doesn't stop, because the router's error is only text to Netmiko. The log shows why: the prompt is `R1>`, so the session is in user EXEC mode.

## 8. Fix it with the enable secret

This script isn't on the automation node yet. Paste the whole block, including the last `EOF`, to create it:

```bash
cat > viewer_enable_r1.py << 'EOF'
from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler

# Make folders for the session log and the result
Path("logs").mkdir(exist_ok=True)
Path("output").mkdir(exist_ok=True)

# Same account, plus the enable secret
r1 = {
    "device_type": "cisco_ios",
    "host": "192.0.2.11",
    "username": "viewer",
    "password": getpass("Password for viewer: "),
    "secret": getpass("Enable secret: "),
    "session_log": "logs/viewer-enable.log",
}

with ConnectHandler(**r1) as connection:
    print("Before:", connection.find_prompt())

    # Move to privileged EXEC mode
    connection.enable()
    print("After: ", connection.find_prompt())

    # The command that was refused before
    config = connection.send_command("show running-config")
    Path("output/R1-running-config.txt").write_text(config + "\n")

print("Saved R1-running-config.txt")
EOF
```

Then run it:

```bash
python viewer_enable_r1.py
```

It prints `Before: R1>`, then `After:  R1#`, and saves the running config in `output/`.

> A saved running config contains password hashes. Don't publish that file.

## 9. Check your results

```bash
python tools/pass_check.py
```

Every line should say `PASS`.
