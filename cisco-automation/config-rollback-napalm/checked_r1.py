import time
from getpass import getpass

from napalm import get_network_driver

change_file = input("Change file: ")
username = input("Username: ")
password = getpass("Password: ")

driver = get_network_driver("ios")
command = "show ip ospf neighbor"

with driver(
    hostname="192.0.2.11",
    username=username,
    password=password,
) as connection:
    # Copy the file to R1. The running configuration stays as it is
    connection.load_merge_candidate(filename=change_file)

    # Show what this file would change
    print("\nWhat would change:")
    print(connection.compare_config())

    answer = input("\nCommit this change? (yes/no): ")
    if answer == "yes":
        connection.commit_config()
        print("Committed. Checking OSPF in 45 seconds.")

        # OSPF can take 40 seconds to notice that a neighbor is gone
        time.sleep(45)
        reply = connection.cli([command])

        if "FULL" in reply[command]:
            print("OSPF is still up. Keeping the change.")
        else:
            print("OSPF is down. Rolling back.")
            connection.rollback()
            print("Rolled back, and saved.")
    else:
        connection.discard_config()
        print("Discarded.")
