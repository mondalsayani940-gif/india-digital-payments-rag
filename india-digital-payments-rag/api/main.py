from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from src.pipeline import answer_question


app = FastAPI(
    title="India Digital Payments & Consumer Rights Assistant",
    description=(
        "Evidence-based RAG API for Indian digital payments, "
        "UPI issues, fraud awareness and consumer grievance information."
    ),
    version="0.1.0"
)


class QuestionRequest(BaseModel):
    question: str = Field(
        min_length=5,
        max_length=2000,
        description="Enter a question about digital payments or consumer rights."
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        value = value.strip()

        if len(value) < 5:
            raise ValueError("Question must contain at least 5 non-space characters.")

        return value


class SourceItem(BaseModel):
    source: str | None = None
    page: int | None = None
    chunk_id: str | None = None
    rerank_score: float | None = None


class AnswerResponse(BaseModel):
    query: str
    answer: str
    sources: list[SourceItem]
    retrieved_count: int
    reranked_count: int


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "India Digital Payments RAG API"
    }


@app.post("/ask", response_model=AnswerResponse)
def ask(request: QuestionRequest):
    try:
        return answer_question(request.question)

    except FileNotFoundError as exc:
        raise HTTPException(
            status_code=503,
            detail=str(exc)
        ) from exc

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing the question."
        ) from exc
