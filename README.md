# Aurora Dynamics — Advanced Agentic RAG Copilot

**A production-shaped, self-correcting RAG assistant for enterprise policy knowledge.**

Private KB first · evidence-graded generation · web fallback with retry guard · exact-source citations · live observability.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1.2.12-1C3C3C?style=flat-square)
![LangChain](https://img.shields.io/badge/LangChain-1.4.3-1C3C3C?style=flat-square)
![Pinecone](https://img.shields.io/badge/Pinecone-7.3.0-000000?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-gpt--oss--20b-F55036?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-serving-009688?style=flat-square&logo=fastapi&logoColor=white)
![RAGAS](https://img.shields.io/badge/eval-RAGAS%20%2B%20ranx-6366f1?style=flat-square)

> **Demo corpus notice.** Aurora Dynamics Pvt. Ltd. is a fictional industrial-technology
> company. Every employee, policy, salary and document in this repository is synthetic and
> generated for demonstration. Nothing here is real company or personal data.

---

## Table of Contents

1. [The Problem](#1-the-problem)
2. [What This System Does](#2-what-this-system-does)
3. [Architecture](#3-architecture)
4. [The RAG Pipeline, Step by Step](#4-the-rag-pipeline-step-by-step)
5. [Exact-Source Citations](#5-exact-source-citations)
6. [Observability Dashboard](#6-observability-dashboard)
7. [Evaluation Results](#7-evaluation-results)
8. [Production Readiness](#8-production-readiness)
9. [Adopting This for Your Company](#9-adopting-this-for-your-company)
10. [Quickstart](#10-quickstart)
11. [API Reference](#11-api-reference)
12. [Repository Layout](#12-repository-layout)
13. [Configuration Reference](#13-configuration-reference)
14. [Limitations & Roadmap](#14-limitations--roadmap)

---

## 1. The Problem

Employees ask natural-language questions across HR, leave, payroll, IT security, benefits and
conduct policy. A naive "embed → retrieve → generate" loop fails in five predictable ways:

| # | Naive RAG failure | What it looks like in practice | How this system answers it |
|---|---|---|---|
| 1 | Fixed-size chunking shreds tables and policy sections | A notice-period clause is cut mid-sentence and loses its heading | Semantic, markdown-aware chunking with heading-path prefixes (`semantic-markdown-v3`) |
| 2 | Blind retrieval → generation | Model answers confidently from a chunk that never contained the fact | Evidence grader gates generation; only `good` evidence is allowed through |
| 3 | No fallback for out-of-KB questions | "Latest statutory gratuity ceiling" gets hallucinated from stale internal text | Web fallback with its own grader and official-domain ranking |
| 4 | No recovery | One weak retrieval equals one wrong answer | LLM query rewrite with a bounded retry guard (`MAX_RETRIES = 1`) |
| 5 | No provenance | "Based on the private KB" — useless for compliance | Deterministic citations: document type, document code, file, section |

Two failures were observed and fixed during development, and they shaped the design:

- **L5 notice period** returned the wrong value because MMR never surfaced the precise policy
  chunk — the chunk existed, but its heading was not in the embedded text.
- **Gratuity ceiling** depends on web evidence that the grader initially scored `weak`, which is
  what motivated the rewrite + retry loop and the Wikipedia statutory supplement.

**The goal:** an assistant that retrieves private knowledge first, refuses to guess, escalates to
the web only when the question permits it, recovers once from weak evidence, and always names the
document it used.

---

## 2. What This System Does

| Capability | Implementation |
|---|---|
| Deterministic intent routing | Regex router over company/external/direct signals — no LLM call, no latency |
| Hybrid-style retrieval | Pinecone MMR (`k=6`, `fetch_k=20`, `λ=0.5`) **plus** a topic-expanded similarity pass, deduped and capped at 10 chunks |
| Evidence grading | Lexical fast path, then structured-output LLM grader (`good` / `weak`) |
| Self-correction | Query rewrite on weak web evidence, one bounded retry |
| Graceful refusal | `insufficient_evidence` path that explains *why* it refused |
| Exact citations | Document type + code + section footer injected server-side |
| Two-section UI | Chat copilot + read-only Analysis/Observability dashboard |
| Read-only telemetry | `/api/metrics`, `/api/eval` — never touches the chat path |
| Ingestion | PDF / DOCX / TXT / MD upload, SHA-256 dedupe, optional admin key, 20 MB cap |
| Evaluation | RAGAS answer quality + ranx retrieval metrics stored as versioned artifacts |

---

## 3. Architecture

### 3.1 System view

```mermaid
flowchart LR
    subgraph Client["Browser"]
        CHAT["Chat UI<br/>index.html"]
        DASH["Analysis UI<br/>analysis.js + analysis.css"]
    end

    subgraph API["FastAPI · app/main.py"]
        ROOT["GET /"]
        CHATAPI["POST /api/chat"]
        INGEST["POST /api/ingest"]
        HEALTH["GET /api/health"]
        METRICS["GET /api/metrics"]
        EVALAPI["GET /api/eval"]
    end

    subgraph Engine["AgenticRAGEngine · app/rag_engine.py"]
        GRAPH["Compiled LangGraph<br/>10 nodes"]
        EMB["MiniLM-L6-v2<br/>384-dim, normalized"]
        RET["MMR + similarity retriever"]
        WEBTOOL["WebSearchTool<br/>Tavily + keyless fallbacks"]
    end

    subgraph Obs["app/observability.py"]
        TELEM["TelemetryStore<br/>best-effort JSON"]
        BUILD["Metrics / eval payload builder"]
    end

    PC[("Pinecone<br/>industry-agentic-rag-kb<br/>namespace: langgraph-agentic-rag")]
    LLM["Groq openai/gpt-oss-20b<br/>(OpenCode preferred if quota allows)"]
    NET["Tavily · DuckDuckGo · Bing · Google News · Wikipedia"]

    CHAT --> ROOT
    CHAT --> CHATAPI
    CHAT --> INGEST
    DASH --> METRICS
    DASH --> EVALAPI
    METRICS --> BUILD
    HEALTH --> GRAPH
    CHATAPI --> GRAPH
    INGEST --> EMB
    GRAPH --> RET
    GRAPH --> WEBTOOL
    GRAPH --> LLM
    RET --> EMB
    RET --> PC
    WEBTOOL --> NET
    BUILD --> TELEM
    BUILD --> EVALAPI
```

**Design rule:** observability is a *sidecar*. `build_metrics_payload()` reads engine stats, eval
artifacts and the upload registry; `TelemetryStore.record_success()` runs *after* the chat response
is produced, inside a `try/except` that can never fail a request. The dashboard has no write path.

### 3.2 Agent workflow (LangGraph)

```mermaid
flowchart TD
    START([User question]) --> ROUTER{"Router<br/>deterministic regex"}

    ROUTER -->|"company / aurora / policy"| KB["KB Retriever<br/>MMR + expanded similarity"]
    ROUTER -->|"live / external / statutory"| WEB["Web Search"]
    ROUTER -->|"greeting / general knowledge"| DIRECT["Direct Answer"]

    KB --> GKB{"KB Grader<br/>lexical to LLM"}
    GKB -->|good| GENKB["Generate from KB"]
    GKB -->|"weak + external allowed"| WEB
    GKB -->|"weak + internal only"| INS["Insufficient Evidence"]

    WEB --> GWEB{"Web Grader<br/>JSON then plain LLM"}
    GWEB -->|good| GENWEB["Generate from Web"]
    GWEB -->|"weak, retry budget left"| REWRITE["Query Rewriter"]
    GWEB -->|"weak, retries exhausted"| INS
    REWRITE -->|"failed route = web"| WEB
    REWRITE -->|"failed route = kb"| KB

    GENKB --> DONE([Answer + citations])
    GENWEB --> DONE
    DIRECT --> DONE
    INS --> DONE
```

**Why the graph is shaped this way**

- **Private KB is the default**, not a fallback. Anything mentioning the company routes internal.
- **Weak KB evidence does not automatically mean web.** `_external_search_allowed()` blocks web
  search for internal-only questions, so the assistant says "not in the KB" instead of inventing
  an external answer to an internal question.
- **The retry is bounded and directional.** `retry_count` is incremented once; the rewritten query
  returns to the route that failed, so the graph cannot loop.
- **Direct answers never touch retrieval.** Greetings and general knowledge cost one LLM call.

### 3.3 Agent state

`AgentState` is a `TypedDict` carried through every node:

| Field | Type | Purpose |
|---|---|---|
| `question` | `str` | Original user question, never mutated |
| `current_query` | `str` | Retrieval query; replaced only by the rewriter |
| `kb_docs` | `list[Document]` | Retrieved chunks (max 10) |
| `web_results` | `str` | Flattened web evidence with `Title/URL/Content` blocks |
| `kb_grade` | `str` | `good` / `weak` / empty |
| `web_grade` | `str` | `good` / `weak` / empty |
| `answer` | `str` | Generated text before citation assembly |
| `source_used` | `str` | `private_kb` · `web_search` · `direct` · `insufficient_evidence` |
| `retry_count` | `int` | Bounded by `MAX_RETRIES` |
| `retry_target` | `str` | `web` or `kb` |
| `failed_route` | `str` | Which path failed grading |
| `trace` | `list[dict]` | `{node, detail}` steps surfaced in the UI and telemetry |

---

## 4. The RAG Pipeline, Step by Step

### Stage 0 — Offline: corpus → chunks → vectors

This is the part that determines whether retrieval is even possible.

**0.1 Corpus.** Nine markdown policy documents with explicit heading hierarchies, tables and FAQ
blocks. A synthetic-data blockquote is stripped before hashing so boilerplate never becomes a chunk.

**0.2 Chunking (`semantic-markdown-v3`).**

| Operation | Setting | Why |
|---|---|---|
| Structure split | `MarkdownHeaderTextSplitter` on `#` to `####` | Never split across a policy boundary |
| Semantic split | `SemanticChunker` (percentile, threshold 90, buffer 1) for sections > 2200 chars | Cut where meaning changes, not at character 900 |
| Safety net | `RecursiveCharacterTextSplitter(1000, 150)` | Guarantees a hard upper bound |
| Small-chunk merge | merge < 400 chars, target `MAX_CHUNK_CHARS=1600` | Avoid contextless fragments |
| Dedupe | normalized SHA-256 on raw text | Removes repeated FAQ blocks |
| Enrichment | `source`, `file_name`, `doc_id`, `section`, `chunk_index`, char offsets, `content_hash`, deterministic `chunk_id` | Enables exact citations and idempotent upserts |
| **Heading prefix** | `[Header 1 > Header 2 > ...]` prepended | The embedding sees the policy context even mid-section |

**Why the heading prefix mattered:** the L5 notice-period chunk contained the correct fact
(`60 days for L4 and L5`) but not the words "notice period" in a retrievable position. Prefixing
the heading path made that chunk the top MMR hit. This single change fixed the observed failure.

**Resulting index (verified):**

| Metric | Value |
|---|---:|
| Documents | 9 |
| Raw chunks before dedupe | 1,974 |
| Duplicate chunks removed | 146 |
| **Unique indexed chunks / vectors** | **1,828** |
| Chunk size min / avg / max | 296 / 934 / 1,668 chars |
| Indexed characters | 1,707,351 |
| Estimated indexed tokens (chars ÷ 4) | 426,838 |

**0.3 Embeddings.** `sentence-transformers/all-MiniLM-L6-v2`, 384 dimensions,
`normalize_embeddings=True` (so cosine similarity is well-behaved). Runs locally — no embedding
API key, no per-token embedding cost, no document text leaving the host for embedding.

**0.4 Vector store.** Pinecone index `industry-agentic-rag-kb`, namespace
`langgraph-agentic-rag`, cosine metric. Writes are version-aware: the indexing path compares
vector count, sample IDs and the stored `chunking_version`, deletes stale vectors and re-indexes
when the chunking strategy changes. Deterministic `chunk_id`s make the operation idempotent.

---

### Stage 1 — Router (no LLM)

**Input:** the raw question. **Output:** `source_used` set to `kb`, `web` or `direct`, plus a trace
step. **Cost:** microseconds.

The router is a deterministic, ordered rule set — not a classifier model. Ordering matters because
signals overlap:

| Priority | Signal | Route |
|---:|---|---|
| 1 | Greeting / thanks / "what can you do" (`SIMPLE_CHAT_RE`) | `direct` |
| 2 | Live external (`weather`, `news`, `repo rate`, `stock price`, `latest`, `RBI`) | `web` |
| 3 | Literal `aurora` | `kb` |
| 4 | Weak external signal **and** recency (`statutory`, `law` + `current/today/2026`) | `web` |
| 5 | Company topic (`employee`, `payroll`, `leave`, `gratuity`, `MFA`) | `kb` |
| 6 | General knowledge (`what does X stand for`, `define`, `difference between`) | `direct` |
| 7 | Remaining external signal | `web` |
| 8 | Default | `kb` |

**Why rules instead of an LLM router:** routing is the highest-leverage, lowest-tolerance decision
in the pipeline. Rules are auditable, deterministic under evaluation, free, and cannot be
prompt-injected. The trade-off is that new domains require new patterns — see
[§9](#9-adopting-this-for-your-company).

---

### Stage 2 — KB Retrieval

**Input:** `current_query`. **Output:** `kb_docs` (≤ 10), trace with chunk count and document types.

Two retrievers run and their results are merged:

1. **MMR** — `search_type="mmr"`, `k=6`, `fetch_k=20`, `lambda_mult=0.5`. Maximal Marginal
   Relevance trades pure similarity for diversity, which prevents six near-identical FAQ chunks
   from crowding out the one clause that answers the question.
2. **Topic-expanded similarity** — `similarity_search(_expand_query(query), k=6)`. The query is
   augmented with domain vocabulary from `RETRIEVAL_HINTS` (for example *"notice period separation
   resignation probation"*), which bridges vocabulary mismatch between how employees ask and how
   policy documents phrase things.

Merged results are deduplicated by `chunk_id` (falling back to source + section + text prefix),
then truncated to **10 chunks**. Every retrieved chunk carries its `doc_type`, `doc_code`,
`file_name`, `section`, cleaned `snippet` and `chunk_id` into the response.

**Failure behaviour:** if the similarity call raises, it is swallowed and MMR results are used —
retrieval degrades, it does not fail.

---

### Stage 3 — KB Evidence Grading

**Input:** `question` + retrieved chunks. **Output:** `kb_grade` in `{good, weak}`.

Two-tier grading, cheapest first:

1. **Lexical fast path.** Question terms are extracted with a domain stopword list
   (`aurora`, `policy`, `employee`, `current` removed). If **≥ 2 terms** match on word boundaries
   **and** coverage is **≥ 60%** of the terms, the evidence is graded `good` without an LLM call.
   This is the common case for well-formed policy questions and saves a full generation of latency.
2. **LLM grader.** Otherwise a structured-output grader (`EvidenceGrade`, JSON mode) is asked a
   strict question: *can at least one chunk answer the question?* The prompt is deliberately
   biased against false negatives — partial or differently-worded evidence still counts as `good`;
   `weak` is reserved for a missing fact or a different organization.

**Why grade at all:** this is the single control that separates this system from naive RAG. Without
it, retrieval quality silently becomes answer quality.

---

### Stage 4 — Decision After KB Grading

| Condition | Next node |
|---|---|
| `kb_grade == good` | `generate_from_kb` |
| `kb_grade == weak` and external search allowed for this question | `search_web` |
| `kb_grade == weak` and question is internal-only | `answer_insufficient` |

`_external_search_allowed()` returns `false` when the question contains internal markers
(`aurora`, `our`, `internal`, `handbook`, `company policy`) or a company topic, and `true` for
strong external signals or statutory/legal context. This prevents the worst failure mode: quietly
answering an internal policy question from a random internet page.

---

### Stage 5 — Web Search

**Input:** `current_query`. **Output:** `web_results` (flattened text), trace with char count and
domains.

Provider ladder, first success wins:

```text
TavilySearch (if key valid)
  -> DuckDuckGo HTML
  -> Bing News RSS
  -> Google News RSS
  -> Wikipedia search API
  -> DuckDuckGo Instant Answer API
  -> Wikipedia supplemental lookup (title-matched, full extract, legal/statutory variants)
```

Hardening that exists because the happy path did not hold in practice:

- **Relevance filter** — tokens from the query must match the result's title/content/URL; a single
  match only counts if the token is ≥ 6 characters. Stops generic news drift.
- **Official-domain ranking** — for financial/statutory questions, `gov.in`, `rbi.org.in`,
  `epfindia.gov.in`, `mospi.gov.in`, `incometax.gov.in`, `labour.gov.in` sort first.
- **Query augmentation** — statutory questions get `site:` hints (`_official_query`) so the search
  engine is biased toward primary sources.
- **Article enrichment** — up to four pages are fetched and reduced to readable paragraphs
  (1800 chars) so the grader sees substance, not headlines.
- **Wikipedia supplement** — appended after the first provider succeeds, because statutory ceilings
  (e.g. Payment of Gratuity Act) are reliably stated in Wikipedia extracts but inconsistently in
  news. Uses a descriptive `User-Agent`; the browser UA got rate-limited.
- **Retry pacing** — 250 ms between providers; every provider failure is caught.

**Failure behaviour:** an empty result set is a valid outcome. It flows to the web grader and
becomes an honest refusal, not an exception.

---

### Stage 6 — Web Evidence Grading

**Input:** `question` + `web_results`. **Output:** `web_grade`.

Structured JSON grading (`good` / `weak`) with a deliberate fallback: on `json_validate_failed`
(observed with ~9 KB evidence), the plain LLM is asked for one word and the text is parsed. The
grader also records `failed_route="web"` so the rewriter knows where to retry.

---

### Stage 7 — Decision After Web Grading

| Condition | Next node |
|---|---|
| `web_grade == good` | `generate_from_web` |
| `web_grade == weak` and `retry_count < MAX_RETRIES (=1)` | `rewrite_query` |
| `web_grade == weak` and retries exhausted | `answer_insufficient` |

---

### Stage 8 — Query Rewriting (bounded)

**Input:** `question`, `retry_count`, `failed_route`. **Output:** new `current_query`, incremented
`retry_count`.

The LLM is instructed to preserve intent, be specific and search-friendly, never answer, and return
only the query. The graph then routes back to **web** (or KB if that was the failing route), which
is why the loop terminates: `retry_count` only increases, and the decision function checks it.

---

### Stage 9 — Grounded Generation

Two distinct prompts, because the constraints differ.

**KB generation**

- Answer **only** from the supplied context.
- Read tables by exact row (the prompt explicitly calls out Casual Leave vs Sick Leave).
- Quote the exact number or line used *before* explaining it.
- Name the specific policy document inside the answer.
- **Forbidden:** generic lines like "based on the Aurora Dynamics private KB" or
  "Source type: Private KB", and any hand-written Sources section — the server owns citations.

**Web generation**

- Answer **only** from web context; state that the KB was insufficient.
- Name the specific titles/domains used; include useful URLs.
- **Forbidden:** "Answer (based on web search)" headings and generic source-type lines.

Both paths pass through `_strip_generic_source_lines()` as a second line of defence — prompt rules
alone are never treated as a guarantee.

---

### Stage 10 — Response Assembly

`ask()` is the only place citations and the response contract are produced:

1. Strip generic source lines from the model output.
2. Resolve every retrieved chunk with `_kb_source_record()` into typed source records.
3. Aggregate chunk records into documents with `_aggregate_source_documents()` — `doc_type`,
   `doc_code`, `file_name`, `chunks`, `sections`.
4. For `private_kb`: append `**Sources:** <Doc Type> — <Section>`.
5. For `web_search`: parse `Title:` / `URL:` blocks and append titled sources with domains.
6. Measure `latency_ms` (wall clock around `app.invoke`).
7. Return the contract below.

```json
{
  "question": "...",
  "answer": "...",
  "source_used": "private_kb",
  "source_label": "Private KB",
  "kb_grade": "good",
  "web_grade": "",
  "retry_count": 0,
  "trace": [{"node": "Router", "detail": "..."}, {"node": "KB Retriever", "detail": "..."}],
  "kb_sources": [{"doc_type": "...", "doc_code": "...", "section": "...", "snippet": "..."}],
  "source_documents": [{"doc_type": "...", "chunks": 3, "sections": ["..."]}],
  "web_sources": [{"title": "...", "url": "...", "site": "..."}],
  "latency_ms": 2740
}
```

---

### Stage 11 — Telemetry (non-blocking)

After the response is returned, the API records one event: timestamp, source, grades, latency,
retry count, estimated tokens and the graph trace. It is wrapped in `try/except` and persisted
best-effort to `artifacts/telemetry.json` (last 400 events). **A telemetry failure can never fail a
chat request**, which is the correct trade-off for a sidecar.

---

## 5. Exact-Source Citations

Every KB answer resolves to a canonical document, never a placeholder.

| File | Document type | Code |
|---|---|---|
| `00_company_overview.md` | Company Overview & Internal Handbook | `CO-00` |
| `01_employee_handbook_hr_policy.md` | Employee Handbook & HR Policy | `HR-HB` |
| `02_leave_and_attendance_policy.md` | Leave & Attendance Policy | `LV-02` |
| `03_employee_directory.md` | Employee Directory | `DIR-03` |
| `04_payroll_and_salary_structure.md` | Payroll & Salary Structure | `PAY-04` |
| `05_payments_and_expense_reimbursement.md` | Payments & Expense Reimbursement Policy | `FIN-05` |
| `06_it_security_policy.md` | IT Security Policy | `IT-06` |
| `07_benefits_insurance_and_gratuity.md` | Benefits, Insurance & Gratuity Policy | `BEN-07` |
| `08_code_of_conduct.md` | Code of Conduct | `COC-08` |

Displayed footer example:

```text
**Sources:** Leave & Attendance Policy — 11. Frequently Asked Questions
```

Web answers receive the equivalent: `**Sources:** Payment of Gratuity Act, 1972 (en.wikipedia.org)`.

---

## 6. Observability Dashboard

A second top-level section beside Chat. It is **read-only** and shares no mutable state with the
chat path.

| Panel | Contents |
|---|---|
| Header | Health pill, environment badge, last-refreshed time, manual refresh, light/dark toggle |
| KPI strip | Total queries (lifetime + 24h), p50/p95 latency, KB hit rate, web fallback rate, faithfulness, answer relevancy, vector count, token usage — each with a sparkline |
| Completeness grid | Required keys, index reachability, embedding model, document/chunk counts, upload registry, 20 MB cap, retry guard, model + temperature, missing env vars |
| RAG evaluation | RAGAS baseline vs after with delta badges; ranx grouped comparison; filterable q01–q10 coverage table |
| Operations | Latency p50/p95/p99 bands, stacked source mix, hourly volume, token consumption, source donut, reliability gauges |
| Vector store | Vectors, namespace, dimension, indexed characters/tokens, re-index time, upload history |
| Token observatory | Groq TPD, Tavily credits, Pinecone vectors, remaining quota bars |
| Trace inspector | Expandable last-N graph executions with node-level detail |

**Two honest data modes.** With fewer than 3 recorded queries the dashboard runs in **Preview
telemetry** — charts are seeded from verification runs and explicitly labelled as such. Once real
traffic exists it switches to **Live telemetry** and every operational chart reads
`artifacts/telemetry.json`. Evaluation cards always read the real RAGAS/ranx artifacts, never
synthetic numbers.

---

## 7. Evaluation Results

Two independent evaluations over the same corpus: **retrieval quality** (ranx) and **answer
quality** (RAGAS). Baseline = fixed-size chunking. After = `semantic-markdown-v3` (+ reranking for
the retrieval comparison).

### 7.1 Retrieval — ranx

| Metric | Baseline | After · no rerank | After · rerank | Δ Baseline → Rerank |
|---|---:|---:|---:|---:|
| Recall@4 | 0.6400 | 0.5636 | **0.8136** | **+0.1736** |
| Recall@10 | 0.6400 | 0.7086 | **0.8136** | **+0.1736** |
| MRR | 0.8000 | 0.7033 | **0.8750** | **+0.0750** |
| nDCG@4 | 0.7025 | 0.5830 | **0.7975** | **+0.0950** |
| nDCG@10 | 0.6446 | 0.6282 | **0.7678** | **+0.1231** |

**Reading this honestly:** semantic chunking *alone* is not automatically better on every metric —
no-rerank loses Recall@4 and MRR versus the baseline. The gain appears when reranking is applied;
`after_rerank` leads all five metrics. The correct conclusion is "better chunks plus reranking",
not "better chunks alone".

### 7.2 Per-question coverage (q01–q10)

Coverage is the fraction of relevant chunks retrieved at a cutoff.

| Question | Baseline @4 | Rerank @4 | Rerank @10 |
|---|---:|---:|---:|
| q01 · L5 notice period | 1.00 | 1.00 | 1.00 |
| q02 · Casual leave days | **0.00** | **1.00** | 1.00 |
| q03 · Probation + notice | 1.00 | 1.00 | 1.00 |
| q04 · EPF contribution rate | 1.00 | 1.00 | 1.00 |
| q05 · Gratuity formula | 1.00 | 1.00 | 1.00 |
| q06 · Password requirements | 1.00 | 1.00 | 1.00 |
| q07 · MFA scope | 1.00 | 1.00 | 1.00 |
| q08 · Gift limit | 1.00 | 1.00 | 1.00 |
| q09 · Expense claim + hotel limit | 1.00 | 1.00 | 1.00 |
| q10 · Mission + founding year | **0.50** | **1.00** | 1.00 |

`after_rerank` reaches **full coverage at cutoff 4 on all ten questions** — the two baseline gaps
(casual leave, company mission) are closed. The no-rerank configuration regresses q08 and q10,
which is exactly why reranking is part of the "after" configuration rather than an optional extra.

### 7.3 Generation quality — RAGAS

| Metric | Baseline | After | Δ |
|---|---:|---:|---:|
| Faithfulness | 1.0000 | 1.0000 | 0.0000 |
| Answer relevancy | 0.7745 | **0.8840** | **+0.1095** |
| Context precision | 1.0000 | 0.9500 | −0.0500 |
| Context recall | 1.0000 | 1.0000 | 0.0000 |

**Interpretation**

- **Faithfulness stays at 1.0** — no unsupported claims, in either configuration. This is the
  metric that matters most for policy answers, and it is held by evidence grading plus grounded
  prompts.
- **Answer relevancy +0.1095** — the largest generation gain; answers address the question more
  directly after semantic chunking.
- **Context precision −0.05** — the accepted trade-off. More/broader context buys recall and
  relevancy at a small precision cost. Given the +0.1736 Recall@4 and +0.1095 relevancy, the
  trade is favourable; it is documented rather than hidden.

### 7.4 Golden dataset

`aurora_dynamics_golden_dataset_25.csv` — 25 schema-complete questions
(`id, category, question, gold_answer, expected_source, expected_document_type,
expected_document_file, expected_section, gold_rationale`), split across Private KB, Web Search,
General knowledge and one clarification case. It is the regression harness for routing and
citation correctness when the corpus or prompts change.

---

## 8. Production Readiness

### 8.1 What is genuinely hardened

| Area | Control |
|---|---|
| Retrieval failure | MMR-only degradation if the similarity pass raises |
| Weak evidence | Grader gate; generation cannot run on `weak` KB evidence |
| Infinite loops | `MAX_RETRIES = 1`, monotonic `retry_count`, directional rewrite |
| Provider outage | Tavily to five keyless search fallbacks; OpenCode to Groq |
| Malformed LLM JSON | Web grader falls back to plain-text `good`/`weak` parsing |
| Hallucinated citations | Generic source lines stripped; citations built server-side |
| Internal-question leakage | `_external_search_allowed()` blocks web fallback for internal-only questions |
| Ingestion abuse | Extension allowlist, 20 MB cap, empty-file rejection, SHA-256 dedupe, optional `X-Admin-Key` |
| Telemetry blast radius | Post-response, `try/except`-wrapped, JSON persisted atomically via temp-file replace |
| Dashboard risk | Read-only endpoints; no mutation of engine, graph, prompts or `/api/chat` |
| Determinism | Router is regex; `temperature=0`; deterministic `chunk_id`s and idempotent upserts |

### 8.2 What is *not* yet production-complete

Be explicit about this before pointing it at real employees:

- **No authentication or per-user authorization.** Anyone who can reach the port can chat. Add SSO
  (OIDC) and per-user rate limiting before exposure.
- **No container/deployment manifest.** There is no `Dockerfile`, compose file or IaC in the repo.
- **Telemetry is local JSON.** Fine for a single process; use a real sink (OTel, Prometheus,
  Postgres) for multi-worker or multi-instance deployments, and note that the in-process store is
  per-worker.
- **Evaluation is not in CI.** RAGAS/ranx artifacts are committed results, not a pipeline gate.
- **Index/version management is notebook-driven.** There is no `reindex` CLI; the version-aware
  upload logic lives in the notebook sections.
- **Provider quotas are free-tier.** Groq `200,000` tokens/day; Tavily `1,000` credits/month. The
  dashboard surfaces this; capacity planning is still required.
- **No PII/compliance controls in code.** If you index real HR data, add data classification,
  retention, redaction and access logging (relevant to DPDP/GDPR).

**Verdict:** production-*shaped* — the failure paths are engineered and observable. It is not
production-*certified* until auth, deployment packaging and a real telemetry sink are added.

---

## 9. Adopting This for Your Company

### Step 1 — Replace the corpus

1. Put your documents in one folder (markdown works best: headings become chunk boundaries).
2. Keep one policy per file with a clear `#` to `####` hierarchy. Tables are supported — the
   generator prompt reads them row-wise.
3. Remove boilerplate/legal footers that repeat on every page; they pollute embeddings.

### Step 2 — Register your document taxonomy

Edit in `app/rag_engine.py`:

```python
DOCUMENT_TYPES = {"your_file.md": "Human Readable Policy Name"}
DOCUMENT_CODES = {"your_file.md": "CODE-01"}
```

Citations come from these maps. If you skip this, answers cite a title-cased filename rather than a
named policy.

### Step 3 — Re-chunk and re-index

Use the notebook's sections 3–7 (document load → `semantic-markdown-v3` chunking → embeddings →
version-aware Pinecone upload). Keep `chunking_version` bumped whenever the strategy changes so
stale vectors are deleted rather than mixed.

### Step 4 — Point at your infrastructure

```env
PINECONE_API_KEY=...
GROQ_API_KEY=...
TAVILY_API_KEY=...
OPENCODE_API_KEY=...        # optional preferred provider
OPENCODE_BASE_URL=...       # optional
OPENCODE_MODEL=...          # optional
ADMIN_API_KEY=...           # optional: locks /api/ingest when set
```

Change `INDEX_NAME` and `NAMESPACE` in `app/rag_engine.py` if you are not using the demo index.

### Step 5 — Tune the domain signals

This is the highest-value tuning step. In `app/rag_engine.py`:

| Constant | What to add |
|---|---|
| `COMPANY_TOPIC_RE` | Your policy vocabulary (benefits, grades, equipment, travel) |
| `EXTERNAL_STRONG_RE` | Live data your users ask for (market rates, weather, news) |
| `EXTERNAL_WEAK_RE` / `RECENCY_RE` | Statutory/regulatory questions that need current sources |
| `RETRIEVAL_HINTS` | Question phrasing to canonical policy vocabulary pairs |
| `OFFICIAL_SITE_HINTS` | Primary-source domains for your regulators |
| `SIMPLE_CHAT_RE` | Greetings in your users' language |

### Step 6 — Validate before rollout

1. Build a golden set from your own FAQs using the 25-row CSV schema.
2. Run each question through `/api/chat`; assert `source_used`, `doc_code` and `section`.
3. Re-run RAGAS/ranx when you change chunking or prompts — do not eyeball it.
4. Watch the Analysis dashboard: KB hit rate should be high and `insufficient_evidence` should be
   explainable for every case.

### Step 7 — Harden for your environment

Add SSO, a container image, a telemetry sink and per-user rate limiting (see
[§8.2](#82-what-is-not-yet-production-complete)). Keep the ingestion endpoint behind
`ADMIN_API_KEY` or an internal network boundary.

---

## 10. Quickstart

```bash
# 1. Environment
python -m venv .venv
.venv\Scripts\activate                      # Windows
# source .venv/bin/activate                 # macOS / Linux
pip install -r requirements.txt
pip install fastapi uvicorn                 # serving layer

# 2. Secrets
copy .env.example .env                      # or create .env
#   PINECONE_API_KEY=...
#   GROQ_API_KEY=...
#   TAVILY_API_KEY=...            (optional — keyless fallbacks exist)
#   OPENCODE_API_KEY=...          (optional preferred provider)
#   ADMIN_API_KEY=...             (optional upload lock)

# 3. Run
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000` for Chat, `http://127.0.0.1:8000/#analysis` for Observability.

**Verified in this repository:** the server starts in ~18 s (embedding model load + Pinecone
handshake); `/`, `/static/analysis.css`, `/static/analysis.js`, `/api/health`, `/api/metrics` and
`/api/eval` all return `200`; `/api/health` reports **1,828 vectors, 9 documents**.

---

## 11. API Reference

| Method | Path | Auth | Purpose |
|---|---|---|---|
| `GET` | `/` | — | Chat UI |
| `GET` | `/api/health` | — | Liveness + engine stats (vectors, docs, model) |
| `POST` | `/api/chat` | — | Ask a question; returns the full response contract |
| `POST` | `/api/ingest` | `X-Admin-Key` if `ADMIN_API_KEY` set | Upload PDF/DOCX/TXT/MD (≤ 20 MB) |
| `GET` | `/api/metrics` | — | Read-only observability payload |
| `GET` | `/api/eval` | — | Raw RAGAS + ranx artifacts |

```bash
curl -s -X POST http://127.0.0.1:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"question":"What is the notice period for an L5 employee?"}'
```

```bash
curl -s -X POST http://127.0.0.1:8000/api/ingest \
  -H "X-Admin-Key: $ADMIN_API_KEY" \
  -F "file=@your_policy.pdf"
```

Ingestion responses are `indexed` or `duplicate` (SHA-256 match), with `doc_type`, `doc_code`
and `chunks`.

---

## 12. Repository Layout

```text
.
├── app/
│   ├── main.py                  # FastAPI routes: /, /api/chat, /api/ingest,
│   │                            #   /api/health, /api/metrics, /api/eval
│   ├── rag_engine.py            # AgenticRAGEngine: graph, retrieval, grading,
│   │                            #   web tool, citations, uploads, stats
│   ├── observability.py         # read-only metrics/eval payloads + telemetry store
│   └── static/
│       ├── index.html           # Chat UI (untouched by the dashboard)
│       ├── analysis.js          # Analysis dashboard renderer + chart engine
│       └── analysis.css         # Dashboard design system (Bklit-style tokens)
├── artifacts/
│   ├── eval_ragas.json          # RAGAS scores + graded Q/A rows
│   ├── eval_ranx.json           # retrieval metrics + q01–q10 coverage
│   ├── chunks_v3.pkl            # semantic-markdown-v3 chunk set
│   ├── baseline_chunks.pkl      # fixed-size baseline chunk set
│   └── uploads_registry.json    # ingestion registry (hash → document)
├── company_docs_pdf/            # 9 condensed policy PDFs
├── scripts/                     # doc generation + verification helpers
├── Agentic_RAG.executed.ipynb   # executed pipeline notebook (chunking → index → demos)
├── aurora_dynamics_golden_dataset_25.csv
├── requirements.txt
└── README.md
```

---

## 13. Configuration Reference

### Engine constants (`app/rag_engine.py`)

| Constant | Value | Meaning |
|---|---|---|
| `INDEX_NAME` | `industry-agentic-rag-kb` | Pinecone index |
| `NAMESPACE` | `langgraph-agentic-rag` | Vector namespace |
| `MAX_RETRIES` | `1` | Rewrite/retry ceiling |
| MMR retriever | `k=6, fetch_k=20, lambda_mult=0.5` | Diversity-aware retrieval |
| Similarity pass | `k=6` on expanded query | Vocabulary bridging |
| Chunk cap | `10` | Context size ceiling |
| `MAX_UPLOAD_BYTES` | `20 MB` | Ingestion guard |
| Upload chunking | `900 / 120` | Uploaded-file splitter |
| Upload formats | `.pdf .docx .txt .md` | Allowlist |

### Environment

| Variable | Required | Effect when missing |
|---|---|---|
| `PINECONE_API_KEY` | **Yes** | Engine cannot initialise |
| `GROQ_API_KEY` | **Yes** | No fallback LLM |
| `TAVILY_API_KEY` | No | Keyless search providers take over |
| `OPENCODE_API_KEY` | No | Groq is used |
| `ADMIN_API_KEY` | No | `/api/ingest` is open |
| `APP_ENV` / `ENVIRONMENT` | No | Badge shows `Local` |

### Pinned stack

`langgraph==1.2.12` · `langchain==1.4.3` · `langchain-core==1.6.6` ·
`langchain-pinecone==0.2.13` · `pinecone==7.3.0` · `langchain-groq==1.1.3` · `groq==0.37.1` ·
`langchain-huggingface==1.2.2` · `langchain-tavily==0.2.18` · `langchain-experimental==0.4.2` ·
`sentence-transformers==6.1.0` · `torch==2.14.1`

> `fastapi` and `uvicorn` are installed in the environment but are not listed in
> `requirements.txt`; add them when you build a deployment image.

---

## 14. Limitations & Roadmap

**Known limitations**

- Router is rule-based: a genuinely new domain needs new regexes (by design — it keeps routing
  auditable).
- Web quality is provider-dependent; the keyless ladder is resilient, not authoritative.
- Token counts are estimates (`chars ÷ 4`), surfaced as `≈` in the UI.
- Free-tier quotas (`200k` TPD Groq, `1,000` Tavily credits/month) cap throughput.
- The observability telemetry is per-process JSON, so horizontal scaling splits the view.

**Roadmap**

1. OIDC/SSO + per-user rate limiting for the chat endpoint.
2. CI gate that re-runs RAGAS/ranx and fails on regression thresholds.
3. `reindex` CLI with explicit chunk-version diffing.
4. OTel/Prometheus telemetry sink and alerting on `insufficient_evidence` and p95 latency.
5. Cross-encoder reranking in the live path (the evaluation already shows its value).
6. Multi-tenant namespaces per department, with per-tenant citation maps.

---

<p align="center">
  <sub>Built with LangGraph · Pinecone · Groq · FastAPI — private knowledge first, evidence before answers.</sub>
</p>
