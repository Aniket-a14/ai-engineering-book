from statistics import median

results = {"qwen3:1.7b": (36, 96, [88, 91, 86]), "llama3.2:1b": (15, 96, [100, 103, 98])}
for model, (correct, total, times) in results.items():
    print(f"{model}: accuracy={correct / total:.1%}, p50={median(times)} ms")
