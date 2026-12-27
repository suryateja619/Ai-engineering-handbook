documents = {"p2": {"topic": "returns", "days": 14, "tenant": "A"}}
def answer(question, tenant):
    evidence = {k: v for k, v in documents.items()
                if v["tenant"] == tenant and v["topic"] in question.lower()}
    if not evidence:
        return {"answer": "Not enough evidence", "sources": []}
    key, doc = next(iter(evidence.items()))
    return {"answer": f"{doc['days']} days", "sources": [key]}

assert answer("returns policy", "A") == {"answer": "14 days", "sources": ["p2"]}
assert answer("returns policy", "B")["sources"] == []
print(answer("returns policy", "A"))
