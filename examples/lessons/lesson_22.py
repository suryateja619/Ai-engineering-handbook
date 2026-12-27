prereqs = {"read_ticket": set(), "lookup_policy": {"read_ticket"},
           "draft": {"lookup_policy"}}

def valid(plan, goal):
    seen = set()
    for step in plan:
        # A repeated step, or one placed before its prerequisite, is rejected.
        if step not in prereqs or step in seen or not prereqs[step] <= seen:
            return False
        seen.add(step)
    return goal in seen

assert valid(["read_ticket", "lookup_policy", "draft"], goal="draft")
assert not valid(["draft", "read_ticket"], goal="draft")
assert not valid(["read_ticket", "delete_ticket", "draft"], goal="draft")
assert not valid(["read_ticket", "lookup_policy"], goal="draft")
print("Plan dependencies verified")
