def choose(known_steps, observation_changes_plan):
    return "agent" if observation_changes_plan else ("workflow" if known_steps else "single call")

choices = [choose(True, False), choose(False, True)]
assert choices == ["workflow", "agent"]
print("known path:", choices[0])
print("uncertain path:", choices[1])
print("runtime choices:", "bounded")
