assigned = {"ticket": "T1", "policy": "P2"}
results = [
    {"task": "ticket", "source": "T1", "fact": "open"},
    {"task": "policy", "source": "P2", "fact": "reply within 24h"},
]
validated = {}
for result in results:
    task = result["task"]
    if assigned.get(task) != result["source"] or task in validated:
        raise ValueError("unexpected or duplicate result")
    validated[task] = result["fact"]
assert validated.keys() == assigned.keys()
print(validated)
