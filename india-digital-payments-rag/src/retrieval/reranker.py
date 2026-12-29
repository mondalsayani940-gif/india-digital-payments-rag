from sentence_transformers import CrossEncoder

MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

# Load the model once instead of loading it for every query.
_model = None


def get_reranker():
    global _model

    if _model is None:
        _model = CrossEncoder(MODEL_NAME)

    return _model


def rerank(query: str, passages: list[dict], top_k: int = 5):
    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    if not passages:
        return []

    valid_passages = [
        item for item in passages
        if item.get("text") and item["text"].strip()
    ]

    if not valid_passages:
        return []

    model = get_reranker()

    pairs = [
        (query.strip(), item["text"])
        for item in valid_passages
    ]

    scores = model.predict(pairs)

    ranked = sorted(
        zip(valid_passages, scores),
        key=lambda pair: float(pair[1]),
        reverse=True
    )

    return [
        {
            **item,
            "rerank_score": float(score)
        }
        for item, score in ranked[:top_k]
    ]
