policy = {"returns_days": 14, "id": "policy-v2"}
def check(answer):
    return (answer.get("days") == policy["returns_days"]
            and answer.get("source") == policy["id"])

good = {"days": 14, "source": "policy-v2"}
bad = {"days": 30, "source": "policy-v2"}
assert check(good)
assert not check(bad)
print("Supported:", check(good), "Stale claim:", check(bad))
