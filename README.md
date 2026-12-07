# SA Health Policy Knowledge Assistant

A local retrieval-augmented generation (RAG) prototype for finding information in public SA Health privacy and governance documents. Ask a question, review numbered PDF excerpts and open the cited page in the source document. **Excerpts only** runs the same search without loading a language model.

![Earlier Streamlit prototype showing a policy question and source excerpts](docs/demo.png)

## How it works

1. Extract text from public PDFs and retain the source file and PDF page.
2. Chunk the text and index it with SentenceTransformers and FAISS.
3. Retrieve passages by cosine similarity and filter out scores below 0.30.
4. Give the remaining excerpts to a local GGUF model. The answer is displayed when the model provides source IDs from those excerpts. The app also supports searching the excerpts directly.

The similarity cutoff is a heuristic. Citation checks verify that referenced IDs exist in the provided excerpts. Review the cited text to judge whether it supports each claim. The clinical filter uses simple keywords and can miss or overmatch some questions. This independent project is for policy lookup.

## Run locally

1. Install the dependencies with `python -m pip install -r requirements.txt` in a virtual environment.
2. Place public policy PDFs in `data/raw/`. The [document manifest](data/source_manifest.csv) tracks the intended collection. Run the following from the repository root.

   ```sh
   python src/ingest.py
   python src/chunk.py
   python src/embed.py
   python -m streamlit run app.py
   ```

3. For generated answers, install `llama-cpp-python` using `python -m pip install llama-cpp-python` and place a compatible ChatML-format GGUF instruction model at `models/model.gguf`. **Excerpts only** searches the index without this package or model.

The initial embedding model download requires an internet connection unless the model is already cached. This project uses `sentence-transformers/all-MiniLM-L6-v2` for indexing and search. The PDF corpus, local FAISS index and language model are prepared locally.

The CLI uses the same response checks.

```sh
python src/rag.py "When is a Privacy Impact Assessment required?"
```

The document discovery scripts `src/discover_links.py` and `src/download_links.py` can collect candidate PDFs from linked SA Health and government pages. Review the collection and rebuild the index before using newly added documents.

## Verify behaviour

Run `python -m unittest discover -s tests` to check low-score abstention, clinical refusal, excerpts-only mode and citation handling using fixture passages. [Evaluation questions](tests/eval_questions.csv) provides cases to review against a real indexed corpus. A citation to a suitable excerpt and a justified answer are separate checks.
