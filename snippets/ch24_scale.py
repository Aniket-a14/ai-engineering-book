def flat_top(query, rows):
    return sorted(rows, key=lambda row: sum(a*b for a, b in zip(query, row[1])), reverse=True)

items = [(f"d{i}", [float(i), float(10-i)]) for i in range(1, 5)]
print("flat scan checks:", len(items))
print("nearest:", flat_top([1.0, 0.0], items)[0][0])
print("HNSW trades exact scan for a graph index")
print("measure recall against this flat result")
