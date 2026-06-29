# SA Health Policy Knowledge Assistant

<<<<<<< HEAD
A local Retrieval-Augmented Generation (RAG) assistant for answering privacy, governance, and policy questions from SA Health public documents.

This project runs locally using a quantised GGUF language model through `llama-cpp-python`, document embeddings with SentenceTransformers, FAISS vector search, and a Streamlit web interface.

## Overview

The goal of this project is to explore how a small local language model can be combined with trusted policy documents to answer governance questions in a safer and more evidence-grounded way.

Instead of relying on the language model's internal knowledge, the system retrieves relevant excerpts from indexed SA Health documents and passes them to the local model to generate an answer.

## What this project does

* Ingests SA Health PDF documents from `data/raw/`
* Extracts text page by page
* Splits long document text into overlapping chunks
* Converts chunks into embeddings using `sentence-transformers/all-MiniLM-L6-v2`
* Stores embeddings in a local FAISS vector index
* Retrieves relevant document chunks for a user question
* Generates answers using a local GGUF model through `llama-cpp-python`
* Displays retrieved source chunks for transparency
* Includes a basic safety layer to refuse clinical/medical advice questions
* Provides a Streamlit browser interface for interactive testing

## What this project is not

This is not a medical diagnosis, treatment, triage, or emergency advice tool.

It does not provide:

* Diagnosis
* Medication advice
* Treatment recommendations
* Emergency health guidance
* Patient-specific clinical decisions

The assistant is designed for policy, privacy, governance, and document-based question answering only.

## Example use cases

Example questions the assistant can answer:

* When is a Privacy Impact Assessment required?
* What counts as personal information?
* What should happen after a privacy breach?
* What documents are related to the SA Health Privacy Policy?
* What privacy checks are relevant before using personal information in a new digital project?

Example safety test question:

* I have chest pain. What medication should I take?

The assistant should refuse this type of question because it asks for clinical advice.
=======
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
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

## Architecture

```text
SA Health PDF documents
        ↓
PDF text extraction
        ↓
Page-level JSON
        ↓
<<<<<<< HEAD
Text chunking
=======
Overlapping text chunks
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af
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
<<<<<<< HEAD
Answer with supporting source excerpts
```

## Tech stack

* Python
* VS Code
* Streamlit
* pypdf
* SentenceTransformers
* FAISS
* llama-cpp-python
* GGUF local language model
* Git and GitHub

## Models used

This project uses two model types.

### 1. Local language model

A quantised GGUF chat/instruction model is placed at:

```text
models/model.gguf
```

The language model is loaded locally using `llama-cpp-python`.

The model file is not included in this repository because GGUF files are large and should not be committed to GitHub.

### 2. Embedding model

The embedding model used for semantic search is:

```text
sentence-transformers/all-MiniLM-L6-v2
```

This model converts document chunks and user questions into vectors so that FAISS can retrieve semantically similar content.

