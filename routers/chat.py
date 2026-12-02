
from fastapi import APIRouter
from chatbot import ChatBot
from schemas import ChatRequest, ChatResponse


router = APIRouter(tags=["Chat"])

bot = ChatBot()


@router.post("/chat", response_model=ChatResponse)
def chat_with_bot(request: ChatRequest):

    reply = bot.get_reply(request.message)

    return {
        "reply": reply
    }
