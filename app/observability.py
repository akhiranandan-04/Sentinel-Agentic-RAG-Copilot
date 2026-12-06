"""Read-only observability data for the Analysis dashboard.

This module never mutates the RAG engine, graph, retrieval, grading, prompts, or
chat response. It only records non-blocking request telemetry and builds a
read-only metrics payload from existing engine stats, eval artifacts, and the
upload registry.
"""

from __future__ import annotations

import json
import math
import os
import pickle
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from app.rag_engine import (
    DOCUMENT_TYPES,
    INDEX_NAME,
    MAX_RETRIES,
    MAX_UPLOAD_BYTES,
    NAMESPACE,
    UPLOAD_REGISTRY_PATH,
)

BASE_DIR = Path(__file__).resolve().parent
ARTIFACTS_DIR = BASE_DIR.parent / "artifacts"
EVAL_RAGAS_PATH = ARTIFACTS_DIR / "eval_ragas.json"
EVAL_RANX_PATH = ARTIFACTS_DIR / "eval_ranx.json"
CHUNKS_PATH = ARTIFACTS_DIR / "chunks_v3.pkl"
TELEMETRY_PATH = ARTIFACTS_DIR / "telemetry.json"

MAX_EVENTS = 400
MAX_TRACE_ROWS = 14
EMBEDDING_DIMENSION = 384


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


def _read_json(path: Path) -> Optional[Dict[str, Any]]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def _percentile(values: Iterable[float], pct: float) -> Optional[float]:
    ordered = sorted(float(v) for v in values)
    if not ordered:
        return None
    if len(ordered) == 1:
        return ordered[0]
    rank = (len(ordered) - 1) * (pct / 100.0)
    low = math.floor(rank)
    high = math.ceil(rank)
    if low == high:
        return ordered[int(rank)]
    return ordered[low] + (ordered[high] - ordered[low]) * (rank - low)


def _round_ms(value: Optional[float]) -> Optional[int]:
    return None if value is None else int(round(value))


def _token_estimate(text: str) -> int:
    return max(1, int(round(len(text or "") / 4.0)))


