def build_prompt(task, context, limits, output):
    return f"Task: {task}\nContext: {context}\nLimits: {limits}\nOutput: {output}"

prompt = build_prompt(
    "summarise this function", "It filters overdue invoices.",
    "Use only supplied code; flag uncertainty.", "Three bullets and one question.",
)
print(prompt)
