from src.retrieval.faiss_store import search_faiss
from src.retrieval.bm25_search import search_bm25


def reciprocal_rank_fusion(
    result_lists,
    k: int = 60,
    top_k: int = 5
):
    if k <= 0:
        raise ValueError("RRF constant k must be positive.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    fused = {}
    records = {}

    for results in result_lists:
        for rank, item in enumerate(results, start=1):
            chunk_id = item.get("chunk_id")

            if not chunk_id:
                continue

            records[chunk_id] = item

            fused[chunk_id] = (
                fused.get(chunk_id, 0.0)
                + 1.0 / (k + rank)
            )

    ordered = sorted(
        fused,
        key=lambda chunk_id: fused[chunk_id],
        reverse=True
    )[:top_k]

    return [
        {
            **records[chunk_id],
            "rrf_score": float(fused[chunk_id])
        }
        for chunk_id in ordered
    ]


def hybrid_search(query: str, top_k: int = 5):
    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    semantic_results = search_faiss(
        query,
        top_k=top_k * 2
    )

    keyword_results = search_bm25(
        query,
        top_k=top_k * 2
    )

    fused_results = reciprocal_rank_fusion(
        [semantic_results, keyword_results],
        k=60,
        top_k=top_k
    )

    return fused_results