class TelemetryStore:
    """Thread-safe, best-effort runtime counters persisted as JSON."""

    def __init__(self, path: Path = TELEMETRY_PATH) -> None:
        self.path = path
        self.lock = threading.Lock()
        self.data: Dict[str, Any] = self._load()

    def _blank(self) -> Dict[str, Any]:
        return {
            "started_at": _iso(_utc_now()),
            "total_queries": 0,
            "total_errors": 0,
            "total_retries": 0,
            "total_tokens_in": 0,
            "total_tokens_out": 0,
            "source_totals": {
                "private_kb": 0,
                "web_search": 0,
                "direct": 0,
                "insufficient_evidence": 0,
            },
            "daily": {},
            "events": [],
        }

    def _load(self) -> Dict[str, Any]:
        data = _read_json(self.path)
        if not isinstance(data, dict):
            return self._blank()
        base = self._blank()
        for key in (
            "started_at",
            "total_queries",
            "total_errors",
            "total_retries",
            "total_tokens_in",
            "total_tokens_out",
        ):
            if key in data:
                base[key] = data[key]
        if isinstance(data.get("source_totals"), dict):
            for key in base["source_totals"]:
                try:
                    base["source_totals"][key] = int(data["source_totals"].get(key, 0))
                except Exception:
                    pass
        if isinstance(data.get("daily"), dict):
            base["daily"] = data["daily"]
        if isinstance(data.get("events"), list):
            base["events"] = data["events"][-MAX_EVENTS:]
        return base

    def _save_locked(self) -> None:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self.data, indent=2, ensure_ascii=False), encoding="utf-8")
            tmp.replace(self.path)
        except Exception:
            pass

    def _bump_day(
        self, day: str, queries: int, tokens_in: int, tokens_out: int, source: str = ""
    ) -> None:
        row = self.data["daily"].setdefault(
            day,
            {
                "queries": 0,
                "tokens_in": 0,
                "tokens_out": 0,
                "sources": {
                    "private_kb": 0,
                    "web_search": 0,
                    "direct": 0,
                    "insufficient_evidence": 0,
                },
            },
        )
        row["queries"] = int(row.get("queries", 0)) + queries
        row["tokens_in"] = int(row.get("tokens_in", 0)) + tokens_in
        row["tokens_out"] = int(row.get("tokens_out", 0)) + tokens_out
        sources = row.setdefault(
            "sources",
            {
                "private_kb": 0,
                "web_search": 0,
                "direct": 0,
                "insufficient_evidence": 0,
            },
        )
        if source in sources:
            sources[source] = int(sources.get(source, 0)) + queries

    def record_success(self, question: str, result: Dict[str, Any], fallback_latency_ms: int = 0) -> None:
        try:
            now = _utc_now()
            source = str(result.get("source_used") or "")
            if source not in self.data["source_totals"]:
                source = "insufficient_evidence"
            answer = str(result.get("answer") or "")
            kb_sources = result.get("kb_sources") or []
            web_sources = result.get("web_sources") or []
            context_chars = 0
            for item in kb_sources[:10]:
                if isinstance(item, dict):
                    context_chars += len(str(item.get("snippet") or ""))
            for item in web_sources[:5]:
                if isinstance(item, dict):
                    context_chars += len(str(item.get("title") or "")) + len(str(item.get("url") or ""))
            tokens_in = _token_estimate(question) + _token_estimate(" " * context_chars) + 220
            tokens_out = _token_estimate(answer)
            trace = result.get("trace") or []
            trace_rows = []
            if isinstance(trace, list):
                for row in trace[:MAX_TRACE_ROWS]:
                    if isinstance(row, dict):
                        trace_rows.append(
                            {
                                "node": str(row.get("node") or ""),
                                "detail": str(row.get("detail") or ""),
                            }
                        )
            latency_ms = int(result.get("latency_ms") or fallback_latency_ms or 0)
            retry_count = int(result.get("retry_count") or 0)
            event = {
                "ts": _iso(now),
                "day": now.strftime("%Y-%m-%d"),
                "hour": now.strftime("%Y-%m-%dT%H"),
                "question": (question or "")[:240],
                "source_used": source,
                "source_label": result.get("source_label") or "",
                "latency_ms": latency_ms,
                "retry_count": retry_count,
                "kb_grade": result.get("kb_grade") or "",
                "web_grade": result.get("web_grade") or "",
                "tokens_in": tokens_in,
                "tokens_out": tokens_out,
                "trace": trace_rows,
            }
            with self.lock:
                self.data["total_queries"] = int(self.data.get("total_queries", 0)) + 1
                self.data["total_retries"] = int(self.data.get("total_retries", 0)) + (1 if retry_count else 0)
                self.data["total_tokens_in"] = int(self.data.get("total_tokens_in", 0)) + tokens_in
                self.data["total_tokens_out"] = int(self.data.get("total_tokens_out", 0)) + tokens_out
                self.data["source_totals"][source] = int(self.data["source_totals"].get(source, 0)) + 1
                self._bump_day(now.strftime("%Y-%m-%d"), 1, tokens_in, tokens_out, source)
                self.data.setdefault("events", []).append(event)
                self.data["events"] = self.data["events"][-MAX_EVENTS:]
                self._save_locked()
        except Exception:
            pass

    def record_error(self, question: str, message: str, latency_ms: int = 0) -> None:
        try:
            now = _utc_now()
            text = str(message or "")[:400]
            event = {
                "ts": _iso(now),
                "day": now.strftime("%Y-%m-%d"),
                "hour": now.strftime("%Y-%m-%dT%H"),
                "question": (question or "")[:240],
                "source_used": "error",
                "source_label": "Error",
                "latency_ms": int(latency_ms or 0),
                "retry_count": 0,
                "kb_grade": "",
                "web_grade": "",
                "tokens_in": 0,
                "tokens_out": 0,
                "error": text,
                "rate_limited": ("429" in text or "rate limit" in text.lower()),
                "trace": [],
            }
            with self.lock:
                self.data["total_errors"] = int(self.data.get("total_errors", 0)) + 1
                self.data.setdefault("events", []).append(event)
                self.data["events"] = self.data["events"][-MAX_EVENTS:]
                self._save_locked()
        except Exception:
            pass

    def snapshot(self) -> Dict[str, Any]:
        now = _utc_now()
        cutoff = now - timedelta(hours=24)
        with self.lock:
            data = json.loads(json.dumps(self.data))
        events = []
        for event in data.get("events", []):
            try:
                ts = datetime.fromisoformat(str(event.get("ts")))
            except Exception:
                continue
            if ts >= cutoff and event.get("source_used") != "error":
                events.append(event)

        latencies = [int(e.get("latency_ms") or 0) for e in events if int(e.get("latency_ms") or 0) > 0]
        source_counts = {
            "private_kb": 0,
            "web_search": 0,
            "direct": 0,
            "insufficient_evidence": 0,
        }
        for event in events:
            source = str(event.get("source_used") or "")
            if source in source_counts:
                source_counts[source] += 1
        total_24h = len(events)
        retries_24h = sum(1 for e in events if int(e.get("retry_count") or 0) > 0)
        web_attempts = 0
        web_success = 0
        for event in events:
            trace = event.get("trace") or []
            attempted = any(
                isinstance(row, dict) and row.get("node") == "Web Search" for row in trace
            )
            if attempted:
                web_attempts += 1
                if event.get("source_used") == "web_search":
                    web_success += 1
        rate_limited = 0
        for event in data.get("events", []):
            try:
                ts = datetime.fromisoformat(str(event.get("ts")))
            except Exception:
                ts = None
            if ts and ts >= cutoff and event.get("rate_limited"):
                rate_limited += 1

        hourly = self._hourly(events, now)
        daily = self._daily(now)
        today_key = now.strftime("%Y-%m-%d")
        month_key = now.strftime("%Y-%m")
        today = data.get("daily", {}).get(today_key, {})
        month_tokens = 0
        for key, row in data.get("daily", {}).items():
            if str(key).startswith(month_key):
                month_tokens += int(row.get("tokens_in", 0)) + int(row.get("tokens_out", 0))
        tokens_in_total = int(data.get("total_tokens_in", 0))
        tokens_out_total = int(data.get("total_tokens_out", 0))

        recent_traces = []
        for event in reversed(data.get("events", [])):
            if event.get("source_used") == "error":
                continue
            recent_traces.append(event)
            if len(recent_traces) >= 8:
                break

        lifetime_total = int(data.get("total_queries", 0))
        return {
            "started_at": data.get("started_at"),
            "mode": "live" if lifetime_total >= 3 else "warming",
            "total_queries": lifetime_total,
            "queries_24h": total_24h,
            "errors_total": int(data.get("total_errors", 0)),
            "rate_limited_24h": rate_limited,
            "avg_latency_ms": _round_ms(sum(latencies) / len(latencies)) if latencies else None,
            "p50_latency_ms": _round_ms(_percentile(latencies, 50)),
            "p95_latency_ms": _round_ms(_percentile(latencies, 95)),
            "p99_latency_ms": _round_ms(_percentile(latencies, 99)),
            "source_counts_24h": source_counts,
            "source_totals": data.get("source_totals", {}),
            "retry_total": int(data.get("total_retries", 0)),
            "retry_rate": (retries_24h / total_24h) if total_24h else None,
            "kb_hit_rate": (source_counts["private_kb"] / total_24h) if total_24h else None,
            "web_fallback_rate": (source_counts["web_search"] / total_24h) if total_24h else None,
            "insufficient_rate": (source_counts["insufficient_evidence"] / total_24h) if total_24h else None,
            "web_attempts_24h": web_attempts,
            "web_success_24h": web_success,
            "web_success_rate": (web_success / web_attempts) if web_attempts else None,
            "tokens_today": int(today.get("tokens_in", 0)) + int(today.get("tokens_out", 0)),
            "tokens_today_in": int(today.get("tokens_in", 0)),
            "tokens_today_out": int(today.get("tokens_out", 0)),
            "tokens_month": month_tokens,
            "tokens_in_total": tokens_in_total,
            "tokens_out_total": tokens_out_total,
            "tokens_total": tokens_in_total + tokens_out_total,
            "tokens_estimated": True,
            "hourly": hourly,
            "daily": daily,
            "recent_traces": recent_traces,
        }

    def _hourly(self, events: List[Dict[str, Any]], now: datetime) -> List[Dict[str, Any]]:
        buckets: Dict[str, List[Dict[str, Any]]] = {}
        for event in events:
            key = str(event.get("hour") or "")
            buckets.setdefault(key, []).append(event)
        rows = []
        for offset in range(23, -1, -1):
            ts = (now - timedelta(hours=offset)).replace(minute=0, second=0, microsecond=0)
            key = ts.strftime("%Y-%m-%dT%H")
            items = buckets.get(key, [])
            latencies = [int(e.get("latency_ms") or 0) for e in items if int(e.get("latency_ms") or 0) > 0]
            counts = {"private_kb": 0, "web_search": 0, "direct": 0, "insufficient_evidence": 0}
            for item in items:
                source = str(item.get("source_used") or "")
                if source in counts:
                    counts[source] += 1
            rows.append(
                {
                    "hour": key,
                    "label": ts.strftime("%H:%M"),
                    "total": len(items),
                    "sources": counts,
                    "p50_ms": _round_ms(_percentile(latencies, 50)),
                    "p95_ms": _round_ms(_percentile(latencies, 95)),
                    "p99_ms": _round_ms(_percentile(latencies, 99)),
                    "tokens_in": sum(int(e.get("tokens_in") or 0) for e in items),
                    "tokens_out": sum(int(e.get("tokens_out") or 0) for e in items),
                    "retries": sum(1 for e in items if int(e.get("retry_count") or 0) > 0),
                }
            )
        return rows

    def _daily(self, now: datetime) -> List[Dict[str, Any]]:
        with self.lock:
            daily = json.loads(json.dumps(self.data.get("daily", {})))
        rows = []
        for offset in range(6, -1, -1):
            ts = (now - timedelta(days=offset)).replace(hour=0, minute=0, second=0, microsecond=0)
            key = ts.strftime("%Y-%m-%d")
            row = daily.get(key, {})
            rows.append(
                {
                    "day": key,
                    "label": ts.strftime("%a"),
                    "queries": int(row.get("queries", 0)),
                    "tokens": int(row.get("tokens_in", 0)) + int(row.get("tokens_out", 0)),
                    "sources": row.get("sources", {}),
                }
            )
        return rows


