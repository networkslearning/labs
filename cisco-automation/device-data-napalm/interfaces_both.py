from getpass import getpass

from napalm import get_network_driver

# The devices we want to read
devices = [
    {"name": "R1", "host": "192.0.2.11"},
    {"name": "SW1", "host": "192.0.2.21"},
]

# Ask for the login once, and use it for every device
username = input("Username: ")
password = getpass("Password: ")

# The driver is the part of NAPALM that knows Cisco IOS and IOS XE
driver = get_network_driver("ios")

# Repeat these steps for every device
for device in devices:
    with driver(
        hostname=device["host"],
        username=username,
        password=password,
    ) as connection:
        facts = connection.get_facts()
        interfaces = connection.get_interfaces()

    # NAPALM gives the uptime in seconds
    hours = facts["uptime"] / 3600

    print(f"\n{facts['hostname']}")
    print(f"  Serial number: {facts['serial_number']}")
    print(f"  Uptime: {hours:.1f} hours")

    # Each interface has a dictionary of its own
    for interface, details in interfaces.items():
        if details["is_up"]:
            print(f"  {interface}: up")
        else:
            print(f"  {interface}: down")
