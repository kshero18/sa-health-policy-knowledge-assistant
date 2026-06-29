# SA Health Policy Knowledge Assistant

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

## Architecture

```text
SA Health PDF documents
        ↓
PDF text extraction
        ↓
Page-level JSON
        ↓
Text chunking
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

## Data and model files

This repository intentionally does not include:

* Raw PDF documents
* Processed chunks
* FAISS indexes
* Local GGUF model files
* Virtual environment files

These files are excluded using `.gitignore`.

To run the project locally, users need to add their own PDF documents to:

```text
data/raw/
```

and place a compatible GGUF model at:

```text
models/model.gguf
```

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

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Add documents

Place SA Health PDF documents into:

```text
data/raw/
```

The file `data/source_manifest.csv` can be used to track the document corpus, including document title, type, local path, source URL, parent document, and notes.

## Add local model

Download a compatible GGUF chat/instruction model and save it as:

```text
models/model.gguf
```

Small local models suitable for experimentation include:

* TinyLlama 1.1B Chat GGUF
* Llama 3.2 1B Instruct GGUF
* Qwen2.5 1.5B Instruct GGUF
* Qwen2.5 3B Instruct GGUF

## Build the RAG index

After adding PDFs to `data/raw/`, run:

```powershell
python src/ingest.py
python src/chunk.py
python src/embed.py
```

This creates processed files inside:

```text
data/processed/
```

including the FAISS vector index and chunk metadata.

## Run a command-line test

```powershell
python src/rag.py
```

## Run the Streamlit app

```powershell
python -m streamlit run app.py
```

Then open the local Streamlit URL in your browser.

## Link discovery and document expansion

The project includes helper scripts to discover and download linked documents from seed PDFs.

Discover embedded links:

```powershell
python src/discover_links.py
```

Download allowed linked PDFs:

```powershell
python src/download_links.py
```

The downloader uses an allowlist approach so that only trusted SA Health or SA Government sources are downloaded.

After downloading new PDFs, rebuild the index:

```powershell
python src/ingest.py
python src/chunk.py
python src/embed.py
```

## Safety layer

The file `src/safety.py` contains simple rule-based checks to detect questions asking for clinical or medical advice.

If a question appears to ask for diagnosis, treatment, medication, dosage, or emergency advice, the assistant refuses to answer and redirects the user to seek appropriate medical help.

This keeps the project focused on policy and governance rather than clinical decision-making.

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

## Key learning outcomes

This project demonstrates:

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