TELEMETRY = TelemetryStore()
_CONTENT_LOCK = threading.Lock()
_CONTENT_CACHE: Optional[Dict[str, Any]] = None


def index_content_stats() -> Dict[str, Any]:
    global _CONTENT_CACHE
    with _CONTENT_LOCK:
        if _CONTENT_CACHE is not None:
            return _CONTENT_CACHE
        result = {
            "chunk_count": 0,
            "characters": 0,
            "tokens_estimate": 0,
            "available": False,
        }
        try:
            with CHUNKS_PATH.open("rb") as handle:
                payload = pickle.load(handle)
            chunks = payload.get("chunks", []) if isinstance(payload, dict) else []
            characters = 0
            for chunk in chunks:
                characters += len(str(getattr(chunk, "page_content", "") or ""))
            result.update(
                {
                    "chunk_count": len(chunks),
                    "characters": characters,
                    "tokens_estimate": int(round(characters / 4.0)),
                    "available": True,
                }
            )
        except Exception:
            pass
        _CONTENT_CACHE = result
        return result


def _file_mtime(path: Path) -> Optional[str]:
    try:
        return datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).isoformat(timespec="seconds")
    except Exception:
        return None


def _env_check(name: str, required: bool = True, note: str = "") -> Dict[str, Any]:
    value = os.getenv(name, "")
    configured = bool(str(value).strip())
    if configured:
        status = "ok"
        detail = "Configured"
    elif required:
        status = "error"
        detail = "Missing"
    else:
        status = "neutral"
        detail = "Optional"
    return {
        "name": name,
        "required": required,
        "configured": configured,
        "status": status,
        "detail": detail,
        "note": note,
    }


