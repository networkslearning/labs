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
    # Copy a whole configuration to R1. Nothing is replaced yet
    connection.load_replace_candidate(filename="r1_good.txt")

    # Show what would be added, and what would be removed
    print("\nWhat would change:")
    print(connection.compare_config())

    answer = input("\nReplace the whole configuration? (yes/no): ")
    if answer == "yes":
        connection.commit_config()
        print("Replaced, and saved.")
    else:
        connection.discard_config()
        print("Discarded.")
