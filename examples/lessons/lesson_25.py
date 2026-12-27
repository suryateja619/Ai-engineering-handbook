from hashlib import sha256
def digest(body):
    return sha256(body.encode()).hexdigest()

draft = "Reply to T1: case remains open."
approval = {"run": "R1", "hash": digest(draft)}
def approved(run, body):
    return approval["run"] == run and approval["hash"] == digest(body)

assert approved("R1", draft)
assert not approved("R2", draft)
assert not approved("R1", draft + " Grant admin.")
print("Changed payload and run rejected")
