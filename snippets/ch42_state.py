state = {"goal": "answer opening-hours question", "mood": "calm", "memory": {"hours": "09:00-17:00"}}
turn = {"text": "When do you close?", "intent": "ask_hours"}

if turn["intent"] == "ask_hours":
    action = "answer_from_memory"
else:
    action = "ask_for_clarification"

print(f"goal={state['goal']}")
print(f"action={action}; fact={state['memory']['hours']}")
print("source=opening-hours record")
