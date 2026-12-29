from fastapi import FastAPI
from pydantic import BaseModel
from ask import ask
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("index.html")

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_endpoint(body: Question):
    return {
        "answer": ask(body.question),
        "disclaimer": "This is general information, not medical advice.",
    }

