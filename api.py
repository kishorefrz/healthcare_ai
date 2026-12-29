from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from ask import ask
from search_demo import index_file, collection

app = FastAPI()

if collection.count() == 0:
    index_file("health.txt")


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