def run(proposals, max_steps=3):
    proposals, observations = iter(proposals), []
    for _ in range(max_steps):
        action = next(proposals, None)
        if action is None:
            return "incomplete: no proposal", observations
        if action == "finish":
            return "completed", observations
        if action != "read_ticket":
            return "stopped: action not allowed", observations
        observations.append("T1 open")
    return "incomplete: step budget exhausted", observations

assert run(["read_ticket", "finish"]) == ("completed", ["T1 open"])
# The proposer going silent is not success.
assert run(["read_ticket"]) == ("incomplete: no proposal", ["T1 open"])
# A denied action stops the run but keeps the evidence collected so far.
assert run(["read_ticket", "delete_ticket"]) == ("stopped: action not allowed", ["T1 open"])
assert run(["read_ticket"] * 4)[0] == "incomplete: step budget exhausted"
print(run(["read_ticket", "finish"]))
print(run(["read_ticket"]))
