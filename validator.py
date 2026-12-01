from ipaddress import IPv4Address


def validate(record):
    if not isinstance(record, dict):
        raise ValueError("device must be a dictionary")

    required = ["host", "role", "platform"]
    missing = [field for field in required if field not in record]
    if missing:
        raise ValueError(f"missing fields {missing}")

    if not isinstance(record["host"], str):
        raise ValueError("host must be text")

    try:
        IPv4Address(record["host"])
    except ValueError:
        raise ValueError("invalid host IP address")

    if record["role"] not in ["core", "distribution", "access"]:
        raise ValueError("unsupported role")

    if record["platform"] not in ["iosxe", "iosxr", "nxos"]:
        raise ValueError("unsupported platform")

    return record

