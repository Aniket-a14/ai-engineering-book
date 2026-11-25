plan = ["inspect", "extract", "verify"]
state = {"done": [], "failed": []}
for step in plan:
    ok = step != "extract"
    if not ok:
        state["failed"].append(step); break
    state["done"].append(step)
print("done:", ",".join(state["done"]))
print("failed:", ",".join(state["failed"]))
print("next:", "repair extract")
