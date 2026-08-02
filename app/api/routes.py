from fastapi import APIRouter

from app.schemas import ChatRequest, ChatResponse
from app.services.chat_service import chat
from app.database.models import get_sessions, get_chat

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    response = chat(
        session_id=request.session_id,
        message=request.message,
    )

    return ChatResponse(response=response)


@router.get("/sessions")
def list_sessions():
    return {
        "sessions": get_sessions()
    }


@router.get("/chat/{session_id}")
def load_chat(session_id: str):
    messages = get_chat(session_id)

    return {
    "messages": [
        {
            "role": role,
            "content": message,
        }
        for role, message in messages
    ]
}