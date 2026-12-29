from src.ingestion import extract_pdf_pages

def test_extract_pdf_pages_requires_existing_pdf(tmp_path):
    missing = tmp_path / "missing.pdf"
    try:
        extract_pdf_pages(missing)
    except Exception:
        return
    assert False, "Expected an error for a missing PDF"
