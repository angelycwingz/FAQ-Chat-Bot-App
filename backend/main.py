from typing import Annotated

from fastapi import FastAPI, Body
from schemas import ChatRequest, ChatResponse
from chatbot import match_intent

# Add CORS middleware for Streamlit compatibility!
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="FAQ Chat Bot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; restrict in prod!
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    reply = match_intent(request.message)
    return ChatResponse(reply=reply)
