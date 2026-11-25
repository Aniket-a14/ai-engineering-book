evidence = "The order number is 4812."
for index, position in enumerate(("beginning", "middle", "end")):
    context = ["Background."] * 5
    context[index * 2] = evidence
    found = next(i for i, line in enumerate(context) if "4812" in line)
    print(f"{position}: evidence_at={found}")
