from getpass import getpass

from netmiko import ConnectHandler

# Describe the router, and how we log in
r1 = {
    "device_type": "cisco_ios",
    "host": "192.0.2.11",
    "username": "cisco",
    "password": getpass("Password for cisco: "),
}

with ConnectHandler(**r1) as connection:
    connection.enable()

    # Send the commands one at a time, as we do with show commands
    connection.config_mode()
    connection.send_command("interface Ethernet0/3")
    connection.send_command("description Printers, second floor")
    connection.exit_config_mode()
