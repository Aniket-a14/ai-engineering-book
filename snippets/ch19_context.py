items = [("system rule", 4, 1), ("current question", 3, 1), ("old greeting", 8, 0)]
budget, used, chosen = 10, 0, []
for text, tokens, priority in sorted(items, key=lambda row: -row[2]):
    if used + tokens <= budget:
        chosen.append(text)
        used += tokens
print(f"included={chosen}")
print(f"tokens={used}/{budget}")
print("omitted=['old greeting']")
