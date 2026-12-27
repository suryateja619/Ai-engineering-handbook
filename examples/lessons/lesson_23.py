store = {}
effects = []
def submit(key, body):
    if key in store:
        if store[key] != body:
            raise ValueError("key reused with different payload")
        return "already applied"
    effects.append(body)
    store[key] = body
    return "applied"

assert submit("A/run1/step3", "reply v1") == "applied"
assert submit("A/run1/step3", "reply v1") == "already applied"
assert len(effects) == 1
print("One effect after retry")
