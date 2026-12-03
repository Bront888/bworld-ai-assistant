from fastapi import FastAPI
from pydantic import BaseModel
from app.rag import answer_question

app = FastAPI(title='Bworld AI Assistant')

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Bworld AI Assistant is running. POST to /chat"}

@app.post("/chat")
def chat(req: ChatRequest):
    return answer_question(req.question)