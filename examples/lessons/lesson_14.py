budget = 900
required = [("policy", 300), ("request", 200)]
optional = [("current state", 180), ("old conversation", 350)]
used = sum(size for _, size in required)
if used > budget:
    raise ValueError("mandatory context too large")
chosen = list(required)
for name, size in optional:
    if used + size <= budget:
        chosen.append((name, size))
        used += size
print(chosen, used)
assert chosen[-1][0] == "current state"
assert used == 680
