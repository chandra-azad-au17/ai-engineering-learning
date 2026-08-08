from fastapi import FastAPI, Depends
from models.chat_request import ChatRequest
from services.dependencies import get_chat_service
from services.chat_service import ChatService

app = FastAPI()

@app.get("/")
def home():
    return{
        "message": "Welcome to Enterprise AI assistance"
    }

@app.post("/chat")
async def chat(request : ChatRequest):

    chat_service:ChatService = Depends(get_chat_service)
    response = await chat_service.ask(request.question)
    return response