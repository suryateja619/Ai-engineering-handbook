from decimal import Decimal
spans = [
    {"name": "model", "start": 0, "end": 800, "cost": "0.005"},
    {"name": "ticket", "start": 800, "end": 1100, "cost": "0.001"},
    {"name": "policy", "start": 800, "end": 1300, "cost": "0.002"},
]
wall_ms = max(s["end"] for s in spans) - min(s["start"] for s in spans)
sum_ms = sum(s["end"] - s["start"] for s in spans)
cost = sum(Decimal(s["cost"]) for s in spans)
print(wall_ms, sum_ms, cost)
assert wall_ms == 1300 and sum_ms == 1600
assert cost == Decimal("0.008")
