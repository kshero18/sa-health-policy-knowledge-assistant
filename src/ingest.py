from pathlib import Path
import json
from pypdf import PdfReader


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "pages.json"


def extract_pdf_pages(pdf_path: Path) -> list[dict]:
    reader = PdfReader(str(pdf_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        pages.append({
            "source": pdf_path.name,
            "page": page_number,
            "text": text.strip()
        })

    return pages


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    pdf_files = list(RAW_DIR.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in {RAW_DIR}")
        print("Put one or more SA Health PDFs into data/raw/ first.")
        return

    all_pages = []

    for pdf_path in pdf_files:
        print(f"Reading: {pdf_path.name}")
        pages = extract_pdf_pages(pdf_path)
        all_pages.extend(pages)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_pages, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(all_pages)} pages to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()