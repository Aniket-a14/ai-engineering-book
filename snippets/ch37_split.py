rows = [("team-a", "train"), ("team-a", "train"), ("team-b", "valid")]
parts = {}
for group, split in rows:
    parts.setdefault(group, set()).add(split)
assert all(len(splits) == 1 for splits in parts.values())
print("groups:", len(parts), "cross-split:", 0)
print("train groups:", 1, "valid groups:", 1)
print("split unit:", "source")
