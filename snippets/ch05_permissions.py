actions = [
    ("read project files", "allow"),
    ("edit a project file", "scope to task"),
    ("delete user data", "confirm first"),
    ("send an external message", "explicit approval"),
]
for action, rule in actions:
    print(f"{action}: {rule}")
