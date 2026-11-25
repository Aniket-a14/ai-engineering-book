from math import sqrt

def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = sqrt(sum(x*x for x in a)); nb = sqrt(sum(y*y for y in b))
    return dot / (na * nb) if na and nb else 0.0

query = [1.0, 0.0]
rows = [("policy-17", [0.9, 0.1]), ("invoice-483", [0.0, 1.0])]
print("top match:", max(rows, key=lambda row: cosine(query, row[1]))[0])
print("negation needs a labelled test, not cosine alone")
print("exact IDs need metadata or keyword search")
