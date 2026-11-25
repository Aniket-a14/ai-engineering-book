cases = [("new policy facts", "rag"), ("fixed JSON shape", "prompt"),
         ("stable label style", "evaluate fine-tuning")]
for issue, choice in cases:
    print(f"{issue}: {choice}")
assert len(cases) == 3
