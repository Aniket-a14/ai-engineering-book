from math import sqrt

def cosine(a, b):
    return sum(x*y for x, y in zip(a, b)) / (sqrt(sum(x*x for x in a)) * sqrt(sum(y*y for y in b)))

query = [1.0, 0.0]
documents = {"policy-a": [0.9, 0.1], "policy-b": [0.0, 1.0]}
for name, vector in sorted(documents.items(), key=lambda row: cosine(query, row[1]), reverse=True):
    print(name, round(cosine(query, vector), 3))
