def gate(metrics):
    return (metrics["success"] >= 0.90
            and metrics["violations"] == 0
            and metrics["p95_ms"] <= 2500
            and metrics["cost"] <= 0.02)

candidate = {"success": .95, "violations": 1, "p95_ms": 2000, "cost": .01}
assert not gate(candidate)
candidate["violations"] = 0
assert gate(candidate)
print("Safety veto blocks an otherwise passing candidate")
