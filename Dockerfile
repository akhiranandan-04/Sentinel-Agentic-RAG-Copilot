# syntax=docker/dockerfile:1
# Aurora Dynamics Agentic RAG Copilot — production image.
# The app is CPU-only (MiniLM embeddings + hosted Groq/Pinecone), so no GPU runtime is needed.

FROM python:3.13-slim AS builder

ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /build

# Build tools for any dependency that has no manylinux wheel.
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN python -m venv /opt/venv \
    && /opt/venv/bin/pip install --upgrade pip \
    && /opt/venv/bin/pip install -r requirements.txt


FROM python:3.13-slim AS runtime

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/opt/venv/bin:$PATH" \
    HF_HOME=/opt/hf-cache \
    SENTENCE_TRANSFORMERS_HOME=/opt/hf-cache \
    TOKENIZERS_PARALLELISM=false \
    PORT=8000

# libgomp1 is required by torch/scikit-learn at import time.
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgomp1 \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 10001 --shell /usr/sbin/nologin appuser

COPY --from=builder /opt/venv /opt/venv

# Bake the embedding model into the image so startup never depends on a
# Hugging Face download (and works in networks that block it).
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')"

WORKDIR /app

COPY app ./app
COPY artifacts ./artifacts

# Runtime writes telemetry.json and uploads_registry.json into artifacts/.
RUN mkdir -p /app/artifacts \
    && chown -R appuser:appuser /app /opt/hf-cache

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=90s --retries=3 \
    CMD python -c "import os,sys,urllib.request; p=os.environ.get('PORT','8000'); sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:%s/api/health' % p, timeout=4).status == 200 else 1)"

# DigitalOcean App Platform injects PORT; default keeps local/droplet runs on 8000.
CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
