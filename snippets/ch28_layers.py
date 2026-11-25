import re

def extract_preference(message):
    match = re.search(r"I prefer (.+)", message, re.I)
    return match.group(1).strip(".!? ") if match else None

def rolling_summary(messages, limit=2):
    return " | ".join(messages[-limit:])

turns = ["We discussed lunch", "I prefer concise replies", "Please explain SQLite"]
print("extracted preference:", extract_preference(turns[1]))
print("summary:", rolling_summary(turns))
print("keep original messages for exact history")
