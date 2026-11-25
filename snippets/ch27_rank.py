def mrr(rankings, relevant):
    total = 0.0
    for ranking, wanted in zip(rankings, relevant):
        total += 1 / (ranking.index(wanted) + 1) if wanted in ranking else 0
    return total / len(rankings)

runs = [["remote", "leave", "hours"], ["hours", "leave", "remote"]]
print(f"MRR: {mrr(runs, ['remote', 'leave']):.3f}")
print("MRR checks the first relevant result rank.")
print("It does not judge answer support or citation truth.")
