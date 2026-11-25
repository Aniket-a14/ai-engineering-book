facts = {"hours": {"value": "09:00-17:00", "source": "owner record"}}
intent = "ask_hours"
action = "answer_hours" if intent == "ask_hours" and "hours" in facts else "ask_user"
print(f"action={action}")
print(f"evidence={facts['hours']['source']}")
