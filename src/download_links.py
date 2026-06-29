from pathlib import Path
from urllib.parse import urlparse, unquote
import csv
import re

import requests


BASE_DIR = Path(__file__).resolve().parent.parent

LINKS_FILE = BASE_DIR / "data" / "processed" / "discovered_links.csv"
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_FILE = BASE_DIR / "data" / "processed" / "download_report.csv"


ALLOWED_DOMAINS = [
    "sahealth.sa.gov.au",
    "health.sa.gov.au",
    "sa.gov.au",
    "legislation.sa.gov.au",
]


def is_allowed_domain(url: str) -> bool:
    domain = urlparse(url).netloc.lower()
    return any(allowed in domain for allowed in ALLOWED_DOMAINS)


def make_safe_filename(url: str, index: int) -> str:
    path = unquote(urlparse(url).path)
    filename = Path(path).name

    if not filename or "." not in filename:
        filename = f"linked_document_{index:03d}.pdf"

    filename = re.sub(r"[^a-zA-Z0-9._-]+", "_", filename)

    if not filename.lower().endswith(".pdf"):
        filename = f"{Path(filename).stem}.pdf"

    return filename


def download_pdf(url: str, output_path: Path) -> tuple[bool, str]:
    headers = {
        "User-Agent": "Mozilla/5.0 SA-Health-RAG-Student-Project"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=30,
            allow_redirects=True,
        )

        content_type = response.headers.get("Content-Type", "").lower()

        if response.status_code != 200:
            return False, f"HTTP {response.status_code}"

        if "pdf" not in content_type and not url.lower().endswith(".pdf"):
            return False, f"Skipped non-PDF content: {content_type}"

        output_path.write_bytes(response.content)

        if output_path.stat().st_size < 1000:
            output_path.unlink(missing_ok=True)
            return False, "Downloaded file was too small; likely not a valid PDF"

        return True, "downloaded"

    except Exception as e:
        return False, str(e)


def main():
    if not LINKS_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {LINKS_FILE}. Run src/discover_links.py first."
        )

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    with open(LINKS_FILE, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    report_rows = []
    seen_urls = set()

    for index, row in enumerate(rows, start=1):
        url = row["url"].strip()

        if not url or url in seen_urls:
            continue

        seen_urls.add(url)

        if not url.lower().startswith(("http://", "https://")):
            status = "skipped"
            message = "Not an HTTP/HTTPS URL"
            output_file = ""
        elif not is_allowed_domain(url):
            status = "skipped"
            message = "Domain not in allowed SA Health / SA Government list"
            output_file = ""
        else:
            filename = make_safe_filename(url, index)
            output_path = RAW_DIR / filename

            if output_path.exists():
                status = "exists"
                message = "File already exists"
                output_file = str(output_path.relative_to(BASE_DIR))
            else:
                success, message = download_pdf(url, output_path)
                status = "downloaded" if success else "failed"
                output_file = str(output_path.relative_to(BASE_DIR)) if success else ""

        report_rows.append({
            "source_pdf": row.get("source_pdf", ""),
            "page": row.get("page", ""),
            "url": url,
            "status": status,
            "message": message,
            "output_file": output_file,
        })

        print(f"{status.upper()}: {url}")
        print(f"  {message}")

    with open(REPORT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "source_pdf",
                "page",
                "url",
                "status",
                "message",
                "output_file",
            ],
        )
        writer.writeheader()
        writer.writerows(report_rows)

    print(f"\nSaved download report to: {REPORT_FILE}")
    print(f"PDFs are in: {RAW_DIR}")


if __name__ == "__main__":
    main()