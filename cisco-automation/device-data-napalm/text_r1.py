from getpass import getpass

from netmiko import ConnectHandler

username = input("Username: ")
password = getpass("Password: ")

with ConnectHandler(
    device_type="cisco_ios",
    host="192.0.2.11",
    username=username,
    password=password,
) as connection:
    reply = connection.send_command("show version")

print(reply)
