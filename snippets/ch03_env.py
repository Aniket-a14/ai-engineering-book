import os
name = "MODEL_API_KEY"
value = os.environ.get(name)
print(f"{name}: {'set' if value else 'not set'}")
print("secret printed: no")
print("check: environment setting only")
