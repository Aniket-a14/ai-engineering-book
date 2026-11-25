template = "Classify this support message as billing, access, or other. Return one label only.\nMessage: {message}"
message = "I cannot reset my password."
prompt = template.format(message=message)
assert "I cannot reset my password." in prompt
print(prompt)
print("variables=message")
