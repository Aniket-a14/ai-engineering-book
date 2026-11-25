import math

def choose(logits, labels, temperature=1.0, top_k=0, top_p=1.0):
    ranked = sorted(zip(logits, labels), reverse=True)
    if top_k:
        ranked = ranked[:top_k]
    scaled = [score / temperature for score, _ in ranked]
    peak = max(scaled); weights = [math.exp(x - peak) for x in scaled]
    total = sum(weights); kept = []; mass = 0.0
    for (score, label), weight in zip(ranked, weights):
        kept.append((label, weight / total)); mass += weight / total
        if mass >= top_p: break
    return kept

print("top-k=2, top-p=0.90")
for label, probability in choose([2.0, 1.0, 0.1], ["red", "blue", "green"], top_k=2, top_p=0.90):
    print(f"{label}: {probability:.3f}")
