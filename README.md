# SA Health Policy Knowledge Assistant

A local Retrieval-Augmented Generation (RAG) assistant for answering privacy, policy, and governance questions using a locally indexed collection of SA Health public documents.

The project combines PDF ingestion, semantic search, a local language model, and a Streamlit interface to explore how policy information can be made easier to find while keeping the supporting source material visible to the user.

> **Note:** This is a learning and portfolio project. It is not a medical diagnosis, treatment, triage, or emergency advice system.

## Demo

![SA Health Policy Knowledge Assistant](docs/demo.png)

## Why I Built This

Healthcare organisations have large collections of policies, guidelines, and governance documents. Finding specific information can mean manually searching through multiple PDFs, while general-purpose language models can produce answers that are not supported by the relevant policy documents.

I built this project to explore a different approach: retrieve relevant information from a trusted local document collection first, and then provide that context to a local language model to generate an answer.

The project also gave me an opportunity to explore local LLM inference, RAG architecture, document processing, vector search, and basic safety boundaries for a healthcare-related use case.

## What It Does

The application can:

* Read SA Health PDF documents from a local document collection
* Extract text while preserving page-level information
* Split document text into overlapping chunks
* Convert chunks into embeddings using SentenceTransformers
* Store and search embeddings using FAISS
* Retrieve relevant document sections for a user's question
* Pass retrieved context to a local GGUF language model
* Display the generated response alongside supporting source information
* Show document names, page numbers, retrieved excerpts, and similarity scores
* Refuse questions requesting clinical or medical advice
* Discover embedded links within seed policy documents
* Download linked PDFs from allowlisted SA Health and SA Government domains

## Example Questions

The assistant is designed for questions such as:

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

A question such as:

```text
I have chest pain. What medication should I take?
```

is outside the scope of the project and should be refused by the safety layer.

## Architecture

```text
SA Health PDF Documents
          |
          v
    PDF Extraction
          |
          v
    Page-Level Text
          |
          v
   Overlapping Chunks
          |
          v
SentenceTransformer Embeddings
          |
          v
    FAISS Vector Index
          |
          |
User Question
     |
     v
Query Embedding
     |
     v
Top-k Retrieval
     |
     v
Retrieved Document Context
     |
     v
Prompt Construction
     |
     v
Local GGUF Language Model
     |
     v
Answer + Source Evidence
     |
     v
Streamlit Interface
```

## Tech Stack

* **Python** — application and data-processing logic
* **Streamlit** — browser interface
* **pypdf** — PDF text extraction
* **SentenceTransformers** — text embeddings
* **FAISS** — local vector search
* **llama-cpp-python** — local LLM inference
* **GGUF** — quantised local language model format
* **Git & GitHub** — version control and project management

## Repository Structure

```text
sa-health-policy-knowledge-assistant/
│
├── app.py
├── README.md
├── requirements.txt
│
├── docs/
│   └── app-demo.png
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

## Core Components

| File                       | Purpose                                                         |
| -------------------------- | --------------------------------------------------------------- |
| `app.py`                   | Streamlit user interface                                        |
| `src/ingest.py`            | Extracts page-level text from PDF documents                     |
| `src/chunk.py`             | Splits extracted text into overlapping chunks                   |
| `src/embed.py`             | Creates embeddings and builds the FAISS index                   |
| `src/retrieve.py`          | Retrieves relevant chunks for a question                        |
| `src/llm.py`               | Loads the local GGUF model and generates responses              |
| `src/rag.py`               | Connects retrieval, prompt construction, safety, and generation |
| `src/safety.py`            | Applies basic rules for refusing clinical advice questions      |
| `src/discover_links.py`    | Extracts embedded links from seed documents                     |
| `src/download_links.py`    | Downloads documents from allowlisted domains                    |
| `src/test_llm.py`          | Checks that the local model can be loaded and queried           |
| `data/source_manifest.csv` | Tracks the intended policy document collection                  |

## Document Collection

The document collection is tracked using:

```text
data/source_manifest.csv
```

The corpus includes the SA Health Privacy Policy and related policy and guideline documents covering areas such as:

* Privacy
* Privacy Impact Assessments
* Consent
* Information security
* Freedom of Information
* Personal information data breaches
* Protective security
* Workplace surveillance
* Patient incident management and open disclosure

Raw PDF documents are not committed to this repository.

Documents used locally should be placed in:

```text
data/raw/
```

## Local Models

### Embedding Model

The project uses:

```text
sentence-transformers/all-MiniLM-L6-v2
```

Document chunks and user questions are converted into vector representations so that semantically related content can be retrieved using FAISS.

### Language Model

A compatible quantised GGUF instruction/chat model should be placed at:

```text
models/model.gguf
```

The language model is loaded locally through `llama-cpp-python`.

The GGUF model itself is not committed to the repository because of its file size.

Small models suitable for experimentation include:

* TinyLlama 1.1B Chat
* Llama 3.2 1B Instruct
* Qwen2.5 1.5B Instruct
* Qwen2.5 3B Instruct

## Setup

### 1. Clone the Repository

```powershell
git clone https://github.com/kshero18/sa-health-policy-knowledge-assistant.git
cd sa-health-policy-knowledge-assistant
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Add a Local Model

