import pytest
from src.chunking import split_text


def test_split_text_returns_content():
    result = split_text(
        "one two three",
        chunk_size=7,
        overlap=0
    )

    assert result == ["one two", "three"]


def test_split_text_rejects_invalid_overlap():
    with pytest.raises(ValueError):
        split_text(
            "some words",
            chunk_size=3,
            overlap=3
        )


def test_split_text_rejects_zero_chunk_size():
    with pytest.raises(ValueError):
        split_text(
            "some words",
            chunk_size=0,
            overlap=0
        )


def test_split_text_handles_empty_text():
    assert split_text("") == []


def test_split_text_handles_whitespace():
    assert split_text("   \n  ") == []


def test_split_text_preserves_all_words():
    result = split_text(
        "RBI provides digital payment guidance",
        chunk_size=15,
        overlap=0
    )

    reconstructed = " ".join(result)

    assert reconstructed == "RBI provides digital payment guidance"
