tasks = [("researcher", "model options", "decision note", "compare candidates"),
         ("implementer", "API client", "client.py", "mock test"),
         ("reviewer", "read-only", "findings.md", "reproduce findings")]
for role, scope, output, check in tasks:
    print(f"{role}: {scope} | {output} | {check}")
print("lead: integrate and rerun checks")
