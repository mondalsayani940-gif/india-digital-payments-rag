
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
            f"No PDF files found in {raw_dir}. "
            "Add at least one permitted official PDF."
        )

    all_pages = []
    failed_files = []

    for pdf in pdfs:
        try:
            pages = extract_pdf_pages(pdf)
            all_pages.extend(pages)

            print(
                f"Processed: {pdf.name} | "
                f"Extracted pages: {len(pages)}"
            )

        except Exception as error:
            failed_files.append({
                "source": pdf.name,
                "error": str(error)
            })

            print(f"Failed: {pdf.name} | {error}")

    if not all_pages:
        raise ValueError(
            "No readable text extracted from the available PDF files."
        )

    PAGES_FILE.write_text(
        json.dumps(all_pages, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print("\nINGESTION SUMMARY")
    print(f"PDF files found: {len(pdfs)}")
    print(f"Successfully extracted pages: {len(all_pages)}")
    print(f"Failed PDF files: {len(failed_files)}")
    print(f"Output file: {PAGES_FILE}")

    return all_pages


if __name__ == "__main__":
    ingest_all()
