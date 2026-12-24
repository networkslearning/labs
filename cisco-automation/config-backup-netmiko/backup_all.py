from datetime import datetime
from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler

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

# Repeat these steps for every device
for name, address in devices.items():
    device = {
        "device_type": "cisco_ios",
        "host": address,
        "username": username,
        "password": password,
    }

    # Connect, and ask for the running configuration
    with ConnectHandler(**device) as connection:
        config = connection.send_command("show running-config")

    # Save it in a file with the device name and the date
    file_name = f"{name}_{stamp}.txt"
    (backup_folder / file_name).write_text(config + "\n")

    print(f"Saved {file_name}")
