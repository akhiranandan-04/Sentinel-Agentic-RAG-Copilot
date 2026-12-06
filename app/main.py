"""FastAPI server for the Aurora Dynamics Agentic RAG Copilot."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI, File, Header, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.observability import TELEMETRY, build_eval_payload, build_metrics_payload
from app.rag_engine import AgenticRAGEngine

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
ADMIN_API_KEY = os.getenv("ADMIN_API_KEY", "")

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


@app.get("/api/metrics")
def metrics() -> Dict[str, Any]:
    return build_metrics_payload(get_engine())


@app.get("/api/eval")
def eval_metrics() -> Dict[str, Any]:
    try:
        return build_eval_payload()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/chat")
def chat(req: ChatRequest) -> Dict[str, Any]:
    question = req.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    try:
        engine = get_engine()
        result = engine.ask(question)
        TELEMETRY.record_success(question, result)
        return result
    except Exception as exc:
        TELEMETRY.record_error(question, str(exc))
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/api/ingest")
def ingest_document(
    file: UploadFile = File(...),
    x_admin_key: str = Header(default=""),
) -> Dict[str, Any]:
    if ADMIN_API_KEY and x_admin_key != ADMIN_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid admin key.")
    try:
        data = file.file.read()
        return get_engine().add_document(file.filename or "upload.txt", data)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
