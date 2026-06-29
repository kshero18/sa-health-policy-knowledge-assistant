from pathlib import Path
from pypdf import PdfReader
import csv


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "discovered_links.csv"


def extract_links_from_pdf(pdf_path: Path) -> list[dict]:
    reader = PdfReader(str(pdf_path))
    links = []

    for page_number, page in enumerate(reader.pages, start=1):
        annotations = page.get("/Annots")

        if not annotations:
            continue

        for annotation in annotations:
            obj = annotation.get_object()
            action = obj.get("/A")

            if action and action.get("/URI"):
                links.append({
                    "source_pdf": pdf_path.name,
                    "page": page_number,
                    "url": str(action.get("/URI")),
                })

    return links


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    all_links = []

    for pdf_path in RAW_DIR.glob("*.pdf"):
        print(f"Checking: {pdf_path.name}")
        links = extract_links_from_pdf(pdf_path)
        all_links.extend(links)

    if not all_links:
        print("No clickable links found inside the PDFs.")
        return

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["source_pdf", "page", "url"]
        )
        writer.writeheader()
        writer.writerows(all_links)

    print(f"\nFound {len(all_links)} links")
    print(f"Saved links to: {OUTPUT_FILE}")

    print("\nFirst few links:")
    for link in all_links[:10]:
        print(f"- {link['source_pdf']} | page {link['page']} | {link['url']}")


if __name__ == "__main__":
    main()