def tokens_per_second(tokens, seconds):
    return tokens / seconds if seconds else 0

rate = tokens_per_second(120, 6)
print("throughput:", round(rate, 1), "tokens/s")
print("compare:", "same prompts, model, and output limit")
print("quality:", "score separately")
assert rate == 20
