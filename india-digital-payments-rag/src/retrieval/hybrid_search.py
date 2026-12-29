from src.retrieval.faiss_store import search_faiss
from src.retrieval.bm25_search import search_bm25

def reciprocal_rank_fusion(result_lists, k: int = 60, top_k: int = 5):
    fused = {}
    records = {}
    for results in result_lists:
        for rank, item in enumerate(results, start=1):
            key = item["chunk_id"]
            records[key] = item
            fused[key] = fused.get(key, 0.0) + 1.0 / (k + rank)
    ordered = sorted(fused, key=fused.get, reverse=True)[:top_k]
    return [{**records[key], "rrf_score": fused[key]} for key in ordered]

def hybrid_search(query: str, top_k: int = 5):
    semantic = search_faiss(query, top_k=top_k * 2)
    keyword = search_bm25(query, top_k=top_k * 2)
    return reciprocal_rank_fusion([semantic, keyword], top_k=top_k)
