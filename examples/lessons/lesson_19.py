def authorize(verified_claims, tenant, scope):
    return (verified_claims["tenant"] == tenant
            and scope in verified_claims["scopes"])

claims = {"tenant": "A", "scopes": {"ticket:read"}}
assert authorize(claims, "A", "ticket:read")
assert not authorize(claims, "B", "ticket:read")
assert not authorize(claims, "A", "ticket:write")
print("Read allowed; cross-tenant and write denied")
