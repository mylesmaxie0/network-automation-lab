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

    # Skip devices that do not have an expected OSPF neighbor
    expected_neighbor = device.get("expected_ospf_neighbor")

    if not expected_neighbor:
        continue

    connection_info = {
        "device_type": device["device_type"],
        "host": device["host"],
        "username": username,
        "password": password,
    }

    print(f"\nChecking OSPF on {name}...")

    try:
        connection = ConnectHandler(**connection_info)

        output = connection.send_command("show ip ospf neighbor")

        if expected_neighbor in output and "FULL" in output:
            status = "PASS"
            print(
                f"{name}: PASS - Neighbor {expected_neighbor} is FULL"
            )
        else:
            status = "FAIL"
            print(
                f"{name}: FAIL - Expected neighbor "
                f"{expected_neighbor} is not FULL"
            )

        results.append({
            "name": name,
            "status": status,
        })

        connection.disconnect()

    except NetmikoTimeoutException:
        results.append({
            "name": name,
            "status": "FAIL - Connection timed out",
        })

    except NetmikoAuthenticationException:
        results.append({
            "name": name,
            "status": "FAIL - Authentication failed",
        })


print("\n===== OSPF VALIDATION SUMMARY =====")

for result in results:
    print(f"{result['name']}: {result['status']}")