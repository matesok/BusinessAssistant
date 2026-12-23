from fastapi import APIRouter

from src.api.schemas.chat import ChatRequest, ChatResponse
from src.application.conversation_service import invoke_chat

router = APIRouter()


@router.post("/chat")
def chat(chat_request: ChatRequest):
    result = invoke_chat(chat_request.session_id, chat_request.message)
    return ChatResponse(session_id=chat_request.session_id, message=result)
