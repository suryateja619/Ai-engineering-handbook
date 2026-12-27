ranked = [("P1", "A"), ("P2", "B"), ("P3", "A"), ("P4", "A")]
relevant = {"P1", "P4"}
tenant = "A"
authorized = [doc for doc, owner in ranked if owner == tenant]
k = 2
hits = set(authorized[:k]) & relevant
recall = len(hits) / len(relevant)
precision = len(hits) / k
print("Recall@2:", recall, "Precision@2:", precision)
assert recall == precision == 0.5
assert "P2" not in authorized
