documents = {"p2": {"topic": "returns", "days": 14, "tenant": "A"}}

def retrieve(question, tenant):
    return {k: v for k, v in documents.items()
            if v["tenant"] == tenant and v["topic"] in question.lower()}

def validate(draft, evidence):
    """Accept a draft only if its source was retrieved and supports the claim."""
    source = evidence.get(draft["source"])
    if source is None or source["days"] != draft["days"]:
        return {"answer": "Not enough evidence", "sources": []}
    return {"answer": f"{draft['days']} days", "sources": [draft["source"]]}

evidence = retrieve("returns policy", "A")
# Fixtures standing in for three possible model drafts.
supported = {"days": 14, "source": "p2"}
invented_source = {"days": 14, "source": "p9"}
wrong_claim = {"days": 30, "source": "p2"}

assert validate(supported, evidence) == {"answer": "14 days", "sources": ["p2"]}
assert validate(invented_source, evidence)["sources"] == []
assert validate(wrong_claim, evidence)["sources"] == []
# Tenant B cannot retrieve p2, so even a correct draft is rejected.
assert validate(supported, retrieve("returns policy", "B"))["sources"] == []
print(validate(supported, evidence))
