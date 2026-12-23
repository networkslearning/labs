from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler

# Make a folder for the session log
Path("logs").mkdir(exist_ok=True)

# Same router, different account, and a session log
r1 = {
    "device_type": "cisco_ios",
    "host": "192.0.2.11",
    "username": "viewer",
    "password": getpass("Password for viewer: "),
    "session_log": "logs/viewer.log",
}

with ConnectHandler(**r1) as connection:
    # Which mode did we land in?
    print("Prompt:", connection.find_prompt())

    # Send two commands and print each reply
    for command in ["show ip interface brief", "show running-config"]:
        print(f"\n--- {command} ---")
        print(connection.send_command(command))

print("\nScript finished.")
