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
