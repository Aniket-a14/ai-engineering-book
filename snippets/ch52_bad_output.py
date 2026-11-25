from pydantic import BaseModel, Field, ValidationError
class Requirement(BaseModel):
    statement: str = Field(min_length=12)
    priority: str = Field(pattern="^(low|medium|high)$")
try:
    Requirement.model_validate({"statement": "short", "priority": "urgent"})
except ValidationError as error:
    print("rejected:", error.errors()[0]["type"])
