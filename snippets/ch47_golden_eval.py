CASES = [("nine", "nine"), ("unknown", None)]
def score(answer, expected):
    return expected is None and answer == "I do not know" or expected is not None and expected in answer
for answer, expected in [("The lab opens at nine", "nine"), ("I do not know", None)]:
    print("PASS" if score(answer, expected) else "FAIL")
