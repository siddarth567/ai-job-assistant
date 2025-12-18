import pdfplumber
from pathlib import Path

def extract_text_from_resume(file_path: str) -> str:
    text = ""
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError("Resume file not found")

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text.strip()

