from pydantic import BaseModel, Field, ValidationError

class Requirement(BaseModel):
    id: str
    statement: str = Field(min_length=12)
    priority: str

try:
    item = Requirement.model_validate({"id": "R1", "statement": "Export the approved report as PDF", "priority": "high"})
    print(item.model_dump_json())
except ValidationError as error:
    print(error.errors()[0]["loc"], error.errors()[0]["type"])
