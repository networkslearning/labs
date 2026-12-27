from getpass import getpass

from napalm import get_network_driver

username = input("Username: ")
password = getpass("Password: ")

driver = get_network_driver("ios")

with driver(
    hostname="192.0.2.11",
    username=username,
    password=password,
) as connection:
    # Go back to the configuration from before the last commit
    connection.rollback()

print("Rolled back, and saved.")
