import requests
import json
import yaml
from requests.auth import HTTPBasicAuth

USER = 'student'
PASS = 'Meilab123'

headers = {
    'Accept': 'application/vnd.yang.data+json',
    'Content-Type': 'application/vnd.yang.data+json'
}

with open("routers.yaml") as f:
    config = yaml.safe_load(f)

for router in config['routers']:

    host = router['host']

    for interface in router['interfaces']:

        name = interface['name']
        ip = interface['ip']
        mask = interface['mask']

        url = f"http://{host}/restconf/api/running/interfaces/interface/{name}"

        data = {
            "ietf-interfaces:interface": {
                "name": name,
                "description": "Configured by RESTCONF",
                "type": "iana-if-type:ethernetCsmacd",
                "enabled": "true",

                "ietf-ip:ipv4": {
                    "address": [
                        {
                            "ip": ip,
                            "netmask": mask
                        }
                    ]
                },

                "ietf-ip:ipv6": {}
            }
        }

        response = requests.put(
            url,
            auth=HTTPBasicAuth(USER, PASS),
            headers=headers,
            data=json.dumps(data)
        )

        if response.status_code == 204:
            print(f"{host} {name} configured successfully")

        else:
            print(f"{host} {name} configuration failed")
            print(response.text)
