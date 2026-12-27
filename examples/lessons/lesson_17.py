servers = {
    "tickets": {"get_status": lambda: "ticket open"},
    "policy": {"get_status": lambda: "policy active"},
}
def route(server_name, tool_name):
    if server_name not in servers or tool_name not in servers[server_name]:
        raise ValueError("unknown capability")
    return servers[server_name][tool_name]()

assert route("tickets", "get_status") == "ticket open"
assert route("policy", "get_status") == "policy active"
print("Host route disambiguates equal tool names")
