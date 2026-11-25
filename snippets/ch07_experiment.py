def clamp(value, low, high):
    return min(max(value, low), high)

for value in (-2, 4, 15):
    result = clamp(value, 0, 10)
    assert 0 <= result <= 10
    print(f"{value} -> {result}: PASS")
