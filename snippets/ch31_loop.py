tools = {"search": lambda q: ["guide.md"], "read": lambda p: "## Refunds"}
trace, seen, budget = [], set(), 3
actions = [("search", "refund"), ("read", "guide.md")]
for name, arg in actions:
    key = (name, arg)
    if key in seen or budget == 0: break
    seen.add(key); result = tools[name](arg); budget -= 1
    trace.append((name, result))
print("steps:", len(trace))
print("last observation:", trace[-1][1])
print("budget left:", budget)
