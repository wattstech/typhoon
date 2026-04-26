import json

def inventory_fetch():
    with open('inventory.json','r',encoding='utf-8') as file:
        inventory = json.load(file)
        
    return inventory

def inventory_row_fetch():
    hosts = []
    with open('inventory.json','r',encoding='utf-8') as file:
        inventory = json.load(file)
        for host in inventory:
            hosts.append((host["id"], host["label"]))
    return hosts
