import os

required = ("APP_ENV", "MODEL_NAME", "DATABASE_URL")
missing = [name for name in required if not os.environ.get(name)]
if missing:
    print("not ready: missing " + ", ".join(missing))
else:
    print("configuration present for " + os.environ["APP_ENV"])
    print("model and database values are set")
    print("scope: local configuration preflight")
