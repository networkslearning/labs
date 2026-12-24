# Config backup commands, in order

Run these on the automation node.

## 1. Check that the lab is ready

```bash
cloud-init status --wait
cd ~/automation
python3 tools/start_check.py
source .venv/bin/activate
```

Every line of the check should say `PASS`. Netmiko is already installed in `.venv`.

## 2. One router, one backup

```bash
cat backup_r1.py
python backup_r1.py
ls backups
```

It asks for the password, which is `cisco`, then prints the name of the file it saved.

## 3. Five devices, one login

```bash
cat backup_all.py
python backup_all.py
ls backups
```

Log in as `cisco`. It asks once, then saves one file for each device.

## 4. When a device is down

In CML, stop **SW3**. Then run the same script again. **This run fails on purpose.**

```bash
python backup_all.py
ls backups
```

SW1 and SW2 are saved, then the script stops with `NetmikoTimeoutException: TCP connection to device failed`. SW3 didn't answer. R1 and R2 are up, but they come after SW3 in the list, so this run never reaches them.

## 5. Carry on and report

```bash
cat backup_report.py
python backup_report.py
```

SW3 is `unreachable`, the other four are saved, and the report ends with `Saved 4 of 5` and `Check these: SW3`.

## 6. Check what you saved

Leave SW3 off and run the same script as `viewer`, with the password `ViewOnly-2026`. This account can log in, but it can't see the running configuration. **These backups should fail, but the script says they were saved.**

```bash
python backup_report.py
cat "$(ls -t backups/R1_* | head -1)"
```

The report still says `Saved 4 of 5`, but the file holds only `% Invalid input detected at '^' marker.` To Netmiko, the router's error is just text.

The last script checks that each reply finishes with `end` before it saves it:

```bash
cat backup_checked.py
python backup_checked.py
```

Log in as `viewer` first. It prints `not a complete configuration` for the four devices that answer, and `Saved 0 of 5`. Then run it again as `cisco`: it prints `Saved 4 of 5`, and only SW3 is left to check.

The check tells you that a configuration is complete, not that it's the right one. Open a backup now and then and read it.

On a switch in VTP server mode, the VLANs are kept in `vlan.dat` and don't appear in the running configuration.

## 7. Check your results

```bash
python tools/pass_check.py
```

Every line should say `PASS`.

To start again, run `bash tools/reset.sh`. It keeps a copy of your files in `~/saved-runs`. Then start SW3 again in CML.
