import hashlib
import json

def cache_key(model, prompt, user_scope):
    payload = json.dumps([model, prompt, user_scope], separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()[:12]

print("same request:", cache_key("local-v1", "hello", "team-a") == cache_key("local-v1", "hello", "team-a"))
print("different scope:", cache_key("local-v1", "hello", "team-a") != cache_key("local-v1", "hello", "team-b"))
print("key length:", len(cache_key("local-v1", "hello", "team-a")))
