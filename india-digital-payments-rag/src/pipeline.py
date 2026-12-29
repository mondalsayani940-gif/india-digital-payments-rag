from src.retrieval.hybrid_search import hybrid_search
from src.retrieval.reranker import rerank
from src.generation.generator import generate_answer

def answer_question(query: str, top_k: int = 5):
    retrieved = hybrid_search(query, top_k=top_k * 2)
    ranked = rerank(query, retrieved, top_k=top_k)
    answer = generate_answer(query, ranked)
    return {"answer": answer, "sources": ranked}