Place a compatible GGUF model at:

```text
models/model.gguf
```

You can check that the model loads successfully with:

```powershell
python src/test_llm.py
```

### 5. Add Policy Documents

Place the PDF documents you want to index in:

```text
data/raw/
```

### 6. Build the RAG Index

Run:

```powershell
python src/ingest.py
python src/chunk.py
python src/embed.py
```

This generates the processed data and vector index inside:

```text
data/processed/
```

Generated files include:

```text
pages.json
chunks.json
faiss.index
chunk_metadata.json
```

These files are generated locally and are not committed to Git.

### 7. Test the RAG Pipeline

Run:

```powershell
python src/rag.py
```

### 8. Run the Application

Start the Streamlit interface with:

```powershell
python -m streamlit run app.py
```

Then open the local Streamlit address displayed in the terminal.

## Streamlit Interface

The interface provides:

* A question input area
* A top-k retrieval control
* Safety-check information
* Retrieved source sections
* Document and page information
* Similarity scores
* A generated response based on the retrieved context

## Document Discovery

The project also explores expanding the local policy collection from links embedded within existing documents.

To discover embedded links:

```powershell
python src/discover_links.py
```

Discovered links are written to:

```text
data/processed/discovered_links.csv
```

Linked PDFs can then be downloaded using:

```powershell
python src/download_links.py
```

Downloads are restricted to configured SA Health and SA Government domains:

```text
sahealth.sa.gov.au
health.sa.gov.au
sa.gov.au
legislation.sa.gov.au
```

A download report is written to:

```text
data/processed/download_report.csv
```

After adding new documents, the ingestion, chunking, and embedding steps need to be run again to rebuild the index.

## Safety Boundary

This project is intended for **policy and governance information only**.

A basic rule-based safety layer runs before retrieval and generation. It attempts to identify questions requesting areas such as:

* Diagnosis
* Treatment
* Medication
* Dosage
* Emergency advice
* Patient-specific clinical decisions

Questions identified as clinical advice requests are refused rather than passed to the RAG pipeline.

This is a basic rule-based safeguard and **not a clinical safety classifier**.

The application should not be used for real patient care or clinical decision-making.

## Data and Files Excluded From Git

The repository intentionally excludes local and generated artifacts such as:

```text
.venv/
models/model.gguf
data/raw/
data/processed/
Python cache files
```

This keeps the repository lightweight and avoids committing large models, generated indexes, or local copies of policy documents.

## Evaluation

The repository contains:

```text
tests/eval_questions.csv
```

This is currently intended as the starting point for evaluating expected system behaviour.

Future evaluation can test areas such as:

* Whether the correct document is retrieved
* Whether relevant context appears in the top-k results
* Whether policy questions are answered from retrieved evidence
* Whether clinical questions are refused
* How different local models affect response quality

## Limitations

This is an experimental portfolio project rather than a production healthcare system.

Current limitations include:

* Answer quality depends on the quality of extracted PDF text.
* Scanned PDFs may require OCR before they can be indexed correctly.
* Small local models may produce weaker responses than larger hosted models.
* Retrieval is limited to documents that have been indexed locally.
* Retrieved context does not guarantee that the generated response is factually correct.
* The safety layer uses simple rules rather than a dedicated safety model.
* Document freshness and versioning are not automatically validated.
* The application has not been designed or validated for clinical use.

## What I Learned

Building this project gave me practical experience with:

* Designing an end-to-end RAG pipeline
* Processing and structuring PDF documents
* Preserving document and page metadata
* Text chunking
* Embedding-based semantic search
* FAISS vector indexing
* Top-k retrieval
* Prompt construction using retrieved context
* Running quantised language models locally
* Connecting backend functionality to a Streamlit interface
* Thinking about source transparency in AI applications
* Defining safety boundaries for a healthcare-related use case
* Structuring a Python project for GitHub

## Future Improvements

Some areas I would like to explore next are:

* Add heading-aware document chunking
* Improve citation formatting in generated responses
* Build automated retrieval and response evaluation
* Add OCR support for scanned documents
* Improve the source evidence display
* Add document freshness and version checks
* Support additional document formats such as Word and HTML
* Compare retrieval and response quality across different local models
* Improve the safety layer beyond keyword and rule-based detection
* Add a screenshot or short demonstration of the application
