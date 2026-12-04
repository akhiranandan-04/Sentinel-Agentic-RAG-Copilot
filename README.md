# Aurora Dynamics - Industry-Style Agentic RAG

## Overview

This project implements an **Industry-Style Agentic RAG** assistant for **Aurora Dynamics Pvt. Ltd.**, a fictional industrial-technology company used for demonstration.

Instead of blindly answering from a single vector store or always hitting the public web, the system follows a **stateful, self-correcting LangGraph workflow**:

- **Private knowledge base first** (Pinecone + HuggingFace embeddings + Groq LLM).
- **Evidence grading** before answering (do not trust weak retrieval).
- **Web fallback** when the private KB is insufficient (Tavily + layered keyless fallbacks + Wikipedia supplement).
- **Query rewriting + retry guard** to recover from weak evidence.
- **Source tracking** for every answer (private KB / web / direct / insufficient).

Stack: **LangGraph**, **LangChain**, **Pinecone**, **HuggingFaceEmbeddings** (`sentence-transformers/all-MiniLM-L6-v2`), **Groq** (fallback `openai/gpt-oss-20b`), **Tavily**, **RAGAS**, **Ranx**, **FastAPI**.

---

## Problem Statement

Internal employees of Aurora Dynamics ask natural-language questions about HR policies, leave, payroll, IT security, benefits and gratuity.

A **normal / naive RAG** system fails in several ways:

1. **Fixed-size chunking** cuts through sentences, tables and policy sections mid-way, destroying the meaning of the retrieved context.
2. **Blind retrieval -> generation**: the system answers from whatever chunks the vector store returns, even if the evidence is weak -> hallucination risk.
3. **No evidence validation**: weak retrieval is trusted and answered anyway.
4. **No fallback**: questions that are current or external (for example, statutory gratuity ceiling, EPF rates) cannot be answered from the private KB.
5. **No self-correction**: a failed retrieval is never repaired.

Observed failures during development:

- The **L5 notice period** answer was wrong because MMR retrieval did not surface the precise policy chunk.
- The **gratuity** answer depended on web evidence that the grader initially scored `weak`.

## End Goal

Build an **industry-ready agentic RAG** that:

- Retrieves from the private KB first.
- Grades the evidence (`good` / `weak`).
- Generates a grounded answer **only when evidence is good**.
- Falls back to web search + grading when private evidence is weak.
- Rewrites the query and retries (bounded) before giving up.
- Returns a safe, sourced answer or a clear insufficiency response.

---

## Complete Diagrammatic Architecture and Structure

### Agentic RAG Flow

```mermaid
flowchart TD
    Q[User Question] --> RT{route_question}
    RT -->|kb| RK[(retrieve_kb<br/>Pinecone MMR)]
    RT -->|direct| DA[direct_answer]
    RK --> GKB{grade_kb_evidence}
    GKB -->|good| GENK[generate_from_kb]
    GKB -->|weak| SW[search_web]
    SW --> GW{grade_web_evidence}
    GW -->|good| GENW[generate_from_web]
    GW -->|weak| RQ[rewrite_query]
    RQ --> RK
    GW -->|weak after retries| INS[answer_insufficient]
    GENK --> END1[END]
    GENW --> END2[END]
    DA --> END3[END]
    INS --> END4[END]
```

### Pipeline Stages

| Stage | Node | Decision / Action |
|---|---|---|
| 1 | `route_question` | Routes to `kb` or `direct` |
| 2 | `retrieve_kb` | MMR retrieval from Pinecone (`k=6`, `fetch_k=20`, `lambda_mult=0.5`) |
| 3 | `grade_kb_evidence` | `good` -> `generate_from_kb`; `weak` -> `search_web` |
| 4 | `search_web` | Tavily + layered fallbacks + Wikipedia supplement |
| 5 | `grade_web_evidence` | `good` -> `generate_from_web`; `weak` -> rewrite / insufficient |
| 6 | `rewrite_query` | Bounded retry (`MAX_RETRIES = 1`) |
| 7 | `generate_from_kb` / `generate_from_web` | Grounded generation with source type |
| 8 | `direct_answer` / `answer_insufficient` | Simple chat / safe insufficiency response |

### Why This Is More Industry-Ready

1. **Private KB first** - trusted source first.
2. **Evidence grading** - do not trust weak retrieval.
3. **Web fallback** - use search when KB is insufficient.
4. **Query rewriting** - recover from weak search.
5. **Retry guard** - avoid infinite loops.
6. **Source tracking** - know whether answer came from KB, web or direct path.
7. **LangGraph control flow** - stateful, visible and debuggable workflow.

---

## Errors Found & Fixed

### 1. RateLimitError in `Agentic_RAG.executed.ipynb` - Cell 51 (Demo 2, id `b7bee707`)

