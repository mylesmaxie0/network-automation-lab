import os
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException
from netmiko.exceptions import NetmikoAuthenticationException
from devices import devices

username = os.getenv("CISCO_USERNAME")
password = os.getenv("CISCO_PASSWORD")

results = []

for device in devices:

    name = device["name"]

    connection_info = {
        "device_type": device["device_type"],
        "host": device["host"],
        "username": username,
        "password": password,
    }

    print(f"\n===== {name} =====")

    try:
        connection = ConnectHandler(**connection_info)

        output = connection.send_command("show ip interface brief")

        print(output)

        results.append({
            "name": name,
            "status": "SUCCESS"
        })

        connection.disconnect()

    except NetmikoTimeoutException:
        print(f"{name}: FAILED - Connection timed out")

        results.append({
            "name": name,
            "status": "FAILED - Connection timed out"
        })

    except NetmikoAuthenticationException:
        print(f"{name}: FAILED - Authentication failed")

        results.append({
            "name": name,
            "status": "FAILED - Authentication failed"
        })


print("\n===== SUMMARY =====")

for result in results:
    print(f"{result['name']}: {result['status']}")

    