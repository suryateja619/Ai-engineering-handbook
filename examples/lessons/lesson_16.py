hosts = ["desktop", "support_agent", "cli"]
services = ["tickets", "policy"]
direct_adapters = len(hosts) * len(services)
server_adapters = len(services)
host_clients = len(hosts)
print("Direct pairings:", direct_adapters)
print("Illustrative shared interfaces:", server_adapters + host_clients)
assert direct_adapters == 6
assert server_adapters + host_clients == 5
