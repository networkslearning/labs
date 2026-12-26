from getpass import getpass
from pprint import pprint

from napalm import get_network_driver

username = input("Username: ")
password = getpass("Password: ")

# The driver is the part of NAPALM that knows Cisco IOS and IOS XE
driver = get_network_driver("ios")

with driver(
    hostname="192.0.2.11",
    username=username,
    password=password,
) as connection:
    facts = connection.get_facts()

pprint(facts)
