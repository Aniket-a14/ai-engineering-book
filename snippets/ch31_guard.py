allowed = {"read", "search"}
action = ("delete", "notes.txt")
if action[0] not in allowed:
    print("blocked:", action[0])
assert action[0] not in allowed
print("trace:", "action rejected before execution")
print("allowed tools:", len(allowed))
