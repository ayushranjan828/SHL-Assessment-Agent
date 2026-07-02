from fastapi import APIRouter
from app.models import ChatRequest
from app.agent.conversation import chat

router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "ok"
    }


@router.post("/chat")
def chat_route(request: ChatRequest):
    return chat(request.messages)