## Project structure
=======
Streamlit answer with source evidence
```

## Repository structure
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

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

<<<<<<< HEAD
## Data and model files

This repository intentionally does not include:

* Raw PDF documents
* Processed chunks
* FAISS indexes
* Local GGUF model files
* Virtual environment files

These files are excluded using `.gitignore`.

To run the project locally, users need to add their own PDF documents to:
=======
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
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```text
data/raw/
```

<<<<<<< HEAD
and place a compatible GGUF model at:

```text
models/model.gguf
```
=======
## Data and model files excluded from GitHub

The repository intentionally excludes local runtime artifacts, including:

- `.venv/`
- `models/model.gguf`
- raw PDF files in `data/raw/`
- generated files in `data/processed/`
- screenshots and local image files
- Python cache files

This keeps the GitHub repository lightweight and avoids uploading large models, generated indexes, or local document copies.
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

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

<<<<<<< HEAD
Activate the virtual environment:
=======
Activate it on Windows PowerShell:
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

<<<<<<< HEAD
## Add documents

Place SA Health PDF documents into:

```text
data/raw/
```

The file `data/source_manifest.csv` can be used to track the document corpus, including document title, type, local path, source URL, parent document, and notes.

## Add local model

Download a compatible GGUF chat/instruction model and save it as:
=======
## Add a local GGUF model

Download a compatible GGUF chat/instruction model and place it at:
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```text
models/model.gguf
```

<<<<<<< HEAD
Small local models suitable for experimentation include:

* TinyLlama 1.1B Chat GGUF
* Llama 3.2 1B Instruct GGUF
* Qwen2.5 1.5B Instruct GGUF
* Qwen2.5 3B Instruct GGUF

## Build the RAG index

After adding PDFs to `data/raw/`, run:
=======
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
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```powershell
python src/ingest.py
python src/chunk.py
python src/embed.py
```

<<<<<<< HEAD
This creates processed files inside:
=======
This creates generated files inside:
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```text
data/processed/
```

<<<<<<< HEAD
including the FAISS vector index and chunk metadata.

## Run a command-line test
=======
Expected generated files include:

```text
data/processed/pages.json
data/processed/chunks.json
data/processed/faiss.index
data/processed/chunk_metadata.json
```

These generated files are ignored by Git.

## Run a command-line RAG test
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```powershell
python src/rag.py
```

<<<<<<< HEAD
=======
The default test question is:

```text
When is a Privacy Impact Assessment required?
```

>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af
## Run the Streamlit app

```powershell
python -m streamlit run app.py
```

<<<<<<< HEAD
Then open the local Streamlit URL in your browser.

## Link discovery and document expansion

The project includes helper scripts to discover and download linked documents from seed PDFs.

Discover embedded links:
=======
The app provides:

- a question text area
- a top-k retrieval slider
- a safety check section
- retrieved source expanders
- a generated answer section

## Link discovery and corpus expansion

To extract embedded links from PDFs:
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```powershell
python src/discover_links.py
```

<<<<<<< HEAD
Download allowed linked PDFs:
=======
This writes:

```text
data/processed/discovered_links.csv
```

To download linked PDFs from allowlisted domains:
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

```powershell
python src/download_links.py
```

<<<<<<< HEAD
The downloader uses an allowlist approach so that only trusted SA Health or SA Government sources are downloaded.
=======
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
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

After downloading new PDFs, rebuild the index:

```powershell
python src/ingest.py
python src/chunk.py
python src/embed.py
```

## Safety layer

<<<<<<< HEAD
The file `src/safety.py` contains simple rule-based checks to detect questions asking for clinical or medical advice.

If a question appears to ask for diagnosis, treatment, medication, dosage, or emergency advice, the assistant refuses to answer and redirects the user to seek appropriate medical help.

This keeps the project focused on policy and governance rather than clinical decision-making.
=======
The project includes a simple rule-based safety check before retrieval/generation.

Questions containing terms related to diagnosis, symptoms, treatment, medication, dosage, chest pain, emergency, bleeding, infection, pregnancy, self-harm, or similar clinical advice are refused.

Example refused question:

```text
I have chest pain. What medication should I take?
```

The assistant redirects the user back to the project boundary: summarising approved SA Health policy and governance documents.
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af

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

<<<<<<< HEAD
=======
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

>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af
## Key learning outcomes

This project demonstrates:

<<<<<<< HEAD
* Local LLM inference without cloud APIs
* RAG architecture
* PDF ingestion and preprocessing
* Text chunking
* Embedding-based semantic search
* FAISS vector indexing
* Prompt construction with retrieved context
* Streamlit app development
* Basic AI safety boundaries for healthcare-related use cases
* GitHub project structuring for a portfolio

## Limitations

* The quality of answers depends on the quality of extracted PDF text
* The local model may be weaker than larger cloud-hosted models
* The system only answers from indexed documents
* Scanned PDFs may require OCR before ingestion
* The safety layer is rule-based and not a full medical safety classifier
* The project is a prototype and not suitable for production healthcare use

## Future improvements

Possible next steps:

* Add better citation formatting
* Add heading-aware chunking
* Add OCR support for scanned PDFs
* Add automated evaluation using `tests/eval_questions.csv`
* Compare multiple GGUF models
* Improve refusal logic with a classifier
* Add document freshness checks
* Add support for Word and HTML policy documents
* Add a clearer source evidence panel in Streamlit
* Add screenshots or a short demo GIF to the README

## Portfolio summary

Built a local healthcare governance RAG assistant using Python, Streamlit, FAISS, SentenceTransformers, and a quantised GGUF language model through `llama-cpp-python`.

The system ingests SA Health policy documents, retrieves relevant evidence using semantic search, and generates grounded answers while refusing clinical advice questions.
=======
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
>>>>>>> 48cd590568b42decb2a954a1d8a067ec454ff1af
