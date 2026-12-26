from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler
from netmiko.exceptions import (
    ConfigInvalidException,
    NetmikoAuthenticationException,
    NetmikoTimeoutException,
)

# The devices we want to configure
devices = [
    {"name": "R1", "host": "192.0.2.11", "site": "A"},
    {"name": "SW1", "host": "192.0.2.21", "site": "A"},
    {"name": "R2", "host": "192.0.2.12", "site": "B"},
    {"name": "SW2", "host": "192.0.2.22", "site": "B"},
    {"name": "SW3", "host": "192.0.2.23", "site": "B"},
]

# Read the commands for every device, and the commands for each site
all_commands = Path("all.txt").read_text().splitlines()
site_commands = {
    "A": Path("site_a.txt").read_text().splitlines(),
    "B": Path("site_b.txt").read_text().splitlines(),
}

# How a rejected command looks on Cisco IOS XE
rejected = r"% (Invalid|Incomplete|Ambiguous)"

# Ask for the login once, and use it for every device
username = input("Username: ")
password = getpass("Password: ")

# Keep a list of what worked, and what didn't
configured = []
failed = []

# Repeat these steps for every device
for device in devices:
    name = device["name"]
    commands = all_commands + site_commands[device["site"]]

    try:
        with ConnectHandler(
            device_type="cisco_ios",
            host=device["host"],
            username=username,
            password=password,
        ) as connection:
            connection.enable()
            connection.send_config_set(commands, error_pattern=rejected)

            # Read the configuration back, and look for each command
            running = connection.send_command("show running-config").splitlines()
            missing = [command for command in commands if command not in running]

            # Save only when nothing is missing
            if not missing:
                connection.save_config()
    except NetmikoTimeoutException:
        print(f"{name}: unreachable")
        failed.append(name)
        continue
    except NetmikoAuthenticationException:
        print(f"{name}: login failed")
        failed.append(name)
        continue
    # A rejected command means a mistake in our files, so stop here
    except ConfigInvalidException as error:
        print(f"{name}: command rejected, stopping here")
        print(error)
        failed.append(name)
        break

    if missing:
        print(f"{name}: not saved, missing: {', '.join(missing)}")
        failed.append(name)
        continue

    print(f"{name}: checked and saved")
    configured.append(name)

# Finish with a short report
print(f"\nConfigured {len(configured)} of {len(devices)}")
if failed:
    print("Check these:", ", ".join(failed))
