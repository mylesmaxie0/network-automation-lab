# Network Automation & Configuration Management Lab

A Cisco CML network automation project using **Ansible, Jinja2, Python, and Netmiko** to automate Cisco IOS configuration, collect device state, back up configurations, and validate network health.

The lab demonstrates how configuration management and Python automation can reduce repetitive CLI tasks while providing consistent configuration and automated verification across routers and switches.

## Topology

<img width="1098" height="686" alt="Screenshot 2026-08-12 at 6 02 36 AM" src="https://github.com/user-attachments/assets/767c8293-d287-42ef-818b-c675ffe0a2ac" />


### Lab Devices

| Device | Role | Management IP |
|---|---|---|
| R1 | Cisco IOS Router | 192.168.100.11 |
| R2 | Cisco IOS Router | 192.168.100.12 |
| SW1 | Cisco IOS Switch | 192.168.100.21 |
| SW2 | Cisco IOS Switch | 192.168.100.22 |
| Ubuntu | Automation Host | 192.168.100.10 |

R1 and R2 establish an **OSPF Area 0** adjacency, while SW1 and SW2 provide VLAN and trunking functionality. A dedicated management network provides SSH connectivity from the Ubuntu automation host.

---

## Technologies

**Network Automation**
- Ansible
- Jinja2
- YAML
- Python
- Netmiko
- Paramiko

**Networking**
- Cisco IOS
- OSPF
- VLANs
- 802.1Q Trunking
- SSH

**Lab Platform**
- Cisco Modeling Labs (CML)
- Ubuntu Linux

---

## Ansible Automation

Ansible provides centralized configuration management for the Cisco IOS devices.

The project uses:

- Inventory groups for routers and switches
- `host_vars` for device-specific configuration
- `group_vars` for shared connection settings
- Jinja2 templates for reusable configurations
- `cisco.ios` modules for Cisco IOS automation
- Ansible Vault for credential protection

### Automated Configurations

**Routers**
- Hostnames
- Layer 3 interfaces
- Interface descriptions
- Loopback interfaces
- OSPF router IDs
- OSPF network advertisements

**Switches**
- Hostnames
- VLAN creation
- VLAN naming
- 802.1Q trunk configuration
- Allowed VLAN configuration

### Jinja2 Templates

Reusable templates separate configuration logic from device-specific data.

```jinja2
router ospf {{ ospf.process_id }}
 router-id {{ router_id }}
{% for network in ospf.networks %}
 network {{ network.network }} {{ network.wildcard }} area {{ network.area }}
{% endfor %}
```

The same template can configure multiple routers using values stored in each device's `host_vars`.

### Idempotency

Playbooks were executed repeatedly to verify that Ansible only applies changes when necessary.

```text
R1    changed=0    failed=0
R2    changed=0    failed=0
SW1   changed=0    failed=0
SW2   changed=0    failed=0
```

---

## Python & Netmiko Automation

Python and Netmiko complement Ansible by handling operational automation and network validation.

### Device State Collection

`show_interfaces.py`

Connects to all four Cisco devices and collects interface status using:

```text
show ip interface brief
```

The script includes exception handling so an unreachable device does not stop automation against the remaining infrastructure.

### Configuration Backups

`backup_configs.py`

Automatically retrieves the running configuration from every device and creates timestamped backups.

```text
R1_2026-08-11_20-50-29.cfg
R2_2026-08-11_20-50-29.cfg
SW1_2026-08-11_20-50-29.cfg
SW2_2026-08-11_20-50-29.cfg
```

Generated backups are excluded from Git.

### OSPF Validation

`validate_ospf.py`

Compares live OSPF state against the expected neighbor relationship:

```text
R1 → 2.2.2.2
R2 → 1.1.1.1
```

Healthy network:

```text
===== OSPF VALIDATION SUMMARY =====
R1: PASS
R2: PASS
```

During a simulated OSPF link failure:

```text
===== OSPF VALIDATION SUMMARY =====
R1: FAIL
R2: FAIL
```

After restoring connectivity:

```text
===== OSPF VALIDATION SUMMARY =====
R1: PASS
R2: PASS
```

This demonstrates automated **failure detection and recovery validation** using live Cisco IOS state.

---

## Credential Security

Credentials are not hard-coded into the automation scripts.

Python retrieves credentials from environment variables:

```bash
export CISCO_USERNAME=<username>
export CISCO_PASSWORD=<password>
```

Ansible uses **Ansible Vault** for encrypted credential storage.

The real Vault file is excluded from Git:

```text
ansible/inventory/group_vars/all/vault.yml
```

A safe example is provided:

```text
ansible/inventory/group_vars/all/vault.example.yml
```

---

## Project Structure

```text
network-automation-lab/
├── ansible/
│   ├── inventory/
│   │   ├── group_vars/
│   │   ├── host_vars/
│   │   └── hosts.yml
│   ├── playbooks/
│   └── templates/
│
├── python/
│   ├── backup_configs.py
│   ├── devices.py
│   ├── show_interfaces.py
│   └── validate_ospf.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Key Results

- Automated configuration management across **4 Cisco IOS devices**
- Built reusable **Jinja2 templates** for interfaces, OSPF, VLANs, and trunks
- Verified **Ansible idempotency** through repeated playbook execution
- Automated multi-device configuration backups with Python and Netmiko
- Implemented automated **OSPF PASS/FAIL validation**
- Tested routing failure, recovery, SSH timeout handling, and post-change network state
- Protected automation credentials using **environment variables and Ansible Vault**

---

## Skills Demonstrated

`Ansible` `Python` `Netmiko` `Jinja2` `YAML` `Cisco IOS` `OSPF` `VLANs` `802.1Q` `SSH` `Ansible Vault` `Cisco CML`
