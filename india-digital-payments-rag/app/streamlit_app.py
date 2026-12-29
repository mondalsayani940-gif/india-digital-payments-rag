import streamlit as st
from src.pipeline import answer_question

st.set_page_config(
    page_title="Digital Payments Help Assistant",
    page_icon="🔎",
    layout="centered"
)

st.title("India Digital Payments & Consumer Rights Assistant")

st.caption(
    "Prototype: Find guidance from indexed official RBI, NPCI "
    "and consumer-protection documents."
)

st.info(
    "Never share your OTP, UPI PIN, password, card details "
    "or bank account number."
)

question = st.text_area(
    "Describe your digital-payment question:",
    placeholder="Example: My UPI transaction failed, but money was deducted. What should I do?",
    height=120,
    max_chars=2000
)

if st.button("Search official guidance", type="primary"):

    if len(question.strip()) < 5:
        st.warning("Please enter at least 5 characters.")

    else:
        try:
            with st.spinner("Searching official documents..."):

                result = answer_question(question.strip())

            st.subheader("Assistant response")
            st.write(result["answer"])

            st.caption(
                f"Retrieved {result['retrieved_count']} passages "
                f"and selected {result['reranked_count']} passages."
            )

            with st.expander("Retrieved source references"):

                for source in result["sources"]:
                    st.markdown(
                        f"**{source['source']}, page {source['page']}**"
                    )

                    st.caption(
                        f"Chunk ID: {source['chunk_id']}"
                    )

                    st.caption(
                        f"Reranking score: {source['rerank_score']:.4f}"
                    )

        except FileNotFoundError as exc:
            st.error(str(exc))

        except ValueError as exc:
            st.warning(str(exc))

        except Exception:
            st.error(
                "Something went wrong while processing your question. "
                "Please try again."
            )
