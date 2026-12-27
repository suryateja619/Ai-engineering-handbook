def permitted(actor, workload, action, resource):
    return (actor["tenant"] == resource["tenant"]
            and action in actor["scopes"]
            and action in workload["scopes"]
            and resource["data_class"] in workload["data_classes"])

actor = {"tenant": "A", "scopes": {"ticket:read", "ticket:write"}}
workload = {"scopes": {"ticket:read"}, "data_classes": {"internal"}}
ticket = {"tenant": "A", "data_class": "internal"}

assert permitted(actor, workload, "ticket:read", ticket)
assert not permitted(actor, workload, "ticket:write", ticket)
assert not permitted(actor, workload, "ticket:read", dict(ticket, tenant="B"))
assert not permitted(actor, workload, "ticket:read", dict(ticket, data_class="restricted"))
print("Access needs actor, workload, tenant and data policy to agree")
