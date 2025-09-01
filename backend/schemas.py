from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(..., example=["What are your hours?"])

class ChatResponse(BaseModel):
    reply: str = Field(..., examples=["We are open 9am–5pm, Monday to Friday."])