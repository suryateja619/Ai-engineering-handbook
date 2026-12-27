registry = {
    "get_ticket": {"kind": "tool", "name": "get_ticket"},
    "policy://returns": {"kind": "resource", "uri": "policy://returns"},
    "review_ticket": {"kind": "prompt", "name": "review_ticket"},
}
def find(kind):
    return [key for key, value in registry.items() if value["kind"] == kind]

assert find("tool") == ["get_ticket"]
assert find("resource") == ["policy://returns"]
assert find("prompt") == ["review_ticket"]
print("Tools:", find("tool"), "Resources:", find("resource"))
