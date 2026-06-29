from pathlib import Path
import json


BASE_DIR = Path(__file__).resolve().parent.parent
PAGES_FILE = BASE_DIR / "data" / "processed" / "pages.json"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "chunks.json"


def split_text_into_chunks(text: str, chunk_size: int = 500, overlap: int = 80) -> list[str]:
    words = text.split()

    if not words:
        return []

    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]
        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

        start = end - overlap

        if start < 0:
            start = 0

        if start >= len(words):
            break

    return chunks


def main():
    if not PAGES_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {PAGES_FILE}. Run src/ingest.py first."
        )

    with open(PAGES_FILE, "r", encoding="utf-8") as f:
        pages = json.load(f)

    all_chunks = []

    for page in pages:
        source = page["source"]
        page_number = page["page"]
        text = page["text"]

        chunks = split_text_into_chunks(text)

        for chunk_index, chunk_text in enumerate(chunks, start=1):
            all_chunks.append({
                "chunk_id": f"{source}_p{page_number}_c{chunk_index}",
                "source": source,
                "page": page_number,
                "chunk_index": chunk_index,
                "text": chunk_text
            })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, indent=2, ensure_ascii=False)

    print(f"Loaded {len(pages)} pages")
    print(f"Created {len(all_chunks)} chunks")
    print(f"Saved chunks to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()