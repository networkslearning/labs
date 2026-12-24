from datetime import datetime
from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoAuthenticationException,
    NetmikoTimeoutException,
)

# The devices we want to back up
devices = {
    "SW1": "192.0.2.21",
    "SW2": "192.0.2.22",
    "SW3": "192.0.2.23",
    "R1": "192.0.2.11",
    "R2": "192.0.2.12",
}

# Ask for the login once, and use it for every device
username = input("Username: ")
password = getpass("Password: ")

# Make a folder for the backups
backup_folder = Path("backups")
backup_folder.mkdir(exist_ok=True)

# Note the date and time, for the file names
stamp = datetime.now().strftime("%Y-%m-%d_%H-%M")

# Keep a list of what worked, and what didn't
saved = []
failed = []

# Repeat these steps for every device
for name, address in devices.items():
    device = {
        "device_type": "cisco_ios",
        "host": address,
        "username": username,
        "password": password,
    }

    # Try to connect. If that fails, note the reason and move on
    try:
        with ConnectHandler(**device) as connection:
            config = connection.send_command("show running-config")
    except NetmikoTimeoutException:
        print(f"{name}: unreachable")
        failed.append(name)
        continue
    except NetmikoAuthenticationException:
        print(f"{name}: login failed")
        failed.append(name)
        continue

    # A complete configuration finishes with the word "end"
    if not config.strip().endswith("\nend"):
        print(f"{name}: not a complete configuration")
        failed.append(name)
        continue

    # Save it in a file with the device name and the date
    file_name = f"{name}_{stamp}.txt"
    (backup_folder / file_name).write_text(config + "\n")

    print(f"{name}: saved {file_name}")
    saved.append(name)

# Finish with a short report
print(f"\nSaved {len(saved)} of {len(devices)}")
if failed:
    print("Check these:", ", ".join(failed))
