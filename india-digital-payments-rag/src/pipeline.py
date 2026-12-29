from src.retrieval.hybrid_search import hybrid_search
from src.retrieval.reranker import rerank
from src.generation.generator import generate_answer


def answer_question(query: str, top_k: int = 5) -> dict:
    """
    Retrieve relevant document passages, rerank them,
    and generate an evidence-based response.
    """

    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    query = query.strip()

    # Step 1: Retrieve candidate passages using hybrid search.
    retrieved = hybrid_search(
        query,
        top_k=top_k * 2
    )

    # Step 2: Rerank candidate passages using Cross-Encoder.
    ranked = rerank(
        query,
        retrieved,
        top_k=top_k
    )

    # Step 3: Generate an evidence-based response.
    answer = generate_answer(
        query,
        ranked
    )

    # Step 4: Return answer and source metadata.
    sources = [
    {
        "source": item.get("source"),
        "page": item.get("page"),
        "chunk_id": item.get("chunk_id"),
        "rerank_score": item.get("rerank_score"),
        "text": item.get("text")
    }
    for item in ranked
]

    return {
        "query": query,
        "answer": answer,
        "sources": sources,
        "retrieved_count": len(retrieved),
        "reranked_count": len(ranked)
    }
