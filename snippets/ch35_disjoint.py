train = {"lot-a", "lot-b", "lot-c"}
test = {"lot-d", "lot-e"}
assert train.isdisjoint(test)
print("train groups:", len(train))
print("test groups:", len(test))
print("leakage:", not train.isdisjoint(test))
