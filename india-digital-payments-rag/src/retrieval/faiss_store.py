import json
import faiss
import numpy as np
from src.config import PROCESSED_DIR

def build_faiss_index():
    matrix_path = PROCESSED_DIR / "embeddings.npy"
    if not matrix_path.exists():
        raise FileNotFoundError("Run `python -m src.embeddings` first.")
    matrix = np.load(matrix_path).astype("float32")
    index = faiss.IndexFlatIP(matrix.shape[1])
    index.add(matrix)
    faiss.write_index(index, str(PROCESSED_DIR / "faiss.index"))
    return index

def search_faiss(query: str, top_k: int = 5):
    from sentence_transformers import SentenceTransformer
    index_path = PROCESSED_DIR / "faiss.index"
    chunks_path = PROCESSED_DIR / "embedded_chunks.json"
    if not index_path.exists() or not chunks_path.exists():
        raise FileNotFoundError("Build embeddings and the FAISS index first.")
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    vector = model.encode([query], convert_to_numpy=True, normalize_embeddings=True).astype("float32")
    index = faiss.read_index(str(index_path))
    scores, ids = index.search(vector, top_k)
    chunks = json.loads(chunks_path.read_text(encoding="utf-8"))
    return [
        {**chunks[int(i)], "score": float(score)}
        for score, i in zip(scores[0], ids[0]) if i >= 0
    ]
