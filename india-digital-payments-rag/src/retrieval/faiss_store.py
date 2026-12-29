
import json
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

from src.config import PROCESSED_DIR, EMBEDDING_MODEL

MATRIX_FILE = PROCESSED_DIR / "embeddings.npy"
INDEX_FILE = PROCESSED_DIR / "faiss.index"
CHUNKS_FILE = PROCESSED_DIR / "embedded_chunks.json"


def build_faiss_index():
    if not MATRIX_FILE.exists():
        raise FileNotFoundError(
            "Run `python -m src.embeddings` first."
        )

    matrix = np.load(MATRIX_FILE).astype("float32")

    if matrix.ndim != 2 or matrix.shape[0] == 0:
        raise ValueError("Invalid or empty embedding matrix.")

    if not np.isfinite(matrix).all():
        raise ValueError("Embedding matrix contains invalid values.")

    index = faiss.IndexFlatIP(matrix.shape[1])
    index.add(matrix)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, str(INDEX_FILE))

    print(f"FAISS index created with {index.ntotal} vectors.")

    return index


def search_faiss(query: str, top_k: int = 5):
    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    if not INDEX_FILE.exists() or not CHUNKS_FILE.exists():
        raise FileNotFoundError(
            "Build embeddings and the FAISS index first."
        )

    chunks = json.loads(
        CHUNKS_FILE.read_text(encoding="utf-8")
    )

    if not chunks:
        raise ValueError("No document chunks available.")

    index = faiss.read_index(str(INDEX_FILE))

    if index.ntotal != len(chunks):
        raise ValueError(
            "FAISS index and document chunk count do not match."
        )

    model = SentenceTransformer(EMBEDDING_MODEL)

    vector = model.encode(
        [query.strip()],
        convert_to_numpy=True,
        normalize_embeddings=True
    ).astype("float32")

    if vector.shape[1] != index.d:
        raise ValueError("Query and index dimensions do not match.")

    k = min(top_k, index.ntotal)

    scores, ids = index.search(vector, k)

    results = []

    for score, idx in zip(scores[0], ids[0]):
        if idx >= 0:
            results.append({
                **chunks[int(idx)],
                "score": float(score)
            })

    return results


if __name__ == "__main__":
    build_faiss_index()

