"""Toy parameter fitting and inference using a finite grid search."""

EXAMPLES = [(1, 15), (2, 20), (3, 25), (4, 30), (5, 35)]


def predict(base, rate, distance):
    return base + rate * distance


def mean_absolute_error(base, rate, examples):
    if not examples:
        raise ValueError("At least one training example is required")
    return sum(abs(predict(base, rate, miles) - actual)
               for miles, actual in examples) / len(examples)


def train(examples):
    # Find the lowest-loss integer parameter pair in this toy search space.
    candidates = ((base, rate) for base in range(21) for rate in range(11))
    return min(candidates, key=lambda pair: mean_absolute_error(*pair, examples))


if __name__ == "__main__":
    weights = train(EXAMPLES)
    print("Learned parameters:", weights)
    print("Training loss (MAE, minutes):", mean_absolute_error(*weights, EXAMPLES))
    print("Inference at six miles:", predict(*weights, 6), "minutes")
