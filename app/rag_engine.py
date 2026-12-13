"""Agentic RAG Copilot engine powered by LangGraph, Pinecone, Groq/OpenCode, and Web Search."""

from __future__ import annotations

import hashlib
import io
import json
import math
import os
import re
import threading
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Literal
from typing_extensions import TypedDict

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from langchain_pinecone import PineconeVectorStore
from langgraph.graph import END, START, StateGraph
from pinecone import Pinecone
from pydantic import BaseModel, Field

load_dotenv()

INDEX_NAME = "industry-agentic-rag-kb"
NAMESPACE = "langgraph-agentic-rag"
MAX_RETRIES = 1

UPLOAD_EXTENSIONS = {".pdf", ".txt", ".md", ".docx"}
UPLOAD_REGISTRY_PATH = Path(__file__).resolve().parent.parent / "artifacts" / "uploads_registry.json"
MAX_UPLOAD_BYTES = 20 * 1024 * 1024

DOCUMENT_TYPES = {
    "00_company_overview.md": "Company Overview & Internal Handbook",
    "01_employee_handbook_hr_policy.md": "Employee Handbook & HR Policy",
    "02_leave_and_attendance_policy.md": "Leave & Attendance Policy",
    "03_employee_directory.md": "Employee Directory",
    "04_payroll_and_salary_structure.md": "Payroll & Salary Structure",
    "05_payments_and_expense_reimbursement.md": "Payments & Expense Reimbursement Policy",
    "06_it_security_policy.md": "IT Security Policy",
    "07_benefits_insurance_and_gratuity.md": "Benefits, Insurance & Gratuity Policy",
    "08_code_of_conduct.md": "Code of Conduct",
}

DOCUMENT_CODES = {
    "00_company_overview.md": "CO-00",
    "01_employee_handbook_hr_policy.md": "HR-HB",
    "02_leave_and_attendance_policy.md": "LV-02",
    "03_employee_directory.md": "DIR-03",
    "04_payroll_and_salary_structure.md": "PAY-04",
    "05_payments_and_expense_reimbursement.md": "FIN-05",
    "06_it_security_policy.md": "IT-06",
    "07_benefits_insurance_and_gratuity.md": "BEN-07",
    "08_code_of_conduct.md": "COC-08",
}

SOURCE_LABELS = {
    "private_kb": "Private KB",
    "web_search": "Web Search",
    "direct": "Direct answer",
    "insufficient_evidence": "Insufficient evidence",
}

GENERIC_SOURCE_RE = re.compile(
    r"(based on (the )?aurora dynamics (private )?(kb|knowledge base)"
    r"|answer\s*\(based on web search\)"
    r"|source type\s*[:=]\s*[\"']?(private\s*)?(kb|knowledge base|web\s*search|web))"
    ,
    re.IGNORECASE,
)

SIMPLE_CHAT_RE = re.compile(
    r"^(?:(?:hi|hello|hey|hiya|yo)(?:\s+(?:there|team|everyone|folks))?"
    r"|good\s+(?:morning|afternoon|evening)"
    r"|(?:thanks|thank\s+you)(?:\s+(?:so\s+much|a\s+lot|very\s+much))?"
    r"|bye|goodbye|see\s+you(?:\s+later)?"
    r"|how\s+are\s+you(?:\s+doing)?"
    r"|who\s+are\s+you"
    r"|what\s+can\s+you\s+do"
    r"|help"
    r"|ok(?:ay)?|cool|great|nice)"
    r"[\s!.?]*$",
    re.IGNORECASE,
)


def _is_simple_chat(question: str) -> bool:
    return bool(SIMPLE_CHAT_RE.match((question or "").strip()))


COMPANY_TOPIC_RE = re.compile(
    r"\b(aurora|aurorasense|employee|employees|hr|human resources|payroll|salary|salaries|"
    r"pay band|leave|casual leave|sick leave|earned leave|privilege leave|holiday|attendance|"
    r"late|work from home|wfh|hybrid|probation|notice period|benefits|insurance|gratuity|"
    r"provident fund|pf|reimbursement|expense|vendor|payment|it security|password|mfa|"
    r"data classification|code of conduct|gift|confidentiality|handbook|directory|"
    r"onboarding|separation|resign\w*|dependents?|term[- ]life|accident cover|health cover)\b",
    re.IGNORECASE,
)

EXTERNAL_STRONG_RE = re.compile(
    r"\b(weather|forecast|news|headline|stock price|share price|exchange rate|"
    r"repo rate|reverse repo|rbi|epf|interest rate|inflation|gdp|cpi|fuel price|gold price|"
    r"who won|match score|election result|current (?:president|prime minister|ceo)|"
    r"latest (?:news|updates?)|stock market|sensex|nifty|bitcoin|crypto)\b",
    re.IGNORECASE,
)

EXTERNAL_WEAK_RE = re.compile(
    r"\b(statutory|government|regulation|regulations|law|laws|act|amendment|notification|"
    r"ceiling|tax slab|income tax|labour law|labor law)\b",
    re.IGNORECASE,
)

RECENCY_RE = re.compile(
    r"\b(latest|current|currently|today|tonight|now|right now|this (?:week|month|year)|"
    r"as of|recent|recently|up[- ]to[- ]date|20(?:2[5-9]|[3-9]\d))\b",
    re.IGNORECASE,
)

GENERAL_DIRECT_RE = re.compile(
    r"\b(what does .{0,40} (?:stand for|mean)|what is the difference between|"
    r"difference between|define|definition of|"
    r"explain (?:the )?(?:concept|difference|idea|meaning)|"
    r"why should|why do (?:we|you|systems)|what is a (?:rag|llm|api|database|vector|"
    r"embedding|neural|model|prompt)|how does (?:a |an |the )?(?:rag|llm|api|database|"
    r"vector|embedding|neural|model|prompt)|capital of)\b",
    re.IGNORECASE,
)

FINANCIAL_GOV_RE = re.compile(
    r"\b(repo rate|reverse repo|rbi|epf|provident fund|gratuity|income tax|tax slab|"
    r"cpi|inflation|gdp|statutory|labour law|labor law|ministry of|government|"
    r"budget|fiscal|monetary policy|sebi|irdai|msp|minimum wage|pension|ppf|nps)\b",
    re.IGNORECASE,
)

EXTERNAL_CONTEXT_RE = re.compile(
    r"\b(india|indian|government|statutory|ministry|official|law|legal|regulation|"
    r"regulations)\b",
    re.IGNORECASE,
)

INTERNAL_MARKER_RE = re.compile(
    r"\b(aurora|aurorasense|our|internal|handbook|company policy|hr portal)\b",
    re.IGNORECASE,
)