def build_metrics_payload(engine: Any, telemetry: TelemetryStore = TELEMETRY) -> Dict[str, Any]:
    snapshot = telemetry.snapshot()
    engine_error = ""
    stats: Dict[str, Any] = {}
    try:
        stats = engine.stats()
    except Exception as exc:
        engine_error = str(exc)

    uploads = {}
    try:
        if UPLOAD_REGISTRY_PATH.exists():
            raw = json.loads(UPLOAD_REGISTRY_PATH.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                uploads = raw
    except Exception:
        pass

    vector_count = int(stats.get("vector_count") or 0)
    document_count = int(stats.get("document_count") or 0)
    content = index_content_stats()
    env_checks = [
        _env_check("GROQ_API_KEY", True, "Primary LLM provider"),
        _env_check("TAVILY_API_KEY", True, "Primary web search provider"),
        _env_check("PINECONE_API_KEY", True, "Vector store"),
        _env_check("OPENCODE_API_KEY", False, "Optional fallback LLM"),
        _env_check("ADMIN_API_KEY", False, "Locks /api/ingest when set"),
    ]
    required_missing = [
        item["name"] for item in env_checks if item["required"] and not item["configured"]
    ]

    upload_dates = []
    for value in uploads.values():
        if isinstance(value, dict):
            for key in ("uploaded_at", "indexed_at", "timestamp"):
                if value.get(key):
                    upload_dates.append(str(value[key]))
    last_upload = max(upload_dates) if upload_dates else None

    checks = [
        {
            "id": "groq",
            "group": "Environment",
            "label": "GROQ_API_KEY",
            "value": "Configured" if env_checks[0]["configured"] else "Missing",
            "status": env_checks[0]["status"],
            "detail": env_checks[0]["note"],
        },
        {
            "id": "tavily",
            "group": "Environment",
            "label": "TAVILY_API_KEY",
            "value": "Configured" if env_checks[1]["configured"] else "Missing",
            "status": env_checks[1]["status"],
            "detail": env_checks[1]["note"],
        },
        {
            "id": "pinecone",
            "group": "Environment",
            "label": "PINECONE_API_KEY",
            "value": "Configured" if env_checks[2]["configured"] else "Missing",
            "status": env_checks[2]["status"],
            "detail": env_checks[2]["note"],
        },
        {
            "id": "index",
            "group": "Vector store",
            "label": "Index + namespace",
            "value": f"{INDEX_NAME} / {NAMESPACE}",
            "status": "ok" if not engine_error else "error",
            "detail": "Reachable" if not engine_error else engine_error[:120],
        },
        {
            "id": "embedding",
            "group": "Runtime",
            "label": "Embedding model",
            "value": stats.get("embedding_model") or "Not loaded",
            "status": "ok" if stats.get("embedding_model") else "error",
            "detail": f"{EMBEDDING_DIMENSION} dimensions",
        },
        {
            "id": "documents",
            "group": "Vector store",
            "label": "Documents / chunks",
            "value": f"{document_count} docs / {vector_count:,} chunks",
            "status": "ok" if document_count else "warning",
            "detail": "Each vector is an indexed chunk",
        },
        {
            "id": "uploads",
            "group": "Ingestion",
            "label": "Upload registry",
            "value": f"{len(uploads)} uploaded document{'s' if len(uploads) != 1 else ''}",
            "status": "ok" if not uploads else "ok",
            "detail": "Registry readable",
        },
        {
            "id": "upload_limit",
            "group": "Ingestion",
            "label": "Max upload size",
            "value": f"{MAX_UPLOAD_BYTES // (1024 * 1024)} MB",
            "status": "ok",
            "detail": "PDF, DOCX, TXT, MD",
        },
        {
            "id": "retry",
            "group": "Graph guard",
            "label": "Retry guard",
            "value": f"MAX_RETRIES = {MAX_RETRIES}",
            "status": "ok",
            "detail": "Web rewrite retry cap",
        },
        {
            "id": "model",
            "group": "Runtime",
            "label": "Model / temperature",
            "value": str(stats.get("model") or "Unavailable"),
            "status": "ok" if stats.get("model") else "error",
            "detail": "temperature 0.0",
        },
        {
            "id": "opencode",
            "group": "Environment",
            "label": "OPENCODE_API_KEY",
            "value": "Configured" if env_checks[3]["configured"] else "Optional",
            "status": env_checks[3]["status"],
            "detail": env_checks[3]["note"],
        },
        {
            "id": "admin",
            "group": "Environment",
            "label": "ADMIN_API_KEY",
            "value": "Configured" if env_checks[4]["configured"] else "Optional",
            "status": env_checks[4]["status"],
            "detail": env_checks[4]["note"],
        },
    ]

    completeness_total = len([c for c in checks if c["group"] != "Environment" or c["id"] in {"groq", "tavily", "pinecone"}])
    completeness_ok = len(
        [c for c in checks if (c["group"] != "Environment" or c["id"] in {"groq", "tavily", "pinecone"}) and c["status"] == "ok"]
    )
    status = "healthy"
    if required_missing or engine_error or vector_count <= 0 or snapshot.get("rate_limited_24h", 0) > 0:
        status = "degraded"

    token_limit = 200_000
    tokens_today = int(snapshot.get("tokens_today") or 0)
    return {
        "status": status,
        "status_detail": (
            "All required services are configured"
            if status == "healthy"
            else "One or more required services need attention"
        ),
        "environment": (os.getenv("APP_ENV") or os.getenv("ENVIRONMENT") or "local").title(),
        "generated_at": _iso(_utc_now()),
        "engine": {
            "index_name": stats.get("index_name") or INDEX_NAME,
            "namespace": stats.get("namespace") or NAMESPACE,
            "vector_count": vector_count,
            "document_count": document_count,
            "uploaded_document_count": int(stats.get("uploaded_document_count") or 0),
            "model": stats.get("model") or "",
            "embedding_model": stats.get("embedding_model") or "",
            "embedding_dimension": EMBEDDING_DIMENSION,
            "temperature": 0.0,
            "documents": stats.get("documents") or [],
        },
        "checks": checks,
        "completeness": {
            "ok": completeness_ok,
            "total": completeness_total,
            "required_missing": required_missing,
        },
        "upload_registry": {
            "count": len(uploads),
            "entries": list(uploads.values())[:20],
            "last_upload": last_upload,
        },
        "index_content": {
            **content,
            "last_reindex": _file_mtime(CHUNKS_PATH),
        },
        "runtime": snapshot,
        "limits": {
            "groq_tpd": token_limit,
            "tokens_today": tokens_today,
            "tokens_remaining": max(0, token_limit - tokens_today),
            "tokens_estimated": True,
            "tavily_monthly_credits": 1000,
            "pinecone_note": "Serverless quota is account-managed and not exposed by the engine.",
        },
        "eval_files": {
            "ragas": str(EVAL_RAGAS_PATH.name),
            "ranx": str(EVAL_RANX_PATH.name),
            "ragas_updated": _file_mtime(EVAL_RAGAS_PATH),
            "ranx_updated": _file_mtime(EVAL_RANX_PATH),
        },
        "document_types": list(DOCUMENT_TYPES.values()),
    }


def build_eval_payload() -> Dict[str, Any]:
    ragas = _read_json(EVAL_RAGAS_PATH)
    ranx = _read_json(EVAL_RANX_PATH)
    if ragas is None and ranx is None:
        raise FileNotFoundError("Evaluation files are not available.")
    return {
        "ragas": ragas or {},
        "ranx": ranx or {},
        "files": {
            "ragas": str(EVAL_RAGAS_PATH),
            "ranx": str(EVAL_RANX_PATH),
            "ragas_updated": _file_mtime(EVAL_RAGAS_PATH),
            "ranx_updated": _file_mtime(EVAL_RANX_PATH),
        },
        "generated_at": _iso(_utc_now()),
    }
