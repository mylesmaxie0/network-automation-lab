import os
from datetime import datetime
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException
from netmiko.exceptions import NetmikoAuthenticationException
from devices import devices

username = os.getenv("CISCO_USERNAME")
password = os.getenv("CISCO_PASSWORD")

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

for device in devices:

    name = device["name"]

    connection_info = {
        "device_type": device["device_type"],
        "host": device["host"],
        "username": username,
        "password": password,
    }

    print(f"\nBacking up {name}...")

    try:
        connection = ConnectHandler(**connection_info)

        config = connection.send_command("show running-config")

        filename = f"backups/{name}_{timestamp}.cfg"

        with open(filename, "w") as backup_file:
            backup_file.write(config)

        print(f"{name}: Backup saved to {filename}")

        connection.disconnect()

    except NetmikoTimeoutException:
        print(f"{name}: FAILED - Connection timed out")

    except NetmikoAuthenticationException:
        print(f"{name}: FAILED - Authentication failed")
