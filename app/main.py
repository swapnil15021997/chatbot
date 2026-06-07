

from fastapi import FastAPI
from pydantic import BaseModel
from app.model import chat_model
from app.memory import save_history, load_history

app = FastAPI()

class ChatRequest(BaseModel):
    session_id: str
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    history = load_history(req.session_id)

    history, response = chat_model.generate(history, req.message)

    save_history(req.session_id, history)

    return {"response": response}