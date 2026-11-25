tasks = ["dates", "totals", "citations"]
for task in tasks:
    print("worker: one", "task:", task)
assert len(set(tasks)) == len(tasks)
print("results:", len(tasks))
print("calls:", len(tasks))
print("mode:", "sequential")
