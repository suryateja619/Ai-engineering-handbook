edges = {
    ("T1", "concerns"): "Atlas",
    ("Atlas", "depends_on"): "Auth",
    ("Auth", "owned_by"): "Identity",
}
def owner(ticket):
    path = [ticket]
    for relation in ("concerns", "depends_on", "owned_by"):
        next_id = edges.get((path[-1], relation))
        if next_id is None:
            return None
        path.append(next_id)
    return path

print(owner("T1"))
assert owner("T1") == ["T1", "Atlas", "Auth", "Identity"]
assert owner("T2") is None
