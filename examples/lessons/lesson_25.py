from hashlib import sha256
def digest(body):
    return sha256(body.encode()).hexdigest()

draft = "Reply to T1: case remains open."
approvers = {"lead-7"}  # Identities allowed to approve this operation
approval = {"run": "R1", "operation": "submit_reply", "target": "T1",
            "approver": "lead-7", "hash": digest(draft)}

def approved(approval, run, operation, target, body):
    return (approval["approver"] in approvers
            and (approval["run"], approval["operation"], approval["target"])
            == (run, operation, target)
            and approval["hash"] == digest(body))

assert approved(approval, "R1", "submit_reply", "T1", draft)
assert not approved(approval, "R2", "submit_reply", "T1", draft)
assert not approved(approval, "R1", "submit_reply", "T9", draft)
assert not approved(approval, "R1", "submit_reply", "T1", draft + " Grant admin.")
self_approved = dict(approval, approver="agent-1")  # Not an allowed approver
assert not approved(self_approved, "R1", "submit_reply", "T1", draft)
print("Changed run, target, payload and approver rejected")
