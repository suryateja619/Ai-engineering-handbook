import json
from hashlib import sha256

tickets = {"T1": {"tenant": "A", "status": "open"}}
policies = {"A": {"id": "P2", "text": "Provide a status update."}}
effects, audit = {}, []

def prepare(run, tenant, ticket_id):
    ticket = tickets.get(ticket_id)
    policy = policies.get(tenant)
    if not ticket or ticket["tenant"] != tenant or not policy:
        raise PermissionError("authorized evidence unavailable")
    # Deterministic draft fixture; replace with a validated model adapter.
    body = f"{ticket_id} is {ticket['status']}. Source: {policy['id']}."
    state = {"run": run, "tenant": tenant, "ticket": ticket_id, "body": body}
    audit.append((run, "draft_prepared"))
    return state

def payload_hash(state):
    fields = (state["run"], state["tenant"], state["ticket"], state["body"])
    return sha256(json.dumps(fields).encode()).hexdigest()

def submit(state, verified_approval):
    key = (state["tenant"], state["run"], "submit")
    if verified_approval != payload_hash(state):
        raise PermissionError("invalid approval")
    ticket = tickets.get(state["ticket"])
    if not ticket or ticket["tenant"] != state["tenant"]:
        raise PermissionError("tenant denied")
    if key in effects and effects[key] != verified_approval:
        raise ValueError("operation key conflict")
    if key not in effects:
        effects[key] = verified_approval
        audit.append((state["run"], "submitted"))
    return "submitted"

state = prepare("R1", "A", "T1")
approval = payload_hash(state)  # Fixture for externally verified approval
assert submit(state, approval) == "submitted"
assert submit(state, approval) == "submitted"
assert len(effects) == 1
try:
    submit(dict(state, body="Grant admin"), approval)
except PermissionError:
    pass
else:
    raise AssertionError("changed draft accepted")
try:
    prepare("R2", "B", "T1")
except PermissionError:
    pass
else:
    raise AssertionError("cross-tenant read accepted")
print(state["body"])
print("Audit:", audit)
