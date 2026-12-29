
import json
import numpy as np

from sentence_transformers import SentenceTransformer

from src.config import (
    CHUNKS_FILE,
    PROCESSED_DIR,
    EMBEDDING_MODEL
)

INDEX_FILE = PROCESSED_DIR / "faiss.index"
MATRIX_FILE = PROCESSED_DIR / "embeddings.npy"
EMBEDDED_CHUNKS_FILE = PROCESSED_DIR / "embedded_chunks.json"


def create_embeddings(batch_size: int = 32):

    if not CHUNKS_FILE.exists():
        raise FileNotFoundError(
            "Run `python -m src.chunking` first."
        )

    if batch_size <= 0:
        raise ValueError("batch_size must be positive.")

    chunks = json.loads(
        CHUNKS_FILE.read_text(encoding="utf-8")
    )

    if not chunks:
        raise ValueError("No chunks available to embed.")

    texts = [item["text"] for item in chunks]

    if any(not text.strip() for text in texts):
        raise ValueError("Empty text found in document chunks.")

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    model = SentenceTransformer(EMBEDDING_MODEL)

    matrix = model.encode(
        texts,
        batch_size=batch_size,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    ).astype("float32")

    if matrix.ndim != 2:
        raise ValueError("Expected a 2D embedding matrix.")

    if matrix.shape[0] != len(chunks):
        raise ValueError("Embedding count does not match chunk count.")

    if not np.isfinite(matrix).all():
        raise ValueError("Embedding matrix contains invalid values.")

    np.save(MATRIX_FILE, matrix)

    EMBEDDED_CHUNKS_FILE.write_text(
        json.dumps(chunks, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"Total chunks embedded: {len(chunks)}")
    print(f"Embedding dimension: {matrix.shape[1]}")
    print(f"Embedding matrix shape: {matrix.shape}")
    print(f"Saved to: {MATRIX_FILE}")

    return matrix


if __name__ == "__main__":
    matrix = create_embeddings()
    print("Embedding generation completed successfully.")
