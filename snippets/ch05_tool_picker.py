choices = [
    ("explain a term", "chat", "check facts"),
    ("edit files", "repo agent", "review diff and tests"),
    ("repeat a report", "workflow", "check inputs"),
    ("add app inference", "model API", "validate output"),
]
for task, tool, check in choices:
    print(f"{task} -> {tool}; check: {check}")
