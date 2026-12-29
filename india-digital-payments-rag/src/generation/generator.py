def build_evidence_context(passages: list[dict]) -> str:
    blocks = []
    for item in passages:
        blocks.append(
            f'Source: {item["source"]}, page {item["page"]}\n{item["text"]}'
        )
    return "\n\n---\n\n".join(blocks)

def generate_answer(query: str, passages: list[dict]) -> str:
    if not passages:
        return (
            "I could not find relevant supporting information in the indexed documents. "
            "Please consult the relevant official RBI, NPCI, bank, or consumer-grievance channel."
        )
    # Deliberately no fabricated LLM call in the starter template.
    # Next step: connect an LLM and enforce evidence-only answers with citations.
    evidence = build_evidence_context(passages)
    return (
        "Evidence retrieved from the indexed documents:\n\n"
        f"{evidence}\n\n"
        "This starter version displays retrieved evidence rather than generating "
        "a final answer. Add and evaluate a grounded LLM generation layer before "
        "describing this as a completed conversational assistant."
    )