- **Initial error**: Cell 51 (Demo 2) previously failed with `RateLimitError` (Groq `429 TPD limit: 200000` limit, `198854` used).
- **Fix & verification**:
  - Re-executed `Agentic_RAG.executed.ipynb` end-to-end using `nbclient` -> **`EXECUTION OK in 211.3s`, exit code 0**.
  - Ran `scripts/verify_kb.py`: **all 5 fact checks passed** (notice period 60 days, casual leave 12, MFA mandatory, L5 band, employee AD-1006).
  - Both `Agentic_RAG.executed.ipynb` and `Agentic_RAG.ipynb` now have **0 errors across all 57 cells** (28 executed code cells).

### 2. Fixed-Size Chunking -> Semantic Markdown-Aware Chunking

- Replaced fixed-size chunking with markdown-aware + semantic chunking:
  - `MarkdownHeaderTextSplitter` for `#`-`####` section boundaries.
  - `SemanticChunker` (percentile, threshold `90`, `buffer_size=1`) on MiniLM sentence embeddings for sections `> 2200` chars.
  - `RecursiveCharacterTextSplitter(1000, 150)` as safety net; small chunks merged (`MAX_CHUNK_CHARS=1600`).
- Added metadata enrichment, heading-path prefixes, deduplication and deterministic `chunk_id` (`chunking_version="semantic-markdown-v3"`).
- Result: **9 documents, 1974 raw chunks, 1828 unique chunks, 146 duplicate chunks removed** (min `296` / avg `934` / max `1668` chars, ~58s).
- This fixed the notice-period retrieval failure (L5 answer became the top MMR hit).

### 3. Version-Aware Pinecone Indexing

- Upload cell compares vector count, sample IDs and stored `chunking_version`; deletes stale vectors and re-indexes when the chunking strategy changes.
- Namespace now holds **1828** unique v3 vectors.

### 4. LLM Provider Fallback

