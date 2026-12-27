import json
def parse(raw):
    data = json.loads(raw)
    if not isinstance(data, dict) or set(data) != {"category", "priority"}:
        raise ValueError("unexpected fields")
    if data["category"] not in ("access", "hardware") or data["priority"] not in ("low", "high"):
        raise ValueError("invalid enum")
    return data

assert parse('{"category":"access","priority":"high"}')["priority"] == "high"
try:
    parse('{"category":"access","priority":"high","admin":true}')
except ValueError:
    print("Rejected extra field")
else:
    raise AssertionError("invalid output accepted")
