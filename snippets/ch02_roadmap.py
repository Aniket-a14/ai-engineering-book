steps = [
    ("load notes", "known text file", "print note count"),
    ("search notes", "loaded notes", "show matching passage"),
    ("answer with source", "matching passage", "show source or abstain"),
]
for number, (name, needs, proof) in enumerate(steps, 1):
    print(f"{number}. {name}: needs {needs}; proof: {proof}")
