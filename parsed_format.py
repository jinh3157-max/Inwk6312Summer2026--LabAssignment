from netmiko import Netmiko

device = {
    "device_type":"cisco_ios",
    "ip":"192.168.1.101",
    "username":"student",
    "password":"Meilab123",
    "port":"22"
}

net_connect = Netmiko(**device)

routes = net_connect.send_command(
    "show ip route",
    use_textfsm=True
)

for route in routes:

    print(
        "Protocol:", route.get("protocol"),
        "Network:", route.get("network"),
        "Distance:", route.get("distance"),
        "Metric:", route.get("metric")
    )

net_connect.disconnect()
