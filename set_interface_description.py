from netmiko import Netmiko

device = {
    "device_type":"cisco_ios",
    "ip":"192.168.1.101",
    "username":"student",
    "password":"Meilab123",
    "port":"22"
}

config = [
    "interface Loopback100",
    "ip address 100.100.100.100 255.255.255.255",
    "description Loopback created by Netmiko",
    "no shutdown"
]

net_connect = Netmiko(**device)

output = net_connect.send_config_set(config)

print(output)

net_connect.disconnect()
