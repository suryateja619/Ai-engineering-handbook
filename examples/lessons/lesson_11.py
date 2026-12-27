# (document, owning tenant, illustrative similarity score)
index = [("P1", "A", .91), ("P2", "B", .88), ("P3", "A", .75), ("P4", "A", .60)]
relevant = {"P1", "P4"}
tenant, k = "A", 2

def top_k(rows):
    return [row[0] for row in sorted(rows, key=lambda r: r[2], reverse=True)[:k]]

# Pre-filter: restrict to authorized records, then rank.
returned = top_k([row for row in index if row[1] == tenant])
# Post-filter: rank everything, then drop other tenants. Safe, but it can come up short.
owner = {doc: who for doc, who, _ in index}
post_filtered = [doc for doc in top_k(index) if owner[doc] == tenant]

hits = set(returned) & relevant
recall = len(hits) / len(relevant)
precision = len(hits) / len(returned)  # Denominator: results actually returned
print("Pre-filter:", returned, "Post-filter:", post_filtered)
print("Recall@2:", recall, "Precision@2:", precision)
assert returned == ["P1", "P3"] and post_filtered == ["P1"]
assert recall == precision == 0.5
