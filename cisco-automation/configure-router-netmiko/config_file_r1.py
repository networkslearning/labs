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

    # Look at the router before the change
    print(connection.send_command("show running-config | include ntp server"))

    # Send the commands from the file, and keep the conversation
    reply = connection.send_config_from_file("new_ntp.txt")
    print(reply)

    # Look again after the change
    print(connection.send_command("show running-config | include ntp server"))

    # Save the change
    connection.save_config()
