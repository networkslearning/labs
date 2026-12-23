from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler

# The commands we want, in order
commands = [
    "show version",
    "show ip interface brief",
    "show ip ospf neighbor",
]

# Describe the router, and how we log in
r1 = {
    "device_type": "cisco_ios",
    "host": "192.0.2.11",
    "username": "cisco",
    "password": getpass("Password for cisco: "),
}

# Make a folder for the results
output_folder = Path("output")
output_folder.mkdir(exist_ok=True)

# Connect, and close the session when the work is done
with ConnectHandler(**r1) as connection:
    # Repeat these steps for every command in the list
    for command in commands:
        reply = connection.send_command(command)

        # Name the file after the command, then save the reply
        file_name = f"R1-{command.replace(' ', '-')}.txt"
        (output_folder / file_name).write_text(reply + "\n")

        print(f"Saved {file_name}")
