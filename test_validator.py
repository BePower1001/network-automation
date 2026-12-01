from validator import validate

valid = {"host": "10.40.0.1", "role": "core", "platform": "iosxe"}
assert validate(valid) == valid
print("Test 1 passed")

missing = {"role": "core", "platform": "iosxe"}
try:
    validate(missing)
    assert False, "Expected an error"
except ValueError as error:
    assert "host" in str(error)
print("Test 2 passed")

invalid_platform = {
    "host": "10.40.0.1", "role": "core", "platform": "windows"
}
try:
    validate(invalid_platform)
    assert False, "Expected an error"
except ValueError as error:
    assert "unsupported platform" in str(error)
print("Test 3 passed")

