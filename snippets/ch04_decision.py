options = {
    "SQLite": {"local": 5, "easy setup": 5, "many writers": 2},
    "PostgreSQL": {"local": 4, "easy setup": 2, "many writers": 5},
    "Chroma": {"local": 5, "easy setup": 3, "many writers": 2},
}
weights = {"local": 2, "easy setup": 3, "many writers": 1}
for name, scores in options.items():
    total = sum(scores[k] * weights[k] for k in weights)
    print(f"{name}: {total}")
print("scores are judgement, not benchmark results")
