from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(..., description="Unique chat session ID")
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    response: str