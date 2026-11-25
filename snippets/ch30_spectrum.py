tasks = ["find overdue invoices", "explain an unknown invoice issue"]
for task in tasks:
    design = "workflow" if task.startswith("find") else "agent"
    calls = 1 if design == "workflow" else 3
    print(f"{task}: {design}, budget={calls}")
print("designs compared:", len(tasks))
