# India Digital Payments & Consumer Rights Assistant

An evidence-grounded Retrieval-Augmented Generation (RAG) assistant for questions about UPI failures, digital-payment complaints, suspected fraud, and consumer grievance procedures.

**Status:** In progress — starter implementation.

## What this project is designed to do
1. Extract text from official PDF documents while preserving document names and page numbers.
2. Split extracted text into overlapping chunks with source metadata.
3. Retrieve relevant passages using semantic and keyword search.
4. Combine retrieval results with Reciprocal Rank Fusion (RRF).
5. Optionally rerank passages and generate answers with source/page references.
6. Expose the pipeline through FastAPI and a Streamlit interface.
7. Evaluate retrieval and answer quality using a fixed question set.

## Important limitations
- This is an educational prototype, not legal, banking, or financial advice.
- It must not claim that a complaint will be resolved by a particular date unless an official source says so.
- Never ask users for OTPs, UPI PINs, passwords, card CVVs, or full account details.
- If the retrieved documents do not support an answer, the assistant should say that the evidence is insufficient and direct users to official channels.
- Do not upload copyrighted PDFs, private documents, API keys, or personal data to GitHub. Keep raw documents local unless redistribution is explicitly permitted.

## Official source starting points
See [`docs/dataset_sources.md`](docs/dataset_sources.md). Download documents only from official websites and record their title, URL, access date, and page count.

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Add official PDFs
Place permitted PDF files in `data/raw/`. This folder is ignored by Git except for `.gitkeep`.

Then run:
```powershell
python -m src.ingestion
python -m src.chunking
```

The extracted page text and chunks are written under `data/processed/`, which is also ignored by Git.

## Run tests
```powershell
python -m pytest -q
```

## Run the API
```powershell
uvicorn api.main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## Run the Streamlit app
```powershell
streamlit run app/streamlit_app.py
```

## Environment variables
Copy `.env.example` to `.env` and add credentials only if you implement a hosted LLM provider. Never commit `.env`.

## Planned architecture
PDF ingestion → page-aware chunking → embeddings + FAISS / BM25 → hybrid retrieval (RRF) → reranking → grounded generation → API/UI → evaluation → Docker/AWS deployment.

## Evaluation
The initial question set is in `evaluation/test_questions.json`. Report retrieval metrics and groundedness only after running reproducible experiments. Do not invent performance numbers.

## License
See `LICENSE`. Review the licensing terms of every external document and dependency separately.