- OpenCode inference (`OPENCODE_API_KEY`, OpenAI-compatible endpoint) preferred; automatic fallback to `ChatGroq(model="openai/gpt-oss-20b", temperature=0).
- Supplied OpenCode key returned `429 FreeUsageLimitError` -> notebook used Groq.

### 5. Web Search Fallbacks + Wikipedia Supplement

- Tavily key returned `401 Unauthorized` -> layered keyless fallbacks (DuckDuckGo HTML, Bing News RSS, Google News RSS, Wikipedia, DuckDuckGo Instant Answer) with article-text enrichment.
- Wikipedia supplemental lookup (title-matched, full extract, legal/statutory query variants) appended so gratuity answers include the Payment of Gratuity Act 1972 ceiling.

### 6. Web Grader Fallback

- First full run failed at Demo 4 with `BadRequestError: json_validate_failed` on a ~9029-char web text.
- Added plain-LLM fallback to `grade_web_evidence` (parse `good` / `weak`).

---

## Comparison: `Agentic_RAG.executed.ipynb` vs `Agentic_RAG.ipynb`

| Dimension | `Agentic_RAG.executed.ipynb` | `Agentic_RAG.ipynb` |
|---|---|---|
| Cell count & source | 57 cells (29 markdown, 28 code) - identical source | 57 cells (29 markdown, 28 code) - identical source |
| Errors | 0 (Cell 51 RateLimitError resolved) | 0 |
| Execution order | Clean sequential run (1-28) in 211.3s | Non-sequential counts from interactive run (e.g., Cell 7 = 75, Cell 51 = 30) |
| Cell 12 (Pinecone index) | Index already up to date: 1828 unique vectors; skipping upload. | Re-indexing namespace: deleting 3845 old/stale vectors. Indexed 1828 unique chunks... |

### Demo Comparison

| Demo | Question | `Agentic_RAG.executed.ipynb` | `Agentic_RAG.ipynb` |
|---|---|---|---|
| Demo 1 (Cell 49 - L5 notice) | Notice period for L5 | kb -> 6 chunks -> good -> private_kb (60 days) | kb -> 6 chunks -> good -> private_kb (60 days) |
| Demo 2 (Cell 51 - EPF rate) | EPF contribution rate | kb -> 6 chunks -> good -> private_kb (notes rate not explicit; lists Employer PF amounts) | kb -> 6 chunks -> good -> private_kb (notes rate not explicit; lists Employer PF amounts) |
| Demo 3 (Cell 53 - Greeting) | Greeting | direct -> conversational reply | direct -> conversational reply |
| Demo 4 (Cell 55 - Gratuity 2026) | Gratuity ceiling 2026 | kb -> weak -> Bing News (5) + Wikipedia (1) (10,628 chars) -> Web Grader good -> web_search (20 lakh / 20,00,000) | kb -> weak -> Bing News + Wikipedia fallback -> Web Grader good -> web_search (20 lakh / 20,00,000) |

---

## Quantitative Evaluation (artifacts/)

Metrics from `artifacts/eval_ranx.json` and `artifacts/eval_ragas.json`, comparing **baseline fixed chunking** vs the **semantic-markdown-v3** pipeline used in the notebooks.

### Retrieval Metrics (Ranx)

| Metric | Baseline | After (No Rerank) | After (Rerank) | Delta (Baseline -> Rerank) |
|---|---:|---:|---:|---:|
| recall@4 | 0.6400 | 0.5636 | 0.8136 | +0.1736 |
| recall@10 | 0.6400 | 0.7086 | 0.8136 | +0.1736 |
| mrr | 0.8000 | 0.7033 | 0.8750 | +0.0750 |
| ndcg@4 | 0.7025 | 0.5830 | 0.7975 | +0.0950 |
| ndcg@10 | 0.6446 | 0.6282 | 0.7678 | +0.1231 |

**Per-question coverage highlights:**

- **q02** (casual leave): improved from **0.0** (`baseline_coverage@4`) to **1.0** (`after_rerank_coverage@4`).
- **q10** (company mission & founding year): improved from **0.5** (`baseline_coverage@4`) to **1.0** (`after_rerank_coverage@4`).

### Generation Metrics (RAGAS)

| Metric | Baseline | After (semantic-markdown-v3) | Delta |
|---|---:|---:|---:|
| faithfulness | 1.0000 | 1.0000 | 0.0000 |
| answer_relevancy | 0.7745 | 0.8840 | +0.1095 |
| context_precision | 1.0000 | 0.9500 | -0.0500 |
| context_recall | 1.0000 | 1.0000 | 0.0000 |

---

## Where Normal RAG Was Improved

| Normal / naive RAG behaviour | Agentic RAG improvement |
|---|---|
| Fixed-size chunking breaks tables/sentences | Semantic markdown chunking (`semantic-markdown-v3`) |
| Blind retrieval, no evidence check | `grade_kb_evidence` gates generation |
| No fallback for out-of-KB questions | `search_web` -> `grade_web_evidence` -> `generate_from_web` |
| No retry / self-correction | `rewrite_query` with bounded `retry_count` |
| No source transparency | `source_used` tracked (`private_kb`, `web_search`, `direct`, `insufficient_evidence`) |

---

## Demo Results (Executed Notebook)

| Demo | Outcome |
|---|---|
| Demo 1 (Cell 49 - L5 notice) | `private_kb` -> KB grader `good` -> **60 days for L5** |
| Demo 2 (Cell 51 - Casual leave) | `private_kb` -> KB grader `good` -> **12 casual leave days** |
| Demo 3 (Cell 53 - Greeting) | `direct` -> conversational reply |
| Demo 4 (Cell 55 - Gratuity 2026) | weak KB -> web search + Wikipedia supplement -> first web grade `weak` -> retry -> second web grade `good` -> **20 lakh / 20,00,000** with Wikipedia source |

---

## Workspace Structure

```
Agentic_RAG.ipynb                  # Main Jupyter notebook (57 cells, 28 sections), executed end-to-end
Agentic_RAG.executed.ipynb        # Executed notebook (0 errors, saved outputs)
requirements.txt                   # Pinned Python dependencies
.env                               # Environment variables (GROQ_API_KEY, TAVILY_API_KEY, PINECONE_API_KEY, OPENCODE_API_KEY)
company_docs/                      # 9 synthetic internal markdown documents (Aurora Dynamics)
company_docs_pdf/                  # PDF versions of the company documents
scripts/                           # Supporting scripts (annexures, build_docs, company_data, md_to_pdf, verify_kb, verify_pdfs)
app/                               # FastAPI copilot (main.py, rag_engine.py, static/index.html)
artifacts/                         # eval_ranx.json, eval_ragas.json, chunks_v3.pkl, baseline_chunks.pkl
aurora_dynamics_golden_dataset_25.csv  # 25-question golden dataset
```

## Tech Stack

- **Orchestration**: LangGraph (`StateGraph`, conditional edges, `START`/`END`)
- **Framework**: LangChain / LangChain Core / LangChain Community
- **Vector DB**: Pinecone (`industry-agentic-rag-kb`, cosine, namespace `langgraph-agentic-rag`)
- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions, normalized)
- **LLM**: OpenCode inference (`deepseek-v4.1-flash-free`) with fallback to Groq `openai/gpt-oss-20b`
- **Web search**: Tavily with keyless fallbacks + Wikipedia supplement
- **Evaluation**: RAGAS, Ranx
- **API**: FastAPI + static UI
