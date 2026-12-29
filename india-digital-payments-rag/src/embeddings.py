import json
import numpy as np
from sentence_transformers import SentenceTransformer
from src.config import CHUNKS_FILE, PROCESSED_DIR, EMBEDDING_MODEL

INDEX_FILE = PROCESSED_DIR / "faiss.index"
MATRIX_FILE = PROCESSED_DIR / "embeddings.npy"

def create_embeddings():
    if not CHUNKS_FILE.exists():
        raise FileNotFoundError("Run `python -m src.chunking` first.")
    chunks = json.loads(CHUNKS_FILE.read_text(encoding="utf-8"))
    if not chunks:
        raise ValueError("No chunks available to embed.")
    model = SentenceTransformer(EMBEDDING_MODEL)
    matrix = model.encode(
        [item["text"] for item in chunks],
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    ).astype("float32")
    np.save(MATRIX_FILE, matrix)
    (PROCESSED_DIR / "embedded_chunks.json").write_text(
        json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return matrix

if __name__ == "__main__":
    matrix = create_embeddings()
    print(f"Saved embeddings with shape {matrix.shape}")
