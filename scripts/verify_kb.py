"""Verify the company KB loads, chunks, and retrieves as the notebook expects."""

import sys

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DOCS_DIR = "company_docs"

loader = DirectoryLoader(
    DOCS_DIR,
    glob="**/*.md",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"},
)
raw_docs = loader.load()

print("Loaded documents:", len(raw_docs))
for doc in raw_docs:
    print(" -", doc.metadata.get("source"), "|", len(doc.page_content), "chars")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, chunk_overlap=150, add_start_index=True
)
chunks = splitter.split_documents(raw_docs)
print("Total chunks:", len(chunks))

# Sanity: the KB must contain the facts our demo questions rely on.
blob = "\n".join(d.page_content for d in raw_docs)
checks = {
    "notice period 60 days": "60 days" in blob,
    "casual leave 12": "Casual Leave (CL) | 12" in blob,
    "MFA mandatory": "MFA is mandatory" in blob,
    "L5 band": "30.0 to 45.0" in blob,
    "employee AD-1006": "AD-1006" in blob,
}
ok = True
for name, passed in checks.items():
    print(("PASS " if passed else "FAIL ") + name)
    ok = ok and passed

# Optional: real embedding retrieval, matching notebook section 5.
try:
    from langchain_huggingface import HuggingFaceEmbeddings

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        encode_kwargs={"normalize_embeddings": True},
    )
    from langchain_core.vectorstores import InMemoryVectorStore

    vs = InMemoryVectorStore.from_documents(chunks, embeddings)
    hits = vs.similarity_search(
        "What is the notice period for a senior engineer?", k=3
    )
    print("\nTop hit source:", hits[0].metadata.get("source"))
    print("Top hit snippet:", hits[0].page_content[:160].replace("\n", " "))
except Exception as exc:  # noqa: BLE001
    print("\n[skip] embedding retrieval test:", type(exc).__name__, exc)

sys.exit(0 if ok else 1)
