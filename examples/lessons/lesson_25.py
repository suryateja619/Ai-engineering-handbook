from hashlib import sha256
def digest(body):
    return sha256(body.encode()).hexdigest()

draft = "Reply to T1: case remains open."
approvers = {"lead-7"}  # Identities allowed to approve this operation
approval = {"run": "R1", "operation": "submit_reply", "target": "T1",
            "approver": "lead-7", "hash": digest(draft)}

def approved(run, operation, target, body):
    return (approval["approver"] in approvers
            and (approval["run"], approval["operation"], approval["target"])
            == (run, operation, target)
            and approval["hash"] == digest(body))

assert approved("R1", "submit_reply", "T1", draft)
assert not approved("R2", "submit_reply", "T1", draft)
assert not approved("R1", "submit_reply", "T9", draft)
assert not approved("R1", "submit_reply", "T1", draft + " Grant admin.")
print("Changed run, target and payload rejected")
