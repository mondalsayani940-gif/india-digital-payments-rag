import json
from rank_bm25 import BM25Okapi
from src.config import CHUNKS_FILE

def search_bm25(query: str, top_k: int = 5):
    if not CHUNKS_FILE.exists():
        raise FileNotFoundError("Run `python -m src.chunking` first.")
    chunks = json.loads(CHUNKS_FILE.read_text(encoding="utf-8"))
    if not chunks:
        return []
    tokenized = [item["text"].lower().split() for item in chunks]
    engine = BM25Okapi(tokenized)
    scores = engine.get_scores(query.lower().split())
    ranked = sorted(enumerate(scores), key=lambda pair: pair[1], reverse=True)[:top_k]
    return [{**chunks[i], "score": float(score)} for i, score in ranked if score > 0]
