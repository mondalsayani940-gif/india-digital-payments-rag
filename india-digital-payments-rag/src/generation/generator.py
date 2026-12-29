def build_evidence_context(passages: list[dict]) -> str:
    if not passages:
        return ""

    blocks = []

    for index, item in enumerate(passages, start=1):
        source = item.get("source", "Unknown source")
        page = item.get("page", "Unknown page")
        text = item.get("text", "").strip()

        if not text:
            continue

        blocks.append(
            f"[Evidence {index}]\n"
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content:\n{text}"
        )

    return "\n\n---\n\n".join(blocks)


def generate_answer(query: str, passages: list[dict]) -> str:
    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if not passages:
        return (
            "I could not find relevant supporting information in the "
            "indexed documents. Please consult the relevant official "
            "RBI, NPCI, bank, or consumer-grievance channel."
        )

    evidence = build_evidence_context(passages)

    if not evidence:
        return (
            "No usable evidence was found in the retrieved passages. "
            "Please consult the relevant official sources."
        )

    return (
        "Evidence retrieved from the indexed documents:\n\n"
        f"{evidence}\n\n"
        "This is the evidence-retrieval stage of the assistant. "
        "A grounded LLM generation layer has not yet been connected. "
        "Do not treat this output as a final answer or verified advice."
    )
