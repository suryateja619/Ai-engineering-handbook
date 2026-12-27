def permitted(actor, workload_scopes, action, resource_tenant):
    return (actor["tenant"] == resource_tenant
            and action in actor["scopes"]
            and action in workload_scopes)

actor = {"tenant": "A", "scopes": {"ticket:read", "ticket:write"}}
workload = {"ticket:read"}
assert permitted(actor, workload, "ticket:read", "A")
assert not permitted(actor, workload, "ticket:write", "A")
assert not permitted(actor, workload, "ticket:read", "B")
print("Effective scope is the intersection")
