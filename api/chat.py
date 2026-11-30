from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel  # fastapi

from api.auth import authenticate
from ai.conversation import generate_answer

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(data: ChatRequest, x_api_key: str = Header(...)):
    authenticate(x_api_key)

    if not data.message.strip():
        raise HTTPException(status_code=400, detail="Message is empty")

    try:
        return generate_answer(data.message)
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
