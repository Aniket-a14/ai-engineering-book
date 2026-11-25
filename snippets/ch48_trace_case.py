def trace(request_id, stages):
    for name, result in stages:
        print(f"{request_id} {name}: {result}")
trace("r-17", [("retrieve", "policy#1"), ("validate", "citation missing")])
