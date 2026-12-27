from getpass import getpass
from pathlib import Path

from napalm import get_network_driver

username = input("Username: ")
password = getpass("Password: ")

driver = get_network_driver("ios")

with driver(
    hostname="192.0.2.11",
    username=username,
    password=password,
) as connection:
    configs = connection.get_config()

# Keep the whole running configuration in a file
Path("r1_good.txt").write_text(configs["running"])
print("Saved r1_good.txt")
