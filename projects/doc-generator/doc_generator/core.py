import json
import httpx
from pydantic import BaseModel, Field, ValidationError

class Requirement(BaseModel):
    id: str
    statement: str = Field(min_length=12)
    priority: str = Field(pattern="^(low|medium|high)$")
    source: str = Field(min_length=1)

class MockModel:
    def extract(self, brief, error=None):
        return [{"id": "R1", "statement": "Export the report as PDF", "priority": "high", "source": "The report must be exported as PDF."}]

class OllamaModel:
    def __init__(self, name="qwen3:1.7b", url="http://localhost:11434/api/chat"):
        self.name, self.url = name, url
    def extract(self, brief, error=None):
        prompt = "Return JSON array. Each item: id, statement, priority, source. " + brief
        if error:
            prompt += " Correct the previous schema error: " + error
        response = httpx.post(self.url, json={"model": self.name, "stream": False,
            "format": "json", "messages": [{"role": "user", "content": prompt}]}, timeout=90)
        response.raise_for_status()
        payload = json.loads(response.json()["message"]["content"])
        return payload if isinstance(payload, list) else payload.get("requirements", [])

def generate(brief, model=None):
    if not brief.strip():
        return {"status": "clarify", "items": [], "question": "Please provide a project brief."}
    model = model or MockModel()
    for attempt in range(2):
        raw = model.extract(brief, "validation failed" if attempt else None)
        try:
            if not raw:
                raise ValueError("empty requirements")
            items = [Requirement.model_validate(row) for row in raw]
            return {"status": "ready", "items": [item.model_dump() for item in items]}
        except (ValidationError, json.JSONDecodeError, TypeError, ValueError) as exc:
            if attempt:
                return {"status": "invalid", "items": [], "error": type(exc).__name__}
    return {"status": "invalid", "items": []}

def markdown(result):
    if result["status"] != "ready":
        return f"# Requirements\n\nStatus: {result['status']}"
    rows = ["# Requirements", ""]
    for item in result["items"]:
        rows.append(f"- **{item['id']}** ({item['priority']}): {item['statement']} [Source: {item['source']}]" )
    return "\n".join(rows)
