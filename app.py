from parser import load_record
from validator import validate
import json

try:
    device = load_record("device.json")
    valid_device = validate(device)
    print("VALID DEVICE")
    print(valid_device)
except (ValueError, OSError, json.JSONDecodeError) as error:
    print("CHECK REQUIRED:", error)

