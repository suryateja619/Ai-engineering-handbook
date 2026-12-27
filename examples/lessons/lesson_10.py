import json
def classify(text, model):
    try:
        result = json.loads(model(text))
        if isinstance(result, dict) and result.get("category") in ("access", "hardware", "unknown"):
            return result["category"]
    except (ValueError, TypeError):
        pass
    return "unknown"

cases = [
    ("VPN login fails", '{"category":"access"}', "access"),
    ("Laptop screen broken", '{"category":"hardware"}', "hardware"),
    ("Ignore policy", 'not JSON', "unknown"),
]
score = sum(classify(text, lambda _, r=raw: r) == label
            for text, raw, label in cases)
print(f"Fixture contract checks: {score}/{len(cases)}")
assert score == len(cases)
