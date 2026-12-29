import json
from pathlib import Path
import fitz
from src.config import RAW_DIR, PROCESSED_DIR, PAGES_FILE

def extract_pdf_pages(pdf_path: Path) -> list[dict]:
    records = []
    with fitz.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()
            if text:
                records.append({
                    "source": pdf_path.name,
                    "page": page_number,
                    "text": text
                })
    return records

def ingest_all(raw_dir: Path = RAW_DIR) -> list[dict]:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    pdfs = sorted(raw_dir.glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(
            f"No PDF files found in {raw_dir}. Add at least one permitted official PDF."
        )
    pages = []
    for pdf in pdfs:
        pages.extend(extract_pdf_pages(pdf))
    PAGES_FILE.write_text(json.dumps(pages, ensure_ascii=False, indent=2), encoding="utf-8")
    return pages

if __name__ == "__main__":
    pages = ingest_all()
    print(f"Extracted {len(pages)} non-empty pages to {PAGES_FILE}")
