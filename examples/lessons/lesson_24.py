assigned = {
    "ticket": {"source": "T1", "deadline_ms": 500, "budget": 2},
    "policy": {"source": "P2", "deadline_ms": 500, "budget": 2},
}
results = [
    {"task": "ticket", "source": "T1", "fact": "open", "elapsed_ms": 120, "calls": 1},
    {"task": "policy", "source": "P2", "fact": "reply within 24h",
     "elapsed_ms": 300, "calls": 2},
]

def accept(results):
    validated = {}
    for result in results:
        task = result["task"]
        contract = assigned.get(task)
        if not contract or contract["source"] != result["source"] or task in validated:
            raise ValueError("unexpected or duplicate result")
        if (result["elapsed_ms"] > contract["deadline_ms"]
                or result["calls"] > contract["budget"]):
            raise TimeoutError("deadline or budget exceeded")
        validated[task] = result["fact"]
    if validated.keys() != assigned.keys():
        raise ValueError("missing result")
    return validated

print(accept(results))
try:
    accept([results[0], dict(results[1], elapsed_ms=900)])
except TimeoutError:
    print("Late result rejected")
else:
    raise AssertionError("late result accepted")
