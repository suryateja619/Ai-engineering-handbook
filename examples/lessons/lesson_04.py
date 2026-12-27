from math import sqrt
def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    return dot / (sqrt(sum(x*x for x in a)) * sqrt(sum(y*y for y in b)))

query = (1, 0.1)
docs = {"reset": (0.9, 0.2), "shipping": (0.1, 1)}
ranked = sorted(docs, key=lambda d: cosine(query, docs[d]), reverse=True)
print([(name, round(cosine(query, docs[name]), 3)) for name in ranked])
assert ranked[0] == "reset"
