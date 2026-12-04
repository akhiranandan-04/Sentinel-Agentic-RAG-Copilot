"""FastAPI server for the Aurora Dynamics Agentic RAG Copilot."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.rag_engine import AgenticRAGEngine

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Aurora Dynamics Agentic RAG Copilot",
    description="Enterprise-style Agentic RAG Copilot with LangGraph, Pinecone, Groq/OpenCode, and Web Search fallback.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

_engine: AgenticRAGEngine | None = None


def get_engine() -> AgenticRAGEngine:
    global _engine
    if _engine is None:
        _engine = AgenticRAGEngine()
    return _engine


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)


@app.on_event("startup")
def startup_event():
    get_engine()


@app.get("/")
def serve_ui():
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/api/health")
def health() -> Dict[str, Any]:
    engine = get_engine()
    return {"status": "ok", **engine.stats()}


@app.post("/api/chat")
def chat(req: ChatRequest) -> Dict[str, Any]:
    question = req.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    try:
        engine = get_engine()
        return engine.ask(question)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
