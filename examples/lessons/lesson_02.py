capacity = 8000
reserved_output = 1000
margin = 200
parts = {"policy": 700, "history": 2000, "evidence": 3500}
remaining = capacity - reserved_output - margin - sum(parts.values())
print("Remaining input budget:", remaining)
assert remaining == 600
parts["evidence"] += 800
assert sum(parts.values()) > capacity - reserved_output - margin
print("Second request must be trimmed or rejected")
