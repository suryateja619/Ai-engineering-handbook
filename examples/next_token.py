"""Toy greedy decoding. These scores are fictional, not from a real LLM."""

def greedy_decode(probabilities: dict[str, float]) -> str:
    if not probabilities:
        raise ValueError("At least one candidate is required")
    return max(probabilities, key=probabilities.__getitem__)

if __name__ == "__main__":
    probabilities = {"bug": .52, "issue": .25, "code": .15, "other": .08}
    next_token = greedy_decode(probabilities)
    print("Selected token:", next_token)
    print(f"Selected probability: {probabilities[next_token]:.2f} ({probabilities[next_token]:.0%})")
