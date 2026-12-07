from pathlib import Path
import json

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parent.parent

CHUNKS_FILE = BASE_DIR / "data" / "processed" / "chunks.json"
INDEX_FILE = BASE_DIR / "data" / "processed" / "faiss.index"
METADATA_FILE = BASE_DIR / "data" / "processed" / "chunk_metadata.json"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def main():
    if not CHUNKS_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {CHUNKS_FILE}. Run src/chunk.py first."
        )

    print("Loading chunks...")

    with open(CHUNKS_FILE, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    texts = [chunk["text"] for chunk in chunks]
    if not texts:
        raise ValueError("No text chunks found. Add policy PDFs and rerun ingestion and chunking.")

    print(f"Loaded {len(texts)} chunks")

    print(f"Loading embedding model: {EMBEDDING_MODEL_NAME}")
    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    print("Creating embeddings...")
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=True,
    )

    embeddings = embeddings.astype("float32")

    print(f"Embedding shape: {embeddings.shape}")

    dimension = embeddings.shape[1]

    # Because embeddings are normalised, inner product works like cosine similarity.
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    print(f"FAISS index contains {index.ntotal} vectors")

    faiss.write_index(index, str(INDEX_FILE))

    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    print(f"Saved FAISS index to: {INDEX_FILE}")
    print(f"Saved chunk metadata to: {METADATA_FILE}")


if __name__ == "__main__":
    main()
