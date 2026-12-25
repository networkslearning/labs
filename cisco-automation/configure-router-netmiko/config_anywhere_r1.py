from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler

# Describe the router, and how we log in
r1 = {
    "device_type": "cisco_ios",
    "host": "192.0.2.11",
    "username": "cisco",
    "password": getpass("Password for cisco: "),
}

# The file is in the same folder as this script
config_file = Path(__file__).resolve().parent / "new_ntp.txt"

with ConnectHandler(**r1) as connection:
    connection.enable()

    # Look at the router before the change
    print(connection.send_command("show running-config | include ntp server"))

    # Send the commands from the file, and keep the conversation
    reply = connection.send_config_from_file(config_file)
    print(reply)

    # Look again after the change
    print(connection.send_command("show running-config | include ntp server"))

    # Save the change
    connection.save_config()
