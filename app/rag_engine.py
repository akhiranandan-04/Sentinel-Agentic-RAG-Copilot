"""Agentic RAG Copilot engine powered by LangGraph, Pinecone, Groq/OpenCode, and Web Search."""

from __future__ import annotations

import os
import re
import time
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Literal
from typing_extensions import TypedDict

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langgraph.graph import END, START, StateGraph
from pinecone import Pinecone
from pydantic import BaseModel, Field

load_dotenv()

INDEX_NAME = "industry-agentic-rag-kb"
NAMESPACE = "langgraph-agentic-rag"
MAX_RETRIES = 1


class RouteDecision(BaseModel):
    route: Literal["kb", "direct"] = Field(
        description="Use kb for Aurora Dynamics internal questions; direct for greetings/simple chat."
    )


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
        if self._tavily and not self._tavily_failed:
            try:
                res = self._tavily.invoke({"query": query})
                if isinstance(res, dict) and res.get("results"):
                    return res
                if isinstance(res, dict) and res.get("error"):
                    self._tavily_failed = True
            except Exception:
                self._tavily_failed = True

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
                if result.get("results"):
                    try:
                        supplement = self._wikipedia_supplement(query)
                        if supplement.get("results"):
                            existing = {r.get("url", "") for r in result["results"]}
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


class AgenticRAGEngine:
    """Singleton engine holding embeddings, Pinecone retriever, LLM, and compiled LangGraph."""

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            encode_kwargs={"normalize_embeddings": True},
        )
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
        self.app = self._build_graph()

    def stats(self) -> Dict[str, Any]:
        idx_stats = self.index.describe_index_stats()
        ns_count = idx_stats.get("namespaces", {}).get(NAMESPACE, {}).get("vector_count", 0)
        return {
            "index_name": INDEX_NAME,
            "namespace": NAMESPACE,
            "vector_count": ns_count,
            "model": self.model_label,
            "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
        }

    def _build_graph(self):
        llm = self.llm
        retriever = self.retriever
        web_search = self.web_search

        router_llm = llm.with_structured_output(RouteDecision, method="json_mode")
        kb_grader_llm = llm.with_structured_output(EvidenceGrade, method="json_mode")
        web_grader_llm = llm.with_structured_output(EvidenceGrade, method="json_mode")

        def route_question(state: AgentState):
            question = state["question"]
            decision = router_llm.invoke(
                f'''You are a router for the Aurora Dynamics internal assistant.

Route to "kb" if the user asks about Aurora Dynamics internal topics:
- HR policies, working hours, probation, notice period
- leave, holidays, attendance, work from home
- employee details and the employee directory
- salaries, pay bands, payroll, bonuses
- vendor payments, reimbursements, expense claims
- IT security, passwords, MFA, data classification
- benefits, insurance, PF, gratuity
- code of conduct, gifts, confidentiality

Route to "direct" only for greetings, thanks, or very simple conversation.

Question:
{question}

Return your response as valid JSON.
Example:
{{"route": "kb"}}'''
            )
            trace = list(state.get("trace", []))
            trace.append({"node": "Router", "detail": f"Routed to {decision.route}"})
            return {
                "current_query": question,
                "source_used": decision.route,
                "trace": trace,
            }

        def route_after_router(state: AgentState) -> Literal["retrieve_kb", "direct_answer"]:
            return "retrieve_kb" if state["source_used"] == "kb" else "direct_answer"

        def retrieve_kb(state: AgentState):
            query = state["current_query"]
            docs = retriever.invoke(query)
            trace = list(state.get("trace", []))
            trace.append({"node": "KB Retriever", "detail": f"Retrieved {len(docs)} chunks via Pinecone MMR"})
            return {"kb_docs": docs, "trace": trace}

        def grade_kb_evidence(state: AgentState):
            question = state["question"]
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

Can this private KB evidence answer the question?
Return "good" if it can answer.
Return "weak" if it cannot answer or is incomplete.

Return your response as valid JSON.
Example:
{{"grade": "good"}}'''
            )
            trace = list(state.get("trace", []))
            trace.append({"node": "KB Grader", "detail": f"Evidence graded as {grade.grade}"})
            return {"kb_grade": grade.grade, "trace": trace}

        def decide_after_kb_grade(state: AgentState) -> Literal["generate_from_kb", "search_web"]:
            return "generate_from_kb" if state["kb_grade"] == "good" else "search_web"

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
            trace = list(state.get("trace", []))
            trace.append({"node": "Web Search", "detail": f"Fetched {len(web_text)} chars of web evidence"})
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
            return {"web_grade": grade_value, "trace": trace}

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
            trace = list(state.get("trace", []))
            trace.append({"node": "Query Rewriter", "detail": f"Retry #{retry_count}: {rewritten}"})
            return {"current_query": rewritten, "retry_count": retry_count, "trace": trace}

        def generate_from_kb(state: AgentState):
            question = state["question"]
            context = "\n\n".join(
                f"[KB Source: {doc.metadata.get('source')} | Section: {doc.metadata.get('section', '')}]\n{doc.page_content}"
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
- Mention that the answer is based on the Aurora Dynamics private KB.
- Include source type: Private KB.

Question:
{question}

Private KB context:
{context}'''
            ).content
            trace = list(state.get("trace", []))
            trace.append({"node": "Generator (KB)", "detail": "Generated grounded answer from Private KB"})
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
- Mention that the answer is based on web search.
- Include source type: Web Search.
- If URLs are present in context, include the most useful URLs.

Question:
{question}

Web search context:
{web_context}'''
            ).content
            trace = list(state.get("trace", []))
            trace.append({"node": "Generator (Web)", "detail": "Generated grounded answer from Web Search"})
            return {"answer": answer, "source_used": "web_search", "trace": trace}

        def direct_answer(state: AgentState):
            question = state["question"]
            answer = llm.invoke(f"Respond briefly and naturally.\n\nMessage:\n{question}").content
            trace = list(state.get("trace", []))
            trace.append({"node": "Direct Answer", "detail": "Answered directly without retrieval"})
            return {"answer": answer, "source_used": "direct", "trace": trace}

        def answer_insufficient(state: AgentState):
            answer = (
                "I could not find enough reliable evidence in the private knowledge base "
                "or the web search results to answer this confidently. "
                "Please provide more specific documents or rephrase the question."
            )
            trace = list(state.get("trace", []))
            trace.append({"node": "Insufficient Evidence", "detail": "Stopped after retry guard"})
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
            {"retrieve_kb": "retrieve_kb", "direct_answer": "direct_answer"},
        )
        workflow.add_edge("retrieve_kb", "grade_kb_evidence")
        workflow.add_conditional_edges(
            "grade_kb_evidence",
            decide_after_kb_grade,
            {"generate_from_kb": "generate_from_kb", "search_web": "search_web"},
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
        workflow.add_edge("rewrite_query", "retrieve_kb")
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
            "trace": [],
        }
        result = self.app.invoke(initial_state)
        latency_ms = int((time.time() - t0) * 1000)

        kb_sources = [
            {
                "source": doc.metadata.get("source", ""),
                "section": doc.metadata.get("section", ""),
                "snippet": doc.page_content[:360],
            }
            for doc in result.get("kb_docs", [])
        ]
        return {
            "question": question,
            "answer": result.get("answer", ""),
            "source_used": result.get("source_used", ""),
            "kb_grade": result.get("kb_grade", ""),
            "web_grade": result.get("web_grade", ""),
            "retry_count": result.get("retry_count", 0),
            "trace": result.get("trace", []),
            "kb_sources": kb_sources,
            "latency_ms": latency_ms,
        }
