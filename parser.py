import json

with open("device.json", "r") as file:
    content = file.read().strip()
    if not content:
        print("Plik device.json jest pusty!")
    else:
        device = json.loads(content)
        print(device)