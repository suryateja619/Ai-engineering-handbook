proposals = iter(["read_ticket", "finish"])
observations = []
for step in range(3):
    action = next(proposals, "finish")
    if action == "finish":
        print("Completed with observations:", observations)
        break
    if action != "read_ticket":
        raise PermissionError("unknown action")
    observations.append("T1 open")
else:
    raise RuntimeError("step budget exhausted")
assert observations == ["T1 open"]
