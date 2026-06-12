from fastapi import APIRouter

from app.controllers.chat_controller import chat_controller
from app.models import ChatRequest, ChatResponse


router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    return await chat_controller(payload)