OFFICIAL_SITE_HINTS = [
    (re.compile(r"\brbi\b|repo rate|reverse repo|monetary policy", re.IGNORECASE), "rbi.org.in"),
    (re.compile(r"\bepf\b|provident fund|\bppf\b", re.IGNORECASE), "epfindia.gov.in"),
    (re.compile(r"\bcpi\b|inflation|mospi|mopspi", re.IGNORECASE), "mospi.gov.in"),
    (re.compile(r"income tax|tax slab|income-tax", re.IGNORECASE), "incometax.gov.in"),
    (
        re.compile(r"gratuity|labour law|labor law|minimum wage|pension", re.IGNORECASE),
        "labour.gov.in",
    ),
    (re.compile(r"\bsebi\b", re.IGNORECASE), "sebi.gov.in"),
    (re.compile(r"\birdai\b", re.IGNORECASE), "irdai.gov.in"),
]


def _official_query(query: str) -> str:
    hints = []
    for pattern, site in OFFICIAL_SITE_HINTS:
        hint = f"site:{site}"
        if pattern.search(query or "") and hint not in hints:
            hints.append(hint)
    return (query or "") + (" " + " ".join(hints) if hints else "")

KB_GRADE_STOPWORDS = {
    "a", "about", "after", "all", "also", "an", "and", "any", "are", "as", "at",
    "aurora", "be", "before", "by", "can", "company", "current", "currently", "date",
    "do", "does", "during", "dynamics", "employee", "employees", "for", "from", "get",
    "has", "have", "how", "i", "if", "in", "into", "is", "it", "just", "latest", "long",
    "many", "me", "month", "more", "most", "much", "my", "need", "no", "not", "now",
    "of", "on", "only", "or", "our", "over", "please", "policy", "policies", "recent",
    "recently", "should", "so", "someone", "something", "tell", "than", "that", "the",
    "their", "there", "today", "to", "under", "was", "we", "week", "what", "when",
    "where", "which", "who", "why", "will", "with", "would", "year", "yes", "you", "your",
}


def _route_for_question(question: str) -> tuple:
    q = question or ""
    if _is_simple_chat(q):
        return "direct", "Routed to direct answer (greeting/simple chat)"
    if EXTERNAL_STRONG_RE.search(q):
        return "web", "Routed to Web Search (live external information)"
    if re.search(r"\baurora\b", q, re.IGNORECASE):
        return "kb", "Routed to Private KB (company-specific; private KB first)"
    if EXTERNAL_WEAK_RE.search(q) and RECENCY_RE.search(q):
        return "web", "Routed to Web Search (current external/statutory information)"
    if COMPANY_TOPIC_RE.search(q):
        return "kb", "Routed to Private KB (company policy; private KB first)"
    if GENERAL_DIRECT_RE.search(q):
        return "direct", "Routed to direct answer (general knowledge)"
    if EXTERNAL_WEAK_RE.search(q):
        return "web", "Routed to Web Search (external information)"
    return "kb", "Routed to Private KB (private KB first)"


def _external_search_allowed(question: str) -> bool:
    q = question or ""
    if _is_simple_chat(q):
        return False
    if EXTERNAL_STRONG_RE.search(q):
        return True
    if INTERNAL_MARKER_RE.search(q):
        return False
    if EXTERNAL_CONTEXT_RE.search(q):
        return True
    if COMPANY_TOPIC_RE.search(q):
        return False
    if EXTERNAL_WEAK_RE.search(q):
        return True
    return False


def _question_terms(question: str) -> list:
    words = re.findall(r"[a-z0-9][a-z0-9\-/]*", (question or "").lower())
    terms = []
    for word in words:
        cleaned = word.strip("-/")
        if len(cleaned) < 3 or cleaned.isdigit() or cleaned in KB_GRADE_STOPWORDS:
            continue
        if cleaned not in terms:
            terms.append(cleaned)
    return terms


def _lexical_kb_grade(question: str, docs) -> tuple:
    if EXTERNAL_STRONG_RE.search(question or ""):
        return "", ""
    terms = _question_terms(question)
    if not terms or not docs:
        return "", ""
    haystack = " ".join((doc.page_content or "").lower() for doc in docs)
    haystack = re.sub(r"[^a-z0-9\s\-/]", " ", haystack)
    matched = [
        term
        for term in terms
        if re.search(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])", haystack)
    ]
    coverage = len(matched) / len(terms)
    if len(matched) >= 2 and coverage >= 0.6:
        return "good", f"lexical match {len(matched)}/{len(terms)} terms"
    return "", ""


RETRIEVAL_HINTS = [
    (
        re.compile(
            r"pre[- ]existing|waiting period|health insurance|top[- ]up|dependent|"
            r"group health|term[- ]life|accident cover|gratuity|insurance",
            re.IGNORECASE,
        ),
        "group health insurance benefits dependents waiting period life accident gratuity",
    ),
    (
        re.compile(
            r"casual leave|sick leave|earned leave|privilege leave|leave|encash|carry",
            re.IGNORECASE,
        ),
        "leave entitlements casual sick earned privilege carry forward encashment",
    ),
    (
        re.compile(r"notice period|resign|separation|probation|serve", re.IGNORECASE),
        "notice period separation resignation probation",
    ),
    (
        re.compile(
            r"attendance|late|10:30|hybrid|work from home|wfh|office|working hours",
            re.IGNORECASE,
        ),
        "attendance rules hybrid office working hours",
    ),
    (
        re.compile(r"salary|payroll|pay band|compensation|ctc|increment", re.IGNORECASE),
        "payroll salary structure pay band compensation",
    ),
    (
        re.compile(r"reimbursement|expense|vendor|payment|invoice", re.IGNORECASE),
        "expense reimbursement payments vendor invoice",
    ),
    (
        re.compile(
            r"password|mfa|it security|data classification|incident|phishing|device",
            re.IGNORECASE,
        ),
        "IT security policy password MFA data classification incident",
    ),
    (
        re.compile(
            r"code of conduct|gift|confidentiality|conflict of interest|harassment",
            re.IGNORECASE,
        ),
        "code of conduct gifts confidentiality conflict of interest",
    ),
    (
        re.compile(
            r"aurorasense|product catalogue|company overview|what does aurora",
            re.IGNORECASE,
        ),
        "Aurora Dynamics company overview product catalogue AuroraSense",
    ),
]


def _expand_query(question: str) -> str:
    hints = []
    for pattern, text in RETRIEVAL_HINTS:
        if pattern.search(question or "") and text not in hints:
            hints.append(text)
    return (question or "") + (" " + " ".join(hints) if hints else "")


def _file_name(source: str) -> str:
    return re.split(r"[\\/]", source or "")[-1]


def _document_type(source: str) -> str:
    name = _file_name(source)
    if name in DOCUMENT_TYPES:
        return DOCUMENT_TYPES[name]
    stem = re.sub(r"\.(pdf|md|txt|docx)$", "", name, flags=re.IGNORECASE)
    return stem.replace("_", " ").strip().title() or "Private KB Document"


def _document_code(source: str) -> str:
    name = _file_name(source)
    if name in DOCUMENT_CODES:
        return DOCUMENT_CODES[name]
    return "KB"


def _clean_section(section: str) -> str:
    text = re.sub(r"\s+", " ", section or "").strip()
    if " > " in text:
        text = text.split(" > ", 1)[1].strip()
    return text.strip(" >")


