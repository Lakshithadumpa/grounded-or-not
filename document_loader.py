
from pathlib import Path
from pypdf import PdfReader


def load_reference(file_path):
    """
    Load reference text from a PDF or TXT file.
    """

    path = Path(file_path)

    # Check file format FIRST
    extension = path.suffix.lower()

    if extension not in [".txt", ".pdf"]:
        raise ValueError(
            "Unsupported file format. Use PDF or TXT."
        )

    # Then check whether file exists
    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    # Read TXT file
    if extension == ".txt":
        text = path.read_text(encoding="utf-8")

    # Read PDF file
    else:
        reader = PdfReader(str(path))

        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    # Check whether document contains text
    if not text.strip():
        raise ValueError(
            "The document contains no extractable text."
        )

    return text
