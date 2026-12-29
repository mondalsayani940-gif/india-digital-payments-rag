
import json

from src.config import (
    PAGES_FILE,
    CHUNKS_FILE,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    PROCESSED_DIR
)


def split_text(
    text: str,
    chunk_size: int = CHUNK_SIZE,
    overlap: int = CHUNK_OVERLAP
) -> list[str]:

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Require chunk_size > overlap >= 0.")

    text = " ".join(text.split())

    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        # Avoid cutting a word in the middle
        if end < len(text):
            boundary = text.rfind(" ", start, end)

            if boundary > start:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = max(end - overlap, start + 1)

    return chunks


def build_chunks():

    if not PAGES_FILE.exists():
        raise FileNotFoundError(
            "Run `python -m src.ingestion` first."
        )

    pages = json.loads(
        PAGES_FILE.read_text(encoding="utf-8")
    )

    output = []

    for record in pages:

        text_chunks = split_text(record["text"])

        for index, chunk in enumerate(text_chunks):

            output.append({
                "chunk_id": (
                    f'{record["source"]}-'
                    f'p{record["page"]}-c{index}'
                ),
                "source": record["source"],
                "page": record["page"],
                "text": chunk
            })

    PROCESSED_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    CHUNKS_FILE.write_text(
        json.dumps(output, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"Total pages processed: {len(pages)}") #
    print(f"Total chunks created: {len(output)}")
    print(f"Output saved to: {CHUNKS_FILE}")

    return output


if __name__ == "__main__":
    build_chunks()
