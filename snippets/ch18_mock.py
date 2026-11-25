import json
from pydantic import BaseModel, Field, ValidationError
class Requirement(BaseModel):
    statement: str = Field(min_length=8)
    priority: str = Field(pattern="^(must|should|could)$")
for raw in ['{"statement":"Export reports as CSV","priority":"must"}', '{"statement":"","priority":"urgent"}']:
    try:
        item = Requirement.model_validate(json.loads(raw))
        print(f"valid: {item.priority} - {item.statement}")
    except (json.JSONDecodeError, ValidationError) as error:
        print(f"rejected: {type(error).__name__}")
