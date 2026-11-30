import json
import yaml
from pathlib import Path
from xml.etree import ElementTree as ET


def load_record(path):
    path = Path(path)
    text = path.read_text(encoding="utf-8")

    if path.suffix == ".json":
        return json.loads(text)

    if path.suffix in {".yaml", ".yml"}:
        return yaml.safe_load(text)

    if path.suffix == ".xml":
        root = ET.fromstring(text)
        return {item.tag: item.text for item in root}

    raise ValueError(f"unsupported format: {path.suffix}")


for filename in ["device.json", "device.xml", "device.yaml"]:
    record = load_record(filename)
    print(filename, record)

