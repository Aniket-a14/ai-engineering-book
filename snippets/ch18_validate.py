import json
from pydantic import BaseModel, Field, ValidationError
import httpx

def chat(model, prompt, schema=None, **options):
    body = {"model": model, "stream": False, "think": False,
            "messages": [{"role": "user", "content": prompt}],
            "options": {"temperature": 0, **options}}
    if schema:
        body["format"] = schema
    r = httpx.post("http://localhost:11434/api/chat", json=body, timeout=120)
    r.raise_for_status()
    return r.json()

class Requirement(BaseModel):
    statement: str = Field(min_length=8)
    priority: str = Field(pattern="^(must|should|could)$")

reply = chat("qwen3:4b", "Extract one requirement from: The system must export reports as CSV. Return JSON.",
             schema=Requirement.model_json_schema(), num_predict=100)
try:
    item = Requirement.model_validate(json.loads(reply["message"]["content"]))
    print(item.model_dump_json())
    print("validation=passed")
    print(f"model={reply['model']}")
except (json.JSONDecodeError, ValidationError) as error:
    print(f"invalid output: {type(error).__name__}")
