from pypdf import PdfReader
from pathlib import Path


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract readable text from a PDF resume.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Resume file not found.")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(str(path))

    extracted_text = []

    for page in reader.pages:
        text = page.extract_text()

        if text:
            extracted_text.append(text)

    return "\n".join(extracted_text).strip()