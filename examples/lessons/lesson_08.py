tickets = {"T1": {"tenant": "A", "status": "open"}}
def dispatch(call, tenant):
    if call.get("name") != "get_ticket":
        raise PermissionError("tool denied")
    args = call.get("arguments")
    if not isinstance(args, dict) or set(args) != {"ticket_id"} or not isinstance(args["ticket_id"], str):
        raise ValueError("invalid arguments")
    ticket = tickets.get(args["ticket_id"])
    if not ticket or ticket["tenant"] != tenant:
        raise PermissionError("ticket unavailable")
    return {"status": ticket["status"]}

call = {"name": "get_ticket", "arguments": {"ticket_id": "T1"}}
assert dispatch(call, "A") == {"status": "open"}
try:
    dispatch(call, "B")
except PermissionError:
    print("Cross-tenant request denied")
else:
    raise AssertionError("authorization bypass")
