from src.chunking import split_text

def test_split_text_returns_content():
    assert split_text("one two three", chunk_size=2, overlap=0) == ["one two", "three"]

def test_split_text_rejects_invalid_overlap():
    try:
        split_text("some words", chunk_size=3, overlap=3)
    except ValueError:
        return
    assert False, "Expected ValueError"