def _clean_snippet(text: str, limit: int = 380) -> str:
    text = re.sub(r"^\[[^\]]*\]\s*", "", text or "")
    text = re.sub(r"[#*_>`|]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


def _kb_source_record(doc: Document) -> Dict[str, Any]:
    source = doc.metadata.get("source", "")
    section = _clean_section(
        doc.metadata.get("section") or doc.metadata.get("header_2", "")
    )
    return {
        "source": source,
        "doc_type": doc.metadata.get("doc_type") or _document_type(source),
        "doc_code": doc.metadata.get("doc_code") or _document_code(source),
        "file_name": _file_name(source),
        "section": section,
        "snippet": _clean_snippet(doc.page_content),
        "chunk_id": doc.metadata.get("chunk_id", ""),
    }


def _aggregate_source_documents(
    kb_sources: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    order: List[str] = []
    aggregated: Dict[str, Dict[str, Any]] = {}
    for src in kb_sources:
        key = src["doc_type"]
        if key not in aggregated:
            order.append(key)
            aggregated[key] = {
                "doc_type": key,
                "doc_code": src.get("doc_code", "KB"),
                "file_name": src.get("file_name", ""),
                "chunks": 0,
                "sections": [],
            }
        entry = aggregated[key]
        entry["chunks"] += 1
        section = src.get("section", "")
        if section and section not in entry["sections"]:
            entry["sections"].append(section)
    return [aggregated[key] for key in order]


def _strip_generic_source_lines(text: str) -> str:
    lines = (text or "").splitlines()
    kept = [line for line in lines if not GENERIC_SOURCE_RE.search(line)]
    return "\n".join(kept).strip()


def _format_kb_footer(documents: List[Dict[str, Any]]) -> str:
    parts: List[str] = []
    for doc in documents:
        sections = doc.get("sections", [])
        section = sections[0] if sections else ""
        label = doc.get("doc_type", "Private KB Document")
        parts.append(f"{label} — {section}" if section else label)
    return "**Sources:** " + "; ".join(parts) if parts else ""


def _extract_web_sources(web_text: str) -> List[Dict[str, str]]:
    sources: List[Dict[str, str]] = []
    seen = set()
    current_title = ""
    for raw_line in (web_text or "").splitlines():
        line = raw_line.strip()
        lower = line.lower()
        if lower.startswith("title:"):
            current_title = line.split(":", 1)[1].strip()
        elif lower.startswith("url:"):
            url = line.split(":", 1)[1].strip()
            if url and url not in seen:
                seen.add(url)
                domain = re.sub(r"^https?://", "", url).split("/")[0]
                sources.append(
                    {
                        "title": current_title or domain,
                        "url": url,
                        "site": domain,
                    }
                )
    return sources[:8]


class EvidenceGrade(BaseModel):
    grade: Literal["good", "weak"] = Field(
        description="good means evidence can answer the question; weak means not enough evidence."
    )


class AgentState(TypedDict):
    question: str
    current_query: str
    kb_docs: List[Document]
    web_results: str
    kb_grade: str
    web_grade: str
    answer: str
    source_used: str
    retry_count: int
    retry_target: str
    failed_route: str
    trace: List[Dict[str, str]]


class WebSearchTool:
    """Web search with Tavily primary and layered keyless fallbacks."""

    def __init__(self, max_results: int = 5, fetch_articles: int = 4):
        self.max_results = max_results
        self.fetch_articles = fetch_articles
        self._tavily = None
        self._tavily_failed = False
        self.wiki_headers = {
            "User-Agent": "AgenticRAGDemo/1.0 (https://example.com; contact@example.com)"
        }
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0 Safari/537.36"
            ),
            "Accept-Language": "en-US,en;q=0.9",
        }
        try:
            from langchain_tavily import TavilySearch

            self._tavily = TavilySearch(
                max_results=max_results,
                topic="general",
                include_answer=True,
                include_raw_content=False,
            )
        except Exception:
            pass

    def _duckduckgo(self, query: str) -> Dict[str, Any]:
        response = requests.post(
            "https://html.duckduckgo.com/html/",
            data={"q": query},
            headers=self.headers,
            timeout=15,
        )
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        results = []
        for block in soup.select(".result")[: self.max_results]:
            link = block.select_one(".result__a")
            snippet = block.select_one(".result__snippet")
            if not link:
                continue
            results.append(
                {
                    "title": link.get_text(" ", strip=True),
                    "url": link.get("href", ""),
                    "content": snippet.get_text(" ", strip=True) if snippet else "",
                }
            )
        return {"answer": "", "results": results}

    def _bing_general(self, query: str) -> Dict[str, Any]:
        response = requests.get(
            "https://www.bing.com/search",
            params={
                "q": query,
                "cc": "IN",
                "setlang": "en-IN",
                "form": "QBLH",
            },
            headers=self.headers,
            timeout=15,
        )
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        results = []
        for block in soup.select("li.b_algo")[: self.max_results]:
            link = block.select_one("h2 a")
            if not link or not link.get("href"):
                continue
            snippet = block.select_one(".b_caption p") or block.select_one("p")
            results.append(
                {
                    "title": link.get_text(" ", strip=True),
                    "url": self._resolve_bing_url(link.get("href", "")),
                    "content": snippet.get_text(" ", strip=True) if snippet else "",
                }
            )
        return {"answer": "", "results": results}

    def _resolve_bing_url(self, url: str) -> str:
        if "bing.com/ck/a" not in url:
            return url
        try:
            import base64
            from urllib.parse import parse_qs, urlparse

            value = parse_qs(urlparse(url).query).get("u", [""])[0]
            if value.startswith("a1"):
                value = value[2:]
                value += "=" * (-len(value) % 4)
                decoded = base64.urlsafe_b64decode(value).decode("utf-8", "ignore")
                if decoded.startswith("http"):
                    return decoded
        except Exception:
            return url
        return url

    def _filter_relevant_results(
        self, query: str, results: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        stop = {
            "the", "and", "for", "with", "from", "what", "when", "where", "which",
            "who", "why", "how", "latest", "current", "recent", "recently", "today",
            "india", "indian", "does", "did", "are", "was", "were", "will", "would",
            "can", "could", "should", "about", "into", "than", "this", "that",
            "these", "those", "their", "there", "have", "has", "had", "not", "but",
            "its", "our", "your", "you", "all", "any", "may", "also", "more", "most",
            "much", "very", "just", "only", "over", "under", "after", "before",
            "between", "during", "such", "other", "same", "some", "each", "both",
            "few", "week", "month", "year", "years",
        }
        tokens = {
            token
            for token in re.findall(r"[a-z]{3,}", (query or "").lower())
            if token not in stop
        }
        if not tokens:
            return results
        relevant = []
        for result in results:
            haystack = " ".join(
                str(result.get(key, "")) for key in ("title", "content", "url")
            ).lower()
            matched = [token for token in tokens if token in haystack]
            if len(matched) >= 2:
                relevant.append(result)
            elif len(matched) == 1 and (len(tokens) == 1 or len(matched[0]) >= 6):
                relevant.append(result)
        return relevant

    def _rank_official(
        self, results: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        official_domains = (
            "gov.in",
            "rbi.org.in",
            "epfindia.gov.in",
            "mospi.gov.in",
            "incometax.gov.in",
            "pib.gov.in",
            "nic.in",
            "india.gov.in",
        )

        def rank(result: Dict[str, Any]) -> int:
            haystack = f"{result.get('url', '')} {result.get('title', '')}".lower()
            return 0 if any(domain in haystack for domain in official_domains) else 1

        return sorted(results, key=rank)

    def _article_text(self, url: str) -> str:
        try:
            response = requests.get(
                url, headers=self.headers, timeout=12, allow_redirects=True
            )
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            for tag in soup(["script", "style", "nav", "header", "footer", "aside"]):
                tag.decompose()
            paragraphs = [
                p.get_text(" ", strip=True)
                for p in soup.select("article p, main p, p")
            ]
            text = " ".join(p for p in paragraphs if len(p) > 70)
            if not text:
                meta = soup.find("meta", attrs={"name": "description"})
                text = meta.get("content", "") if meta else ""
            return re.sub(r"\s+", " ", text)[:1800]
        except Exception:
            return ""

    def _news_rss(self, url: str, params: Dict[str, str], enrich: bool = True) -> Dict[str, Any]:
        response = requests.get(url, params=params, headers=self.headers, timeout=15)
        response.raise_for_status()
        root = ET.fromstring(response.content)
        results = []
        for item in root.findall(".//item")[: self.max_results]:
            title = (item.findtext("title") or "").strip()
            link = (item.findtext("link") or "").strip()
            description = re.sub(r"<[^>]+>", " ", item.findtext("description") or "")
            content = re.sub(r"\s+", " ", description).strip()
            results.append({"title": title, "url": link, "content": content})
        if enrich:
            for result in results[: self.fetch_articles]:
                if result["url"]:
                    article = self._article_text(result["url"])
                    if article:
                        result["content"] = article
        return {"answer": "", "results": results}

    def _bing_news(self, query: str) -> Dict[str, Any]:
        return self._news_rss(
            "https://www.bing.com/news/search",
            {"q": query, "format": "RSS"},
        )

    def _google_news(self, query: str) -> Dict[str, Any]:
        return self._news_rss(
            "https://news.google.com/rss/search",
            {"q": query, "hl": "en-IN", "gl": "IN", "ceid": "IN:en"},
            enrich=False,
        )

    def _wikipedia(self, query: str) -> Dict[str, Any]:
        search = requests.get(
            "https://en.wikipedia.org/w/api.php",
            params={
                "action": "query",
                "list": "search",
                "srsearch": query,
                "format": "json",
                "srlimit": 3,
            },
            headers=self.wiki_headers,
            timeout=15,
        ).json()
        hits = search.get("query", {}).get("search", [])
        results = []
        for hit in hits[: self.max_results]:
            title = hit.get("title", "")
            extract = requests.get(
                "https://en.wikipedia.org/w/api.php",
                params={
                    "action": "query",
                    "prop": "extracts",
                    "explaintext": 1,
                    "titles": title,
                    "format": "json",
                    "exintro": 1,
                },
                headers=self.wiki_headers,
                timeout=15,
            ).json()
            pages = extract.get("query", {}).get("pages", {})
            text = ""
            for page in pages.values():
                text = page.get("extract", "")
            results.append(
                {
                    "title": title,
                    "url": "https://en.wikipedia.org/wiki/" + title.replace(" ", "_"),
                    "content": re.sub(r"\s+", " ", text)[:1200],
                }
            )
        return {"answer": "", "results": results}

    def _wikipedia_supplement(self, query: str) -> Dict[str, Any]:
        stop = {
            "what", "when", "where", "which", "who", "whom", "whose", "why", "how",
            "the", "and", "for", "with", "from", "that", "this", "these", "those",
            "latest", "current", "recent", "today", "year", "years", "as", "of", "in",
            "on", "at", "to", "is", "are", "was", "were", "be", "been", "being",
            "does", "do", "did", "can", "could", "should", "would", "will",
            "statutory", "statute", "legal", "law", "act", "ceiling", "limit",
            "india", "indian", "2024", "2025", "2026", "2027",
        }
        tokens = [
            t.lower()
            for t in re.findall(r"[A-Za-z][A-Za-z0-9-]{3,}", query)
            if t.lower() not in stop
        ]
        if not tokens:
            return {"answer": "", "results": []}

        variants = [query]
        legal_signal = any(
            w in query.lower()
            for w in ("india", "indian", "statutory", "act", "law", "legal", "regulation", "compliance", "ceiling")
        )
        if legal_signal:
            topic_query = " ".join(tokens)
            variants.extend([topic_query + " act", topic_query + " law", topic_query + " India act"])

        seen_titles = set()
        results = []
        for variant in variants:
            if results:
                break
            try:
                search = requests.get(
                    "https://en.wikipedia.org/w/api.php",
                    params={
                        "action": "query",
                        "list": "search",
                        "srsearch": variant,
                        "format": "json",
                        "srlimit": 5,
                    },
                    headers=self.wiki_headers,
                    timeout=15,
                ).json()
            except Exception:
                continue
            for hit in search.get("query", {}).get("search", []):
                title = hit.get("title", "")
                if not title or title in seen_titles:
                    continue
                if not any(t in title.lower() for t in tokens):
                    continue
                seen_titles.add(title)
                try:
                    extract = requests.get(
                        "https://en.wikipedia.org/w/api.php",
                        params={
                            "action": "query",
                            "prop": "extracts",
                            "explaintext": 1,
                            "titles": title,
                            "format": "json",
                        },
                        headers=self.wiki_headers,
                        timeout=15,
                    ).json()
                except Exception:
                    continue
                text = ""
                for page in extract.get("query", {}).get("pages", {}).values():
                    text = page.get("extract", "")
                if not text:
                    continue
                results.append(
                    {
                        "title": title,
                        "url": "https://en.wikipedia.org/wiki/" + title.replace(" ", "_"),
                        "content": re.sub(r"\s+", " ", text)[:3500],
                    }
                )
                break
        return {"answer": "", "results": results}

    def _ddg_instant(self, query: str) -> Dict[str, Any]:
        data = requests.get(
            "https://api.duckduckgo.com/",
            params={"q": query, "format": "json", "no_html": 1},
            headers=self.headers,
            timeout=15,
        ).json()
        results = []
        abstract = data.get("AbstractText", "")
        if abstract:
            results.append(
                {
                    "title": data.get("Heading", query),
                    "url": data.get("AbstractURL", ""),
                    "content": abstract,
                }
            )
        for topic in data.get("RelatedTopics", [])[: self.max_results]:
            if isinstance(topic, dict) and topic.get("Text"):
                results.append(
                    {
                        "title": topic.get("Text", "")[:120],
                        "url": topic.get("FirstURL", ""),
                        "content": topic.get("Text", ""),
                    }
                )
        return {"answer": "", "results": results}

    def invoke(self, payload: Dict[str, str]) -> Dict[str, Any]:
        query = payload.get("query", "")
        financial_gov = bool(FINANCIAL_GOV_RE.search(query or ""))
        search_query = _official_query(query) if financial_gov else query
        if self._tavily and not self._tavily_failed:
            try:
                res = self._tavily.invoke({"query": search_query})
                if isinstance(res, dict) and res.get("results"):
                    relevant = self._filter_relevant_results(query, res["results"])
                    if relevant:
                        res["results"] = (
                            self._rank_official(relevant)
                            if financial_gov
                            else relevant
                        )
                        return res
                if isinstance(res, dict) and res.get("error"):
                    self._tavily_failed = True
            except Exception:
                self._tavily_failed = True

        if financial_gov:
            combined = []
            seen = set()
            providers = [
                self._bing_general,
                self._google_news,
                self._ddg_instant,
            ]
            for provider in providers:
                provider_query = (
                    search_query if provider is self._bing_general else query
                )
                try:
                    result = provider(provider_query)
                    for item in self._filter_relevant_results(
                        query, result.get("results") or []
                    ):
                        key = item.get("url") or item.get("title", "")
                        if key in seen:
                            continue
                        seen.add(key)
                        combined.append(item)
                except Exception:
                    pass
                if len(combined) >= self.max_results:
                    break
                time.sleep(0.25)
            combined = self._rank_official(combined)[: self.max_results]
            return {"answer": "", "results": combined}

        providers = [
            self._duckduckgo,
            self._bing_news,
            self._google_news,
            self._wikipedia,
            self._ddg_instant,
        ]
        for provider in providers:
            try:
                result = provider(query)
                relevant = self._filter_relevant_results(
                    query, result.get("results") or []
                )
                if relevant:
                    result["results"] = relevant
                    try:
                        supplement = self._wikipedia_supplement(query)
                        if supplement.get("results"):
                            existing = {
                                r.get("url", "") for r in result["results"]
                            }
                            for item in supplement["results"]:
                                if item.get("url", "") not in existing:
                                    result["results"].append(item)
                                    existing.add(item.get("url", ""))
                    except Exception:
                        pass
                    return result
            except Exception:
                pass
            time.sleep(0.25)

        try:
            supplement = self._wikipedia_supplement(query)
            if supplement.get("results"):
                return supplement
        except Exception:
            pass
        return {"answer": "", "results": []}


def build_llm():
    """Prefer OpenCode inference when a usable key exists, else use Groq."""
    opencode_key = os.getenv("OPENCODE_API_KEY")
    if opencode_key:
        try:
            from langchain_openai import ChatOpenAI

            candidate = ChatOpenAI(
                model=os.getenv("OPENCODE_MODEL", "deepseek-v4.1-flash-free"),
                api_key=opencode_key,
                base_url=os.getenv(
                    "OPENCODE_BASE_URL",
                    "https://opencode.ai/inference/openai/v1",
                ),
                temperature=0,
            )
            candidate.invoke("Reply with OK.")
            return candidate, candidate.model_name
        except Exception:
            pass

    model_name = "openai/gpt-oss-20b"
    return ChatGroq(model=model_name, temperature=0), f"groq/{model_name}"


class HFEndpointEmbeddings(Embeddings):
    """Lightweight 384-dim MiniLM embeddings via Hugging Face Inference API (no PyTorch required)."""

    API_URL = (
        "https://router.huggingface.co/hf-inference/models/"
        "sentence-transformers/all-MiniLM-L6-v2/pipeline/feature-extraction"
    )

    def __init__(self, api_token: str, timeout: int = 30):
        self.api_token = api_token
        self.timeout = timeout

    @staticmethod
    def _normalize(vec: List[float]) -> List[float]:
        norm = math.sqrt(sum(x * x for x in vec))
        return [x / norm for x in vec] if norm > 0 else vec

    def _request_embeddings(self, inputs: List[str]) -> List[List[float]]:
        resp = requests.post(
            self.API_URL,
            headers={"Authorization": f"Bearer {self.api_token}"},
            json={"inputs": inputs, "options": {"wait_for_model": True}},
            timeout=self.timeout,
        )
        resp.raise_for_status()
        data = resp.json()
        vectors: List[List[float]] = []
        for item in data:
            if item and isinstance(item[0], list):
                # Mean-pool token embeddings if 2D matrix is returned
                dim = len(item[0])
                n_tok = len(item)
                pooled = [sum(tok[i] for tok in item) / n_tok for i in range(dim)]
                vectors.append(self._normalize(pooled))
            else:
                vectors.append(self._normalize([float(x) for x in item]))
        return vectors

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []
        out: List[List[float]] = []
        for i in range(0, len(texts), 16):
            out.extend(self._request_embeddings(texts[i : i + 16]))
        return out

    def embed_query(self, text: str) -> List[float]:
        return self._request_embeddings([text])[0]


def build_embeddings() -> tuple[Embeddings, str]:
    """Use HF Inference API when HF_TOKEN is set; otherwise fall back to local MiniLM."""
    hf_token = (os.getenv("HF_TOKEN") or os.getenv("HUGGINGFACEHUB_API_TOKEN") or "").strip()
    if hf_token:
        return HFEndpointEmbeddings(api_token=hf_token), "hf-inference/all-MiniLM-L6-v2"

    from langchain_huggingface import HuggingFaceEmbeddings

    local = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        encode_kwargs={"normalize_embeddings": True},
    )
    return local, "local/all-MiniLM-L6-v2"


class AgenticRAGEngine:
    """Singleton engine holding embeddings, Pinecone retriever, LLM, and compiled LangGraph."""

    def __init__(self):
        self.embeddings, self.embedding_mode = build_embeddings()
        self.pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
        self.index = self.pc.Index(INDEX_NAME)
        self.vectorstore = PineconeVectorStore(
            index=self.index,
            embedding=self.embeddings,
            namespace=NAMESPACE,
        )
        self.retriever = self.vectorstore.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": 6,
                "fetch_k": 20,
                "lambda_mult": 0.5,
                "namespace": NAMESPACE,
            },
        )
        self.llm, self.model_label = build_llm()
        self.web_search = WebSearchTool(max_results=5, fetch_articles=4)
        self._upload_lock = threading.Lock()
        self.uploaded_documents = self._load_upload_registry()
        self.app = self._build_graph()

    def stats(self) -> Dict[str, Any]:
        idx_stats = self.index.describe_index_stats()
        ns_count = idx_stats.get("namespaces", {}).get(NAMESPACE, {}).get("vector_count", 0)
        documents = [
            {
                "file_name": name,
                "doc_type": label,
                "doc_code": DOCUMENT_CODES[name],
                "origin": "builtin",
            }
            for name, label in DOCUMENT_TYPES.items()
        ]
        uploads = list(self.uploaded_documents.values())
        documents.extend(
            {
                "file_name": item.get("file_name", ""),
                "doc_type": item.get("doc_type", ""),
                "doc_code": item.get("doc_code", ""),
                "origin": "upload",
            }
            for item in uploads
        )
        return {
            "index_name": INDEX_NAME,
            "namespace": NAMESPACE,
            "vector_count": ns_count,
            "model": self.model_label,
            "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
            "document_count": len(documents),
            "uploaded_document_count": len(uploads),
            "documents": documents,
        }

    def _load_upload_registry(self) -> Dict[str, Dict[str, Any]]:
        try:
            if UPLOAD_REGISTRY_PATH.exists():
                data = json.loads(UPLOAD_REGISTRY_PATH.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
        except Exception:
            pass
        return {}

    def _save_upload_registry(self) -> None:
        try:
            UPLOAD_REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
            temp_path = UPLOAD_REGISTRY_PATH.with_suffix(".tmp")
            temp_path.write_text(
                json.dumps(self.uploaded_documents, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
            temp_path.replace(UPLOAD_REGISTRY_PATH)
        except Exception:
            pass

    @staticmethod
    def _split_markdown_sections(text: str) -> List[tuple[str, str]]:
        sections: List[tuple[str, str]] = []
        current = "Document"
        buffer: List[str] = []

        def flush() -> None:
            body = "\n".join(buffer).strip()
            if body:
                sections.append((current, body))

        for line in text.splitlines():
            match = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*$", line)
            if match:
                flush()
                current = match.group(1).strip()
                buffer.clear()
            else:
                buffer.append(line)
        body = "\n".join(buffer).strip()
        if body:
            sections.append((current, body))
        return sections

    def _extract_sections(self, file_name: str, data: bytes) -> List[tuple[str, str]]:
        suffix = Path(file_name).suffix.lower()
        if suffix == ".pdf":
            from pypdf import PdfReader

            try:
                reader = PdfReader(io.BytesIO(data))
                return [
                    (f"Page {index}", text)
                    for index, page in enumerate(reader.pages, start=1)
                    if (text := (page.extract_text() or "").strip())
                ]
            except Exception as exc:
                raise ValueError(f"Could not read PDF: {exc}") from exc
        if suffix == ".docx":
            from docx import Document as DocxDocument

            try:
                document = DocxDocument(io.BytesIO(data))
            except Exception as exc:
                raise ValueError(f"Could not read DOCX: {exc}") from exc
            parts = [p.text.strip() for p in document.paragraphs if p.text.strip()]
            for table in document.tables:
                for row in table.rows:
                    cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                    if cells:
                        parts.append(" | ".join(cells))
            return [("Document", "\n".join(parts))] if parts else []
        text = data.decode("utf-8", errors="replace")
        if suffix == ".md":
            return self._split_markdown_sections(text)
        return [("Document", text)] if text.strip() else []

    @staticmethod
    def _upload_result(
        file_name: str,
        doc_type: str,
        doc_code: str,
        chunks: int,
        content_hash: str,
        duplicate: bool,
    ) -> Dict[str, Any]:
        return {
            "status": "duplicate" if duplicate else "indexed",
            "duplicate": duplicate,
            "file_name": file_name,
            "doc_type": doc_type,
            "doc_code": doc_code,
            "chunks": chunks,
            "content_hash": content_hash,
        }

    def add_document(self, file_name: str, data: bytes, uploaded_by: str = "") -> Dict[str, Any]:
        safe_name = Path(file_name or "upload.txt").name
        suffix = Path(safe_name).suffix.lower()
        if suffix not in UPLOAD_EXTENSIONS:
            raise ValueError(
                "Unsupported file type. Allowed: " + ", ".join(sorted(UPLOAD_EXTENSIONS))
            )
        if not data:
            raise ValueError("The uploaded file is empty.")
        if len(data) > MAX_UPLOAD_BYTES:
            raise ValueError(f"File is too large. Maximum size is {MAX_UPLOAD_BYTES // (1024 * 1024)} MB.")

        content_hash = hashlib.sha256(data).hexdigest()
        with self._upload_lock:
            existing = self.uploaded_documents.get(content_hash)
            if existing:
                return self._upload_result(
                    existing.get("file_name", safe_name),
                    existing.get("doc_type", ""),
                    existing.get("doc_code", ""),
                    existing.get("chunks", 0),
                    content_hash,
                    True,
                )

            sections = self._extract_sections(safe_name, data)
            if not sections:
                raise ValueError("No readable text found in the uploaded file.")

            splitter = RecursiveCharacterTextSplitter(
                chunk_size=900,
                chunk_overlap=120,
                add_start_index=True,
            )
            stem = Path(safe_name).stem
            doc_type = _document_type(safe_name)
            doc_code = f"UP-{content_hash[:4].upper()}"
            uploaded_at = datetime.now(timezone.utc).isoformat()
            documents: List[Document] = []
            ids: List[str] = []
            chunk_index = 0

            for section, section_text in sections:
                for piece in splitter.split_text(section_text):
                    piece = piece.strip()
                    if not piece:
                        continue
                    chunk_id = f"upload-{content_hash[:24]}-{chunk_index}"
                    documents.append(
                        Document(
                            page_content=f"[{stem} > {section}] {piece}",
                            metadata={
                                "source": f"uploads/{safe_name}",
                                "file_name": safe_name,
                                "section": section,
                                "header_2": section,
                                "doc_type": doc_type,
                                "doc_code": doc_code,
                                "chunk_id": chunk_id,
                                "chunk_index": chunk_index,
                                "chunking_version": "upload-v1",
                                "origin": "upload",
                                "content_hash": content_hash,
                                "uploaded_at": uploaded_at,
                                "uploaded_by": uploaded_by,
                            },
                        )
                    )
                    ids.append(chunk_id)
                    chunk_index += 1

            if not documents:
                raise ValueError("No readable text found in the uploaded file.")

            self.vectorstore.add_documents(documents, ids=ids, namespace=NAMESPACE)
            self.uploaded_documents[content_hash] = {
                "file_name": safe_name,
                "doc_type": doc_type,
                "doc_code": doc_code,
                "chunks": len(documents),
                "uploaded_at": uploaded_at,
                "uploaded_by": uploaded_by,
                "content_hash": content_hash,
            }
            self._save_upload_registry()
            return self._upload_result(
                safe_name, doc_type, doc_code, len(documents), content_hash, False
            )

    def _build_graph(self):
        llm = self.llm
        retriever = self.retriever
        vectorstore = self.vectorstore
        web_search = self.web_search

        kb_grader_llm = llm.with_structured_output(EvidenceGrade, method="json_mode")
        web_grader_llm = llm.with_structured_output(EvidenceGrade, method="json_mode")

        def route_question(state: AgentState):
            question = state["question"]
            route, detail = _route_for_question(question)
            trace = list(state.get("trace", []))
            trace.append({"node": "Router", "detail": detail})
            return {
                "current_query": question,
                "source_used": route,
                "trace": trace,
            }

        def route_after_router(
            state: AgentState,
        ) -> Literal["retrieve_kb", "search_web", "direct_answer"]:
            if state["source_used"] == "web":
                return "search_web"
            if state["source_used"] == "direct":
                return "direct_answer"
            return "retrieve_kb"

        def retrieve_kb(state: AgentState):
            query = state["current_query"]
            mmr_docs = list(retriever.invoke(query))
            try:
                similarity_docs = list(
                    vectorstore.similarity_search(_expand_query(query), k=6)
                )
            except Exception:
                similarity_docs = []
            seen = set()
            docs = []
            for doc in mmr_docs + similarity_docs:
                key = doc.metadata.get("chunk_id") or (
                    doc.metadata.get("source"),
                    doc.metadata.get("section"),
                    doc.page_content[:80],
                )
                if key in seen:
                    continue
                seen.add(key)
                docs.append(doc)
            docs = docs[:10]
            doc_types = sorted(
                {
                    _document_type(doc.metadata.get("source", ""))
                    for doc in docs
                }
            )
            detail = (
                f"Retrieved {len(docs)} chunks via Pinecone MMR + topic-expanded similarity"
            )
            if doc_types:
                detail += f" [{', '.join(doc_types[:3])}]"
            trace = list(state.get("trace", []))
            trace.append({"node": "KB Retriever", "detail": detail})
            return {"kb_docs": docs, "trace": trace}

        def grade_kb_evidence(state: AgentState):
            question = state["question"]
            lexical_grade, lexical_detail = _lexical_kb_grade(question, state["kb_docs"])
            if lexical_grade == "good":
                trace = list(state.get("trace", []))
                trace.append(
                    {"node": "KB Grader", "detail": f"Evidence graded as good ({lexical_detail})"}
                )
                return {"kb_grade": "good", "trace": trace}
            context = "\n\n".join(
                f"Source: {doc.metadata.get('source')}\n{doc.page_content}"
                for doc in state["kb_docs"]
            )
            grade = kb_grader_llm.invoke(
                f'''You are an evidence grader.

Question:
{question}

Private KB evidence:
{context}

Judge the evidence as a whole and decide whether at least one retrieved chunk contains the specific fact(s) needed to answer the question.
Return "good" if the question can be answered from the evidence, even if some chunks are irrelevant or the wording differs.
Return "weak" only if the needed fact is missing or the evidence is about a different organization or topic.
Do not mark the evidence weak just because it is partial or not verbatim.

Return your response as valid JSON.
Example:
{{"grade": "good"}}'''
            )
            trace = list(state.get("trace", []))
            trace.append({"node": "KB Grader", "detail": f"Evidence graded as {grade.grade}"})
            return {"kb_grade": grade.grade, "trace": trace}

        def decide_after_kb_grade(
            state: AgentState,
        ) -> Literal["generate_from_kb", "search_web", "answer_insufficient"]:
            if state["kb_grade"] == "good":
                return "generate_from_kb"
            if _external_search_allowed(state["question"]):
                return "search_web"
            return "answer_insufficient"

        def search_web_node(state: AgentState):
            query = state["current_query"]
            result = web_search.invoke({"query": query})
            if isinstance(result, dict):
                answer = result.get("answer", "")
                results = result.get("results", [])
                lines = []
                if answer:
                    lines.append(f"Tavily answer: {answer}")
                for item in results:
                    lines.append(
                        f"Title: {item.get('title', '')}\nURL: {item.get('url', '')}\nContent: {item.get('content', '')}"
                    )
                web_text = "\n\n".join(lines) if lines else str(result)
            else:
                web_text = str(result)
            urls = re.findall(r"^URL:\s*(\S+)", web_text, re.MULTILINE)
            domains = sorted(
                {
                    re.sub(r"^https?://", "", url).split("/")[0].lower()
                    for url in urls
                    if url
                }
            )
            detail = f"Fetched {len(web_text)} chars from {len(urls)} web sources"
            if domains:
                detail += f" ({', '.join(domains[:4])})"
            trace = list(state.get("trace", []))
            trace.append({"node": "Web Search", "detail": detail})
            return {"web_results": web_text, "source_used": "web", "trace": trace}

        def grade_web_evidence(state: AgentState):
            question = state["question"]
            web_results = state["web_results"]
            prompt = f'''You are an evidence grader.

Question:
{question}

Web search evidence:
{web_results}

Can this web evidence answer the question?
Return "good" if it can answer.
Return "weak" if it cannot answer or is incomplete.

Return your response as valid JSON.
Example:
{{"grade": "good"}}'''
            try:
                grade = web_grader_llm.invoke(prompt)
                grade_value = grade.grade
            except Exception:
                fallback = llm.invoke(prompt + "\nAnswer with exactly one word: good or weak.\n")
                text = (fallback.content or "").strip().lower()
                grade_value = "good" if "good" in text else "weak"
            trace = list(state.get("trace", []))
            trace.append({"node": "Web Grader", "detail": f"Web evidence graded as {grade_value}"})
            return {
                "web_grade": grade_value,
                "failed_route": "web" if grade_value == "weak" else "",
                "trace": trace,
            }

        def decide_after_web_grade(
            state: AgentState,
        ) -> Literal["generate_from_web", "rewrite_query", "answer_insufficient"]:
            if state["web_grade"] == "good":
                return "generate_from_web"
            if state["retry_count"] < MAX_RETRIES:
                return "rewrite_query"
            return "answer_insufficient"

        def rewrite_query(state: AgentState):
            question = state["question"]
            retry_count = state["retry_count"] + 1
            failed_route = state.get("failed_route") or "web"
            retry_target = "web" if failed_route == "web" else "kb"
            rewritten = llm.invoke(
                f'''Rewrite the question for better retrieval and web search.

Rules:
- Preserve original intent.
- Make it specific and search-friendly.
- Do not answer.
- Return only the rewritten query.

Original question:
{question}'''
            ).content.strip()
            target_label = "Web Search" if retry_target == "web" else "Private KB"
            trace = list(state.get("trace", []))
            trace.append(
                {
                    "node": "Query Rewriter",
                    "detail": f"Retry #{retry_count} via {target_label}: {rewritten}",
                }
            )
            return {
                "current_query": rewritten,
                "retry_count": retry_count,
                "retry_target": retry_target,
                "failed_route": "",
                "trace": trace,
            }

        def route_after_rewrite(
            state: AgentState,
        ) -> Literal["search_web", "retrieve_kb"]:
            return "search_web" if state.get("retry_target") == "web" else "retrieve_kb"

        def generate_from_kb(state: AgentState):
            question = state["question"]
            context = "\n\n".join(
                f"Document: {_document_type(doc.metadata.get('source', ''))} "
                f"({_file_name(doc.metadata.get('source', ''))})\n"
                f"Section: {_clean_section(doc.metadata.get('section') or doc.metadata.get('header_2', ''))}\n"
                f"{doc.page_content}"
                for doc in state["kb_docs"]
            )
            answer = llm.invoke(
                f'''You are the Aurora Dynamics internal assistant (HR, payroll and IT policy).

Answer using ONLY the private KB context.

Rules:
- Clear, professional explanation.
- If the context contains a table, read the exact row for the requested item
  (for example, distinguish Casual Leave from Sick Leave).
- Quote the exact number or line you used before explaining it.
- Do not invent unsupported details.
- Name the specific policy document you relied on (for example
  "Employee Handbook & HR Policy" or "Leave & Attendance Policy") inside the answer.
- Do NOT write a generic disclaimer such as "based on the Aurora Dynamics private KB"
  or "Source type: Private KB".
- Do NOT add a separate Sources section; the application attaches the exact
  document names and sections automatically.

Question:
{question}

Private KB context:
{context}'''
            ).content
            answer = _strip_generic_source_lines(answer)
            trace = list(state.get("trace", []))
            trace.append({"node": "Generator (KB)", "detail": "Generated grounded answer from the Private KB documents"})
            return {"answer": answer, "source_used": "private_kb", "trace": trace}

        def generate_from_web(state: AgentState):
            question = state["question"]
            web_context = state["web_results"]
            answer = llm.invoke(
                f'''You are the Aurora Dynamics internal assistant.

The private KB was insufficient, so web search was used.

Answer using ONLY the web search context.

Rules:
- Clear, helpful explanation.
- Do not invent unsupported details.
- Name the specific source titles/domains you relied on inside the answer.
- Do NOT write a heading such as "Answer (based on web search)" and do NOT write a generic "Source type: Web Search" line; start directly with the answer.
- If URLs are present in context, include the most useful URLs.
- Do NOT add a separate Sources section; the application attaches the exact
  web sources automatically.

Question:
{question}

Web search context:
{web_context}'''
            ).content
            answer = _strip_generic_source_lines(answer)
            trace = list(state.get("trace", []))
            trace.append({"node": "Generator (Web)", "detail": "Generated grounded answer from web search sources"})
            return {"answer": answer, "source_used": "web_search", "trace": trace}

        def direct_answer(state: AgentState):
            question = state["question"]
            answer = llm.invoke(f"Respond briefly and naturally.\n\nMessage:\n{question}").content
            trace = list(state.get("trace", []))
            trace.append({"node": "Direct Answer", "detail": "Answered directly without retrieval"})
            return {"answer": answer, "source_used": "direct", "trace": trace}

        def answer_insufficient(state: AgentState):
            trace = list(state.get("trace", []))
            web_attempted = bool(state.get("web_grade")) or any(
                item.get("node") == "Web Search" for item in trace
            )
            if web_attempted or _external_search_allowed(state["question"]):
                answer = (
                    "I could not find enough reliable evidence in the private knowledge base "
                    "or the web search results to answer this confidently. "
                    "Please provide more specific documents or rephrase the question."
                )
                detail = "Stopped after retry guard (KB and web evidence weak)"
            else:
                answer = (
                    "I could not find this in the Aurora Dynamics private knowledge base. "
                    "Because this is a company-specific question, I did not use web search. "
                    "Please provide the relevant policy document or rephrase the question."
                )
                detail = (
                    "KB evidence weak; external search not appropriate for this "
                    "company-specific question"
                )
            trace.append({"node": "Insufficient Evidence", "detail": detail})
            return {"answer": answer, "source_used": "insufficient_evidence", "trace": trace}

        workflow = StateGraph(AgentState)
        workflow.add_node("route_question", route_question)
        workflow.add_node("retrieve_kb", retrieve_kb)
        workflow.add_node("grade_kb_evidence", grade_kb_evidence)
        workflow.add_node("search_web", search_web_node)
        workflow.add_node("grade_web_evidence", grade_web_evidence)
        workflow.add_node("rewrite_query", rewrite_query)
        workflow.add_node("generate_from_kb", generate_from_kb)
        workflow.add_node("generate_from_web", generate_from_web)
        workflow.add_node("direct_answer", direct_answer)
        workflow.add_node("answer_insufficient", answer_insufficient)

        workflow.add_edge(START, "route_question")
        workflow.add_conditional_edges(
            "route_question",
            route_after_router,
            {
                "retrieve_kb": "retrieve_kb",
                "search_web": "search_web",
                "direct_answer": "direct_answer",
            },
        )
        workflow.add_edge("retrieve_kb", "grade_kb_evidence")
        workflow.add_conditional_edges(
            "grade_kb_evidence",
            decide_after_kb_grade,
            {
                "generate_from_kb": "generate_from_kb",
                "search_web": "search_web",
                "answer_insufficient": "answer_insufficient",
            },
        )
        workflow.add_edge("search_web", "grade_web_evidence")
        workflow.add_conditional_edges(
            "grade_web_evidence",
            decide_after_web_grade,
            {
                "generate_from_web": "generate_from_web",
                "rewrite_query": "rewrite_query",
                "answer_insufficient": "answer_insufficient",
            },
        )
        workflow.add_conditional_edges(
            "rewrite_query",
            route_after_rewrite,
            {"search_web": "search_web", "retrieve_kb": "retrieve_kb"},
        )
        workflow.add_edge("generate_from_kb", END)
        workflow.add_edge("generate_from_web", END)
        workflow.add_edge("direct_answer", END)
        workflow.add_edge("answer_insufficient", END)
        return workflow.compile()

    def ask(self, question: str) -> Dict[str, Any]:
        t0 = time.time()
        initial_state: AgentState = {
            "question": question,
            "current_query": question,
            "kb_docs": [],
            "web_results": "",
            "kb_grade": "",
            "web_grade": "",
            "answer": "",
            "source_used": "",
            "retry_count": 0,
            "retry_target": "",
            "failed_route": "",
            "trace": [],
        }
        result = self.app.invoke(initial_state)
        latency_ms = int((time.time() - t0) * 1000)

        source_used = result.get("source_used", "")
        answer = _strip_generic_source_lines(result.get("answer", "") or "")
        kb_sources = [_kb_source_record(doc) for doc in result.get("kb_docs", [])]
        source_documents = _aggregate_source_documents(kb_sources)
        web_sources = _extract_web_sources(result.get("web_results", ""))

        if source_used == "private_kb" and source_documents:
            footer = _format_kb_footer(source_documents)
            if footer and footer not in answer:
                answer = f"{answer.rstrip()}\n\n{footer}" if answer.strip() else footer
        elif source_used == "web_search" and web_sources:
            parts = []
            for src in web_sources[:5]:
                title = (src.get("title") or "").strip()
                site = (src.get("site") or "").strip()
                parts.append(f"{title} ({site})" if title and title != site else site)
            footer = "**Sources:** " + "; ".join(p for p in parts if p)
            if footer.strip() != "**Sources:**" and footer not in answer:
                answer = f"{answer.rstrip()}\n\n{footer}" if answer.strip() else footer

        return {
            "question": question,
            "answer": answer,
            "source_used": source_used,
            "source_label": SOURCE_LABELS.get(source_used, "Unknown"),
            "kb_grade": result.get("kb_grade", ""),
            "web_grade": result.get("web_grade", ""),
            "retry_count": result.get("retry_count", 0),
            "trace": result.get("trace", []),
            "kb_sources": kb_sources,
            "source_documents": source_documents,
            "web_sources": web_sources,
            "latency_ms": latency_ms,
        }
