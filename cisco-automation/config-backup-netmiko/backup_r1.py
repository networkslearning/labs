from datetime import datetime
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

# Make a folder for the backups
backup_folder = Path("backups")
backup_folder.mkdir(exist_ok=True)

# Note the date and time, for the file name
stamp = datetime.now().strftime("%Y-%m-%d_%H-%M")

# Connect, and ask for the running configuration
with ConnectHandler(**r1) as connection:
    config = connection.send_command("show running-config")

# Save it in a file with the date in its name
file_name = f"R1_{stamp}.txt"
(backup_folder / file_name).write_text(config + "\n")

print(f"Saved {file_name}")
