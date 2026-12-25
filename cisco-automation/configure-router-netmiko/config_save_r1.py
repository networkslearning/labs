from getpass import getpass

from netmiko import ConnectHandler

# Describe the router, and how we log in
r1 = {
    "device_type": "cisco_ios",
    "host": "192.0.2.11",
    "username": "cisco",
    "password": getpass("Password for cisco: "),
}

# The commands we want to send, in order
commands = [
    "interface Ethernet0/3",
    "description Printers, first floor",
    "ip address 10.30.30.1 255.255.255.0",
    "no shutdown",
]

with ConnectHandler(**r1) as connection:
    connection.enable()

    # Send the whole list, and keep the conversation
    reply = connection.send_config_set(commands)
    print(reply)

    # Check what the router has now
    print(connection.send_command("show running-config interface Ethernet0/3"))

    # Save the change, and check the saved configuration
    connection.save_config()
    print(connection.send_command("show startup-config | include Printers"))
