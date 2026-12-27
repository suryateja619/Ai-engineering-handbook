from decimal import Decimal
input_tokens, output_tokens = 1200, 300
input_rate, output_rate = Decimal("2"), Decimal("8")
cost = (input_tokens * input_rate + output_tokens * output_rate) / 1_000_000
print("One call:", cost)
print("Two calls:", cost * 2)
assert cost == Decimal("0.0048")
assert cost * 2 == Decimal("0.0096")
