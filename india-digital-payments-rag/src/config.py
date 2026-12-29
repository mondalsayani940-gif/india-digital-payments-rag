from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
PAGES_FILE = PROCESSED_DIR / "extracted_pages.json"
CHUNKS_FILE = PROCESSED_DIR / "chunks.json"

CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
