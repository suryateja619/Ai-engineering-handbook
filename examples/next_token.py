"""Toy greedy decoding. These scores are fictional, not from a real LLM."""

def greedy_decode(probabilities: dict[str, float]) -> str:
    if not probabilities:
        raise ValueError("At least one candidate is required")
    return max(probabilities, key=probabilities.__getitem__)

if __name__ == "__main__":
    print(greedy_decode({"bug": .52, "issue": .25, "code": .15, "other": .08}))
