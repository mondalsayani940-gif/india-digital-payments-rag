import pytest
from src.generation.generator import (
    generate_answer,
    build_evidence_context
)


def test_generation_falls_back_when_no_evidence():
    answer = generate_answer("UPI failed", [])

    assert "could not find relevant" in answer.lower()


def test_generation_rejects_empty_query():
    with pytest.raises(ValueError):
        generate_answer("", [])


def test_generation_rejects_whitespace_query():
    with pytest.raises(ValueError):
        generate_answer("   ", [])


def test_evidence_context_includes_source_and_page():
    passages = [
        {
            "source": "RBI_guidelines.pdf",
            "page": 5,
            "text": "Customers can raise complaints."
        }
    ]

    context = build_evidence_context(passages)

    assert "RBI_guidelines.pdf" in context
    assert "Page: 5" in context
    assert "Customers can raise complaints." in context


def test_generation_discloses_starter_limitation():
    passages = [
        {
            "source": "NPCI_guidelines.pdf",
            "page": 2,
            "text": "UPI supports digital payments."
        }
    ]

    answer = generate_answer("What is UPI?", passages)

    assert "LLM generation layer has not yet been connected" in answer
