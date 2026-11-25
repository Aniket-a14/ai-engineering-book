def clamp(value, low, high):
    return max(value, low, high)  # Deliberate bug: wrong operation.

for value in (-2, 4, 15):
    print(f"{value} -> {clamp(value, 0, 10)}")
