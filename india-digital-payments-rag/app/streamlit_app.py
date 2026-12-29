import streamlit as st
from src.pipeline import answer_question

st.set_page_config(page_title="Digital Payments Help Assistant", page_icon="🔎")
st.title("India Digital Payments & Consumer Rights Assistant")
st.caption("Prototype: answers are based on the official documents indexed by the project.")

question = st.text_area("Describe your digital-payment question (do not share OTPs, PINs, passwords or account numbers).")
if st.button("Search official guidance", type="primary"):
    if len(question.strip()) < 5:
        st.warning("Please enter a little more detail.")
    else:
        try:
            with st.spinner("Searching indexed documents..."):
                result = answer_question(question.strip())
            st.write(result["answer"])
            with st.expander("Retrieved sources"):
                for source in result["sources"]:
                    st.markdown(f'**{source["source"]}, page {source["page"]}**')
                    st.write(source["text"])
        except FileNotFoundError as exc:
            st.error(str(exc))
