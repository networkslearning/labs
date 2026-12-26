# Configure five devices: commands, in order

Run these on the automation node. Every script asks for a username and a password. Type `cisco` for both. Nothing shows while you type the password.

## Check that the lab is ready

```bash
cloud-init status --wait
cd ~/automation
source .venv/bin/activate
python tools/start_check.py
```

Every line of the check should say `PASS`, followed by `Ready to start.` Netmiko is already installed in `.venv`.

## 1. Send the same commands to five devices

**This run goes wrong on purpose, with no error.** The file says `sever` instead of `server`. See whether the script notices.

```bash
cat all.txt
cat config_all.py
python config_all.py
```

It reports `Configured 5 of 5`. Now look at SW1 yourself. If SSH asks whether to continue connecting, type `yes`.

```bash
ssh cisco@192.0.2.21
```

At the `SW1#` prompt:

```text
show running-config | include ^ntp
```

Only `ntp source Ethernet0/0` is there. Type the mistake by hand to see why:

```text
configure terminal
ntp sever 192.0.2.10
end
exit
```

SW1 answers `% Invalid input detected at '^' marker.` Every device said this to the script too, but the script never looked at the reply. "Configured" only meant "sent".

## 2. Stop on a rejected command

**The first run fails on purpose,** because the mistake is still in the file.

```bash
cat config_stop.py
python config_stop.py
```

```text
R1: command rejected, stopping here
Invalid input detected at command: ntp sever 192.0.2.10, matched error: % Invalid

Configured 0 of 5
Check these: R1
```

The script stopped at the first device and left the others alone. It didn't undo anything, so R1 still has the first command.

Correct the file, then run the same script again:

```bash
sed -i 's/sever/server/' all.txt
cat all.txt
python config_stop.py
```

`sed` replaces `sever` with `server`, and `-i` saves the change in the file. You can also edit the file with `nano all.txt`.

It reports `Configured 5 of 5`, and this time no command was rejected.

## 3. Different commands for each site

```bash
cat site_a.txt site_b.txt
cat config_sites.py
python config_sites.py
```

It reports `Configured 5 of 5`. London has GMT, and Paris has CET.

## 4. Check, then save

**The first run fails on purpose for the Paris devices.** Look for the word `missing`.

```bash
cat config_checked.py
python config_checked.py
```

R1 and SW1 are checked and saved. R2, SW2 and SW3 say `not saved, missing: clock timezone CET 1`. See what R2 really has:

```bash
ssh cisco@192.0.2.12
```

At the `R2#` prompt:

```text
show running-config | include ^clock
exit
```

R2 shows `clock timezone CET 1 0`. We left out the minutes, so R2 filled in a zero. The time zone is right, but the text isn't the same as ours.

Correct the file, then run it again:

```bash
sed -i 's/CET 1$/CET 1 0/' site_b.txt
cat site_b.txt
python config_checked.py
```

All five devices say `checked and saved`.

## Check your results

```bash
python tools/pass_check.py
```

Every line should say `PASS`, followed by `Lab passed.`

To see the clocks, log in to SW1 (`ssh cisco@192.0.2.21`) and then SW2 (`ssh cisco@192.0.2.22`), and run:

```text
show ntp associations
show clock
exit
```

SW2 should be one hour ahead of SW1. The two stars mean different things. In `show ntp associations`, a star next to `192.0.2.10` means the device has chosen that server. In `show clock`, a star before the time means the clock isn't synchronised yet, and it can take several minutes to go away.

To start again:

```bash
deactivate
cd ~ && bash ~/automation/tools/reset.sh
cd ~/automation && source .venv/bin/activate && python tools/start_check.py
```

It keeps a copy of your files in `~/saved-runs`, then puts the five devices and the starter files back.
