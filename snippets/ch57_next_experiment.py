"""Choose the next check that challenges an important assumption."""
assumptions = [
    {"claim": "Users can access the source folder", "tested": True},
    {"claim": "Delete removes stored content", "tested": False},
]
next_check = next((item["claim"] for item in assumptions if not item["tested"]), None)
print("next check:", next_check or "all listed assumptions tested")
