from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X = [[0], [1], [8], [9], [2], [10]]
y = [0, 0, 1, 1, 0, 1]
groups = ["a", "b", "c", "d", "e", "f"]
train, test = next(GroupShuffleSplit(test_size=0.34, random_state=4).split(X, y, groups))
assert set(groups[i] for i in train).isdisjoint(groups[i] for i in test)
model = make_pipeline(StandardScaler(), LogisticRegression()).fit([X[i] for i in train], [y[i] for i in train])
print("train rows:", len(train), "test rows:", len(test))
print("overlap:", len(set(groups[i] for i in train) & set(groups[i] for i in test)))
print("split:", "group-aware")
