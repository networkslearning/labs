from getpass import getpass

from netmiko import ConnectHandler

# Describe the router, and how we log in
r1 = {
    "device_type": "cisco_ios",
    "host": "192.0.2.11",
    "username": "cisco",
    "password": getpass("Password for cisco: "),
}

# Connect and log in
connection = ConnectHandler(**r1)

# Check which router answered
print("Connected to:", connection.find_prompt())

# Send a command and keep the reply
reply = connection.send_command("show ip interface brief")

# Read the reply
print(reply)

# Close the session
connection.disconnect()
