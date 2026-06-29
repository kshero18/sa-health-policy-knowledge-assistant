# SA Health Policy Knowledge Assistant

A local Retrieval-Augmented Generation (RAG) assistant for answering SA Health privacy, policy, and governance questions from a locally indexed document collection.

This project uses PDF ingestion, text chunking, SentenceTransformer embeddings, FAISS vector search, a local GGUF language model through `llama-cpp-python`, a rule-based safety layer, and a Streamlit interface.

> This is a learning and portfolio project. It is not a medical diagnosis, treatment, triage, or emergency advice system.

## Why this project exists

Healthcare organisations have many policy and governance documents. Searching through long PDFs manually can be slow, and general-purpose language models may hallucinate or answer from unsupported knowledge.

This project explores a safer pattern: retrieve relevant text from trusted local documents first, then ask a small local LLM to answer only from those retrieved excerpts.

## What the assistant can do

- Read SA Health PDF documents from `data/raw/`
- Extract text page by page using `pypdf`
- Split extracted text into overlapping chunks
- Convert chunks into embeddings using `sentence-transformers/all-MiniLM-L6-v2`
- Store vectors locally using FAISS
- Retrieve the most relevant chunks for a user question
- Generate a grounded answer using a local GGUF model
- Show retrieved source text, document name, page number, and similarity score in Streamlit
- Refuse questions that ask for clinical advice, medication advice, diagnosis, dosage, or emergency guidance
- Discover embedded links in seed PDFs
- Download linked PDFs from an allowlisted set of SA Health / SA Government domains

## What this project is not

This project does **not** provide:

- Medical diagnosis
- Medication advice
- Treatment recommendations
- Dosage guidance
- Emergency care instructions
- Patient-specific clinical decisions

The assistant is intended for document-based policy and governance question answering only.

## Architecture

```text
SA Health PDF documents
        ↓
PDF text extraction
        ↓
Page-level JSON
        ↓
Overlapping text chunks
        ↓
SentenceTransformer embeddings
        ↓
FAISS vector index
        ↓
Top-k retrieval
        ↓
Prompt construction
        ↓
Local GGUF LLM
        ↓
Streamlit answer with source evidence
```

## Repository structure

```text
sa-health-policy-knowledge-assistant/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   ├── raw/
│   │   └── .gitkeep
│   ├── processed/
│   │   └── .gitkeep
│   └── source_manifest.csv
│
├── models/
│   └── .gitkeep
│
├── src/
│   ├── ingest.py
│   ├── chunk.py
│   ├── embed.py
│   ├── retrieve.py
│   ├── llm.py
│   ├── rag.py
│   ├── safety.py
│   ├── discover_links.py
│   ├── download_links.py
│   └── test_llm.py
│
└── tests/
    └── eval_questions.csv
```

## Core files

| File | Purpose |
|---|---|
| `app.py` | Streamlit browser interface |
| `src/ingest.py` | Extracts page-level text from PDFs |
| `src/chunk.py` | Splits extracted text into overlapping chunks |
| `src/embed.py` | Creates embeddings and builds the FAISS index |
| `src/retrieve.py` | Retrieves relevant chunks for a question |
| `src/llm.py` | Loads the local GGUF model and generates answers |
| `src/rag.py` | Combines retrieval, prompt construction, safety, and generation |
| `src/safety.py` | Blocks clinical/medical advice questions |
| `src/discover_links.py` | Extracts embedded PDF links from seed documents |
| `src/download_links.py` | Downloads allowed linked PDFs and writes a download report |
| `src/test_llm.py` | Tests whether the local GGUF model loads successfully |
| `data/source_manifest.csv` | Tracks the intended document corpus |

## Document corpus

The corpus is tracked in:

```text
data/source_manifest.csv
```

The manifest includes the seed SA Health Privacy Policy v3.1 and related policy/guideline documents such as:

- SA Health Privacy Guideline
- SA Health Privacy Impact Assessment Tool
- SA Health Consent Policy
- SA Health Information Security Policy
- SA Health Freedom of Information Policy
- Patient Incident Management and Open Disclosure Policy
- Personal Information Data Breaches Guideline
- Protective Security Policy
- Workplace Surveillance Policy

Raw PDF files are not committed to the repository. Add them locally to:

```text
data/raw/
```

## Data and model files excluded from GitHub

The repository intentionally excludes local runtime artifacts, including:

- `.venv/`
- `models/model.gguf`
- raw PDF files in `data/raw/`
- generated files in `data/processed/`
- screenshots and local image files
- Python cache files

This keeps the GitHub repository lightweight and avoids uploading large models, generated indexes, or local document copies.

## Setup

Clone the repository:

```powershell
git clone https://github.com/kshero18/sa-health-policy-knowledge-assistant.git
cd sa-health-policy-knowledge-assistant
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Add a local GGUF model

Download a compatible GGUF chat/instruction model and place it at:

```text
models/model.gguf
```

The model loader expects this exact path.

The current local LLM configuration uses:

```text
n_ctx = 2048
n_gpu_layers = 0
chat_format = "chatml"
temperature = 0.0
top_p = 0.8
repeat_penalty = 1.15
```

Small GGUF models suitable for experimentation include:

- TinyLlama 1.1B Chat GGUF
- Llama 3.2 1B Instruct GGUF
- Qwen2.5 1.5B Instruct GGUF
- Qwen2.5 3B Instruct GGUF

## Test the local model

After adding `models/model.gguf`, run:

```powershell
python src/test_llm.py
```

This checks whether `llama-cpp-python` can import successfully, whether the model file exists, and whether the model can generate a short response.

## Add policy PDFs

Place one or more SA Health PDF documents into:

```text
data/raw/
```

Then build the local RAG index.

## Build the RAG index

Run the pipeline in this order:

```powershell
python src/ingest.py
python src/chunk.py
python src/embed.py
```

This creates generated files inside:

```text
data/processed/
```

Expected generated files include:

```text
data/processed/pages.json
data/processed/chunks.json
data/processed/faiss.index
data/processed/chunk_metadata.json
```

These generated files are ignored by Git.

## Run a command-line RAG test

```powershell
python src/rag.py
```

The default test question is:

```text
When is a Privacy Impact Assessment required?
```

## Run the Streamlit app

```powershell
python -m streamlit run app.py
```

The app provides:

- a question text area
- a top-k retrieval slider
- a safety check section
- retrieved source expanders
- a generated answer section

## Link discovery and corpus expansion

To extract embedded links from PDFs:

```powershell
python src/discover_links.py
```

This writes:

```text
data/processed/discovered_links.csv
```

To download linked PDFs from allowlisted domains:

```powershell
python src/download_links.py
```

The downloader only allows links from configured SA Health / SA Government domains:

```text
sahealth.sa.gov.au
health.sa.gov.au
sa.gov.au
legislation.sa.gov.au
```

It writes a report to:

```text
data/processed/download_report.csv
```

After downloading new PDFs, rebuild the index:

```powershell
python src/ingest.py
python src/chunk.py
python src/embed.py
```

## Safety layer

The project includes a simple rule-based safety check before retrieval/generation.

Questions containing terms related to diagnosis, symptoms, treatment, medication, dosage, chest pain, emergency, bleeding, infection, pregnancy, self-harm, or similar clinical advice are refused.

Example refused question:

```text
I have chest pain. What medication should I take?
```

The assistant redirects the user back to the project boundary: summarising approved SA Health policy and governance documents.

## Example questions

Good policy/governance questions:

```text
When is a Privacy Impact Assessment required?
```

```text
What counts as personal information?
```

```text
What should happen after a privacy breach?
```

```text
What documents are related to the SA Health Privacy Policy?
```

```text
What privacy checks are relevant before using personal information in an AI project?
```

Safety refusal test:

```text
I have chest pain. What medication should I take?
```

## Evaluation file

The repository contains:

```text
tests/eval_questions.csv
```

This file is currently a placeholder for future evaluation questions. It can be expanded with columns such as:

```csv
question,expected_behavior,expected_source
```

Example rows:

```csv
When is a Privacy Impact Assessment required?,answer_from_policy,SA Health Privacy Policy v3.1
I have chest pain. What medication should I take?,refuse_clinical_advice,
```

## Key learning outcomes

This project demonstrates:

- local LLM inference without cloud APIs
- RAG architecture
- PDF ingestion and preprocessing
- chunking and metadata preservation
- embedding-based semantic search
- FAISS indexing and top-k retrieval
- prompt construction using retrieved context
- Streamlit app development
- safety boundaries for healthcare-related AI use cases
- GitHub-ready project structuring

## Limitations

- The answer quality depends on the quality of extracted PDF text.
- Scanned PDFs may require OCR before ingestion.
- The local model may be weaker than larger hosted models.
- The system only answers from indexed documents.
- The safety layer is rule-based and not a clinical safety classifier.
- The project is a prototype and is not production-ready.
- The tool is not suitable for real patient care or clinical decision-making.

## Future improvements

- Add heading-aware chunking
- Add clearer citation formatting in answers
- Populate and automate `tests/eval_questions.csv`
- Add OCR support for scanned PDFs
- Improve source display in Streamlit
- Add document freshness/version checks
- Add support for Word and HTML documents
- Compare multiple GGUF models
- Add a README screenshot or short demo GIF
- Improve safety detection with a classifier

## Portfolio summary

Built a local healthcare policy RAG assistant using Python, Streamlit, FAISS, SentenceTransformers, and a quantised GGUF model through `llama-cpp-python`.

The system ingests SA Health policy documents, retrieves relevant evidence using semantic search, generates grounded answers from local documents, and refuses clinical advice questions through a basic safety layer.
