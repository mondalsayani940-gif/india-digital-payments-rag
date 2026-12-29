import pytest
from src.retrieval.hybrid_search import reciprocal_rank_fusion


def test_rrf_combines_ranked_lists():
    a = {"chunk_id": "a", "text": "alpha"}
    b = {"chunk_id": "b", "text": "beta"}

    result = reciprocal_rank_fusion(
        [[a, b], [b, a]],
        top_k=2
    )

    assert len(result) == 2
    assert result[0]["rrf_score"] == result[1]["rrf_score"]


def test_rrf_prioritizes_consistently_high_ranked_chunk():
    a = {"chunk_id": "a", "text": "alpha"}
    b = {"chunk_id": "b", "text": "beta"}
    c = {"chunk_id": "c", "text": "gamma"}

    result = reciprocal_rank_fusion(
        [[a, b, c], [a, c, b]],
        top_k=3
    )

    assert result[0]["chunk_id"] == "a"


def test_rrf_removes_duplicate_chunks():
    a = {"chunk_id": "a", "text": "alpha"}

    result = reciprocal_rank_fusion(
        [[a], [a]],
        top_k=5
    )

    assert len(result) == 1


def test_rrf_returns_empty_for_empty_results():
    result = reciprocal_rank_fusion(
        [[], []],
        top_k=5
    )

    assert result == []


def test_rrf_rejects_invalid_k():
    with pytest.raises(ValueError):
        reciprocal_rank_fusion(
            [[{"chunk_id": "a", "text": "alpha"}]],
            k=0
        )


def test_rrf_rejects_invalid_top_k():
    with pytest.raises(ValueError):
        reciprocal_rank_fusion(
            [[]],
            top_k=0
        )
