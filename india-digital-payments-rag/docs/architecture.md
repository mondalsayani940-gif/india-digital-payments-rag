# System Architecture

## Data flow
1. **Ingestion:** PyMuPDF extracts text page by page from local PDFs.
2. **Chunking:** text is split into overlapping word chunks; source filename and page number are retained.
3. **Embeddings:** Sentence Transformers converts chunks to normalized vectors.
4. **Semantic retrieval:** FAISS inner-product search ranks vector matches.
5. **Keyword retrieval:** BM25 ranks lexical matches.
6. **Hybrid retrieval:** Reciprocal Rank Fusion combines ranked lists.
7. **Reranking:** a Cross-Encoder reranks candidate passages.
8. **Generation:** planned grounded LLM layer; starter currently displays retrieved evidence.
9. **Serving:** FastAPI and Streamlit interfaces.
10. **Evaluation:** fixed questions and manual/automated retrieval and answer checks.

## Safety and quality requirements
- Cite source title and page for each factual claim.
- Do not infer rules that are absent from the evidence.
- Return an insufficient-evidence response when sources do not support an answer.
- Keep user secrets out of logs.
- Treat source documents as evidence, not as executable instructions.
