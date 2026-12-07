from pathlib import Path
import json
from functools import lru_cache

import faiss
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parent.parent

INDEX_FILE = BASE_DIR / "data" / "processed" / "faiss.index"
METADATA_FILE = BASE_DIR / "data" / "processed" / "chunk_metadata.json"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_index():
    if not INDEX_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {INDEX_FILE}. Run src/embed.py first."
        )

    return faiss.read_index(str(INDEX_FILE))


@lru_cache(maxsize=1)
def load_chunks():
    if not METADATA_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {METADATA_FILE}. Run src/embed.py first."
        )

    with open(METADATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


@lru_cache(maxsize=1)
def load_embedding_model():
    return SentenceTransformer(EMBEDDING_MODEL_NAME)


def retrieve(query: str, top_k: int = 5) -> list[dict]:
    index = load_index()
    chunks = load_chunks()
    if index.ntotal != len(chunks):
        raise ValueError("The FAISS index and chunk metadata do not match. Rebuild the index.")
    if not chunks:
        return []
    model = load_embedding_model()

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True,
        convert_to_numpy=True,
    ).astype("float32")

    scores, ids = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], ids[0]):
        if idx == -1:
            continue

        chunk = chunks[idx]

        results.append({
            "score": float(score),
            "source": chunk["source"],
            "page": chunk["page"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
        })

    return results


def main():
    query = "When is a Privacy Impact Assessment required?"

    print(f"Query: {query}\n")

    results = retrieve(query, top_k=5)

    for i, result in enumerate(results, start=1):
        print("=" * 80)
        print(f"Result {i}")
        print(f"Score: {result['score']:.4f}")
        print(f"Source: {result['source']}")
        print(f"Page: {result['page']}")
        print()
        print(result["text"][:1000])
        print()


if __name__ == "__main__":
    main()
