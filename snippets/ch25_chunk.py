def split_text(text, limit=6):
    words = text.split()
    return [" ".join(words[i:i+limit]) for i in range(0, len(words), limit)]

policy = "Remote work is allowed two days each week with manager approval."
for i, chunk in enumerate(split_text(policy), start=1):
    print(f"policy#{i}: {chunk}")
print("Keep heading and source ID beside every chunk.")
print("Check that a chunk does not cut a key condition.")
