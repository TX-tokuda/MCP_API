from fastapi import APIRouter, HTTPException

from schemas.chat import ChatRequest, ChatResponse
from services.llm import generate_reply

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        reply = generate_reply(request.message)
        return ChatResponse(reply=reply)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))