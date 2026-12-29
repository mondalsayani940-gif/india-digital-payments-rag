from src.retrieval.hybrid_search import reciprocal_rank_fusion

def test_rrf_combines_ranked_lists():
    a = {"chunk_id": "a", "text": "alpha"}
    b = {"chunk_id": "b", "text": "beta"}
    result = reciprocal_rank_fusion([[a, b], [b, a]], top_k=2)
    assert len(result) == 2
    assert result[0]["rrf_score"] == result[1]["rrf_score"]
