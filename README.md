# SENTINEL — Advanced Agentic RAG Copilot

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
4. [Exact-Source Citations](#4-exact-source-citations)
5. [Observability Dashboard](#5-observability-dashboard)
6. [Evaluation Results](#6-evaluation-results)
7. [Adopting This for Your Company](#7-adopting-this-for-your-company)
8. [Quickstart](#8-quickstart)
9. [Repository Layout](#9-repository-layout)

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

### 3.1 Agent workflow (LangGraph)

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

### 3.2 Agent state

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

## 4. Exact-Source Citations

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

## 5. Observability Dashboard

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

## 6. Evaluation Results

Two independent evaluations over the same corpus: **retrieval quality** (ranx) and **answer
quality** (RAGAS). Baseline = fixed-size chunking. After = `semantic-markdown-v3` (+ reranking for
the retrieval comparison).

### 6.1 Retrieval — ranx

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

### 6.2 Per-question coverage (q01–q10)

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

### 6.3 Generation quality — RAGAS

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

### 6.4 Golden dataset

`aurora_dynamics_golden_dataset_25.csv` — 25 schema-complete questions
(`id, category, question, gold_answer, expected_source, expected_document_type,
expected_document_file, expected_section, gold_rationale`), split across Private KB, Web Search,
General knowledge and one clarification case. It is the regression harness for routing and
citation correctness when the corpus or prompts change.

---

## 7. Adopting This for Your Company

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

Add SSO, a container image, a telemetry sink and per-user rate limiting before exposing
the service to real employees. Keep the ingestion endpoint behind `ADMIN_API_KEY` or an
internal network boundary.

---

## 8. Quickstart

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

### 8.1 Run with Docker

```bash
copy .env.example .env      # Windows
cp .env.example .env        # macOS / Linux
# fill in PINECONE_API_KEY and GROQ_API_KEY (the engine cannot start without them)

docker compose up --build
```

Open `http://localhost:8000` for Chat and `http://localhost:8000/#analysis` for Observability.
`/api/health` returns `{"status": "ok", ...}` once the embedding model and the Pinecone handshake are up.

**What the image does**

| Decision | Reason |
|---|---|
| `python:3.13-slim`, multi-stage build | Build toolchain stays out of the runtime layer |
| Runs as `appuser` (uid 10001) | No root process serving HTTP |
| `all-MiniLM-L6-v2` baked in at build time | Startup never waits on — or fails because of — a Hugging Face download |
| Listens on `${PORT:-8000}` | App Platform injects `PORT`; compose and droplet runs stay on 8000 |
| Writable `artifacts/` + named volume | `telemetry.json` and `uploads_registry.json` survive restarts |
| Healthcheck on `/api/health`, 90 s start period | Covers the ~18 s cold start plus embedding load |

`.env` is excluded by `.dockerignore`, so secrets are passed at run time and never baked into the image.

### 8.2 Deploy to DigitalOcean

**App Platform (builds from your Git repo).** Push the repository, create an app, and let it detect
the `Dockerfile`. Keep the HTTP port at the platform default `8080` — the container reads `PORT`, so
nothing needs changing — then add `PINECONE_API_KEY` and `GROQ_API_KEY` (optionally
`TAVILY_API_KEY`, `ADMIN_API_KEY`) as run-time environment variables. Choose an instance with at
least **2 GB RAM** (`apps-s-1vcpu-2gb` or larger); torch plus the embedding model does not fit in
512 MB. Attach a volume mounted at `/app/artifacts` if telemetry should persist across deployments.

**Droplet (`docker compose`).** On a 2 GB+ Ubuntu droplet with Docker installed:

```bash
git clone <your-repo> && cd <your-repo>
cp .env.example .env && nano .env      # add the API keys
docker compose up -d --build
```

Terminate TLS with Caddy, Nginx, or a DigitalOcean Load Balancer in front of it — the container
serves plain HTTP on 8000.

> The image is large: `torch` and its dependencies dominate, so the first build is slow and needs a
> few GB of free disk. No GPU is required at runtime — embeddings run on CPU — but the default PyPI
> `torch` wheel still bundles CUDA libraries, which is what makes the image big.

---

## 9. Repository Layout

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
├── Dockerfile                   # multi-stage python:3.13-slim image, runs non-root
├── docker-compose.yml           # local / droplet run with env vars + artifacts volume
├── .env.example                 # required and optional environment variables
└── README.md
```

---


### Pinned stack

`langgraph==1.2.12` · `langchain==1.4.3` · `langchain-core==1.6.6` ·
`langchain-pinecone==0.2.13` · `pinecone==7.3.0` · `langchain-groq==1.1.3` · `groq==0.37.1` ·
`langchain-huggingface==1.2.2` · `langchain-tavily==0.2.18` · `langchain-experimental==0.4.2` ·
`sentence-transformers==6.1.0` · `torch==2.14.1`

> `fastapi`, `uvicorn[standard]` and `pypdf` are listed in `requirements.txt` so the container
> image installs the serving layer; `torch` runs on CPU and needs no GPU runtime.


---

<p align="center">
  <sub>Built with LangGraph · Pinecone · Groq · FastAPI — private knowledge first, evidence before answers.</sub>
</p>
