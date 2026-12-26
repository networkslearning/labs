from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoAuthenticationException,
    NetmikoTimeoutException,
)

# The devices we want to configure
devices = [
    {"name": "R1", "host": "192.0.2.11"},
    {"name": "SW1", "host": "192.0.2.21"},
    {"name": "R2", "host": "192.0.2.12"},
    {"name": "SW2", "host": "192.0.2.22"},
    {"name": "SW3", "host": "192.0.2.23"},
]

# Read the commands from a file, one command per line
commands = Path("all.txt").read_text().splitlines()

# Ask for the login once, and use it for every device
username = input("Username: ")
password = getpass("Password: ")

# Keep a list of what worked, and what didn't
configured = []
failed = []

# Repeat these steps for every device
for device in devices:
    name = device["name"]

    try:
        with ConnectHandler(
            device_type="cisco_ios",
            host=device["host"],
            username=username,
            password=password,
        ) as connection:
            connection.enable()
            connection.send_config_set(commands)
    except NetmikoTimeoutException:
        print(f"{name}: unreachable")
        failed.append(name)
        continue
    except NetmikoAuthenticationException:
        print(f"{name}: login failed")
        failed.append(name)
        continue

    print(f"{name}: configured")
    configured.append(name)

# Finish with a short report
print(f"\nConfigured {len(configured)} of {len(devices)}")
if failed:
    print("Check these:", ", ".join(failed))
