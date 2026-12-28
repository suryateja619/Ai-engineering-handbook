edges = {
    ("T1", "concerns"): "Atlas",
    ("Atlas", "depends_on"): "Auth",
    ("Auth", "owned_by"): "Identity",
}
def owner_path(ticket):
    path = [ticket]
    for relation in ("concerns", "depends_on", "owned_by"):
        next_id = edges.get((path[-1], relation))
        if next_id is None:
            return None
        path.append(next_id)
    return path

path = owner_path("T1")
print("Owner:", path[-1], "via", path)
assert path == ["T1", "Atlas", "Auth", "Identity"]
assert owner_path("T2") is None
