from pydantic import BaseModel, ValidationError

class ChatRequest(BaseModel):
    message: str
    conversation_id: str

try:
    request = ChatRequest(message="Summarise this", conversation_id="c-17")
    print(f"accepted conversation={request.conversation_id}")
    ChatRequest(message="", conversation_id=4)  # validation boundary
except ValidationError as error:
    print(f"rejected fields={','.join(sorted({'.'.join(map(str, e['loc'])) for e in error.errors()}))}")
    print(f"validation_errors={len(error.errors())}")
