from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    reader = PdfReader(str(file_path))

    extracted_text = ""
    pages = []

    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):

        page_text = page.extract_text() or ""

        pages.append({
            "filename": file_path.name,
            "page_number": page_number,
            "text": page_text
        })

        extracted_text += f"\n{page_text}"

    return {
        "filename": file_path.name,
        "total_pages": len(reader.pages),
        "text": extracted_text.strip(),
        "pages": pages
    }