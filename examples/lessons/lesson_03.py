import math
query = 2.0
keys = [1.0, 0.0]
values = [10.0, 30.0]
scores = [query * k for k in keys]
weights = [math.exp(s - max(scores)) for s in scores]
weights = [w / sum(weights) for w in weights]
result = sum(w * v for w, v in zip(weights, values))
print("Weights:", [round(w, 3) for w in weights])
print("Weighted value:", round(result, 3))
assert weights[0] > weights[1] and 10 < result < 20
