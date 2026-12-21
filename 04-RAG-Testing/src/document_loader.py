import fitz
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "documents" / "baggage_policy.pdf"


def load_pdf():

    if not PDF_PATH.exists():
        raise FileNotFoundError(
            f"PDF document not found: {PDF_PATH}"
        )

    pdf = fitz.open(PDF_PATH)

    pages = []

    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text("text").strip()

        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    pdf.close()

    if not pages:
        raise ValueError(
            "No text extracted. The PDF may be scanned and require OCR."
        )

    return pages