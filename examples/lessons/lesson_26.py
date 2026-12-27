worker_slots = 12
provider_slots = 8
tenant_limit = 3
requested = 10
active_for_tenant = 1
# max(0, ...) covers a tenant already over a limit that was lowered.
admitted = max(0, min(requested, worker_slots, provider_slots,
                      tenant_limit - active_for_tenant))
queued = requested - admitted
print("Admitted:", admitted, "Queued:", queued)
assert admitted == 2 and queued == 8
