groups = ["a", "b", "c", "d", "e", "f", "g", "h"]
train, validation = set(groups[:6]), set(groups[6:])
overlap = train & validation
assert not overlap, f"leakage: {overlap}"
print("train groups:", len(train))
print("validation groups:", len(validation))
print("overlap:", len(overlap))
