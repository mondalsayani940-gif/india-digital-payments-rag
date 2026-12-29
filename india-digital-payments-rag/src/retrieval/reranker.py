from sentence_transformers import CrossEncoder

MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

def rerank(query: str, passages: list[dict], top_k: int = 5):
    if not passages:
        return []
    model = CrossEncoder(MODEL_NAME)
    pairs = [(query, item["text"]) for item in passages]
    scores = model.predict(pairs)
    ranked = sorted(zip(passages, scores), key=lambda pair: float(pair[1]), reverse=True)
    return [{**item, "rerank_score": float(score)} for item, score in ranked[:top_k]]
