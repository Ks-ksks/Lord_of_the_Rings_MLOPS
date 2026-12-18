from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.agent import ask
from app.config import MODEL

app = FastAPI(
    title="Lord of the Rings MLOps API",
    version="candidate",
)


class AskRequest(BaseModel):
    text: str


class AskResponse(BaseModel):
    request_id: str
    version: str
    model: str
    answer: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {
        "version": app.version,
        "model": MODEL,
    }


@app.post("/ask", response_model=AskResponse)
def ask_endpoint(request: AskRequest):
    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Request text cannot be empty",
        )

    request_id = str(uuid4())

    try:
        answer, _ = ask(request.text)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=str(exc),
        )

    return AskResponse(
        request_id=request_id,
        version=app.version,
        model=MODEL,
        answer=answer,
    )