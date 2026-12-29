from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.pipeline import answer_question

app = FastAPI(title="India Digital Payments RAG API", version="0.1.0")

class QuestionRequest(BaseModel):
    question: str = Field(min_length=5, max_length=2000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(request: QuestionRequest):
    try:
        return answer_question(request.question)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
