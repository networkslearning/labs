# Configure a router: commands, in order

Run these on the automation node. The password the scripts ask for is `cisco`, and nothing shows while you type it.

## Check that the lab is ready

```bash
cloud-init status --wait
cd ~/automation
python3 tools/start_check.py
source .venv/bin/activate
```

Every line of the check should say `PASS`. Netmiko is already installed in `.venv`.

## 1. Set up an interface

```bash
cat config_set_r1.py
python config_set_r1.py
```

The reply shows `configure terminal`, the four commands and `end`. Below it is Ethernet0/3 with its description and address. If R1 had refused a command, the message would be in this reply.

## 2. Try send_command

**This run fails on purpose.** The script logs in, then waits for about 10 seconds.

```bash
cat send_command_r1.py
python send_command_r1.py
```

It stops with `ReadTimeout` and `Pattern not detected: 'R1\\(config\\)\\#' in output.` Netmiko was waiting for the prompt `R1(config)#`, but after the interface command R1 shows `R1(config-if)#`.

Use `send_command` to read from a router, and `send_config_set` to configure it.

## 3. Save the change

```bash
cat config_save_r1.py
python config_save_r1.py
```

The last line is `description Printers, first floor`. It comes from the startup configuration, so the change is still there after a reload.

## 4. Replace the NTP server

**The first run goes wrong on purpose, with no error.** Compare the first line of the output with the last two.

```bash
cat new_ntp.txt
cat config_file_r1.py
python config_file_r1.py
```

R1 had one NTP server, `192.0.2.99`. Now it has two, because `ntp server` adds a server and doesn't replace the old one.

Add the line that removes the old server, then run the same script again:

```bash
printf 'no ntp server 192.0.2.99\nntp server 192.0.2.10\n' > new_ntp.txt
cat new_ntp.txt
python config_file_r1.py
```

Only `ntp server 192.0.2.10` is left on the last line.

R1 also prints a long `SECURITY WARNING`, because NTP authentication isn't set up. It's only a warning, and R1 accepts the command.

## 5. Run it from any folder

**The first run fails on purpose.** It's the script that has just worked, started from the home folder.

```bash
cd ~
python automation/config_file_r1.py
```

It ends with `FileNotFoundError: [Errno 2] No such file or directory: 'new_ntp.txt'`. Python looked in the folder you're in, not in the script's folder.

The last script finds the file next to itself. Stay in the home folder:

```bash
cat automation/config_anywhere_r1.py
python automation/config_anywhere_r1.py
```

The last line is `ntp server 192.0.2.10`. R1 also says `%NTP: unrecognized server/peer`, because the old server was already removed in step 4. That's normal here.

## Check your results

```bash
cd ~/automation
python tools/pass_check.py
```

Every line should say `PASS`, followed by `Lab passed.`

To start again:

```bash
deactivate
cd ~ && bash ~/automation/tools/reset.sh
cd ~/automation && python3 tools/start_check.py
```

It keeps a copy of your files in `~/saved-runs`, then puts R1 and the starter files back.
