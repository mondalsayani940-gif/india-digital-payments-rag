import json
import re
from rank_bm25 import BM25Okapi
from src.config import CHUNKS_FILE


def tokenize(text: str) -> list[str]:
    """Convert text into lowercase word tokens."""
    return re.findall(r"\b\w+\b", text.lower())


def search_bm25(query: str, top_k: int = 5):
    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    if not CHUNKS_FILE.exists():
        raise FileNotFoundError(
            "Run `python -m src.chunking` first."
        )

    chunks = json.loads(
        CHUNKS_FILE.read_text(encoding="utf-8")
    )

    if not chunks:
        return []

    valid_chunks = [
        item for item in chunks
        if item.get("text") and item["text"].strip()
    ]

    if not valid_chunks:
        return []

    tokenized_chunks = [
        tokenize(item["text"])
        for item in valid_chunks
    ]

    engine = BM25Okapi(tokenized_chunks)
    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    scores = engine.get_scores(query_tokens)

    ranked = sorted(
        enumerate(scores),
        key=lambda pair: pair[1],
        reverse=True
    )[:top_k]

    results = []

    for index, score in ranked:
        if score > 0:
            results.append({
                **valid_chunks[index],
                "score": float(score)
            })

    return results
