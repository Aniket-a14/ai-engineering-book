documents = {"handbook#1": "Project files are kept for 90 days."}
def retrieve(question):
    words = set(question.lower().split())
    matches = [(key, text) for key, text in documents.items() if words & set(text.lower().split())]
    return matches
for question in ("How long are files kept?", "What is the office colour?"):
    hits = retrieve(question)
    print(f"{hits[0][1]} [{hits[0][0]}]" if hits else "I do not know from these documents.")
