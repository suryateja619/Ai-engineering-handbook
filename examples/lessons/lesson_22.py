prereqs = {"read_ticket": set(), "lookup_policy": {"read_ticket"},
           "draft": {"lookup_policy"}}
def valid(plan):
    seen = set()
    for step in plan:
        if step not in prereqs or step in seen or not prereqs[step] <= seen:
            return False
        seen.add(step)
    return "draft" in seen

assert valid(["read_ticket", "lookup_policy", "draft"])
assert not valid(["draft", "read_ticket"])
assert not valid(["read_ticket", "delete_ticket", "draft"])
print("Plan dependencies verified")
