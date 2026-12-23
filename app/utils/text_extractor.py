
from pathlib import Path

import pymupdf as fitz


class ResumeReadError(Exception):
    """Raised when resume text cannot be extracted."""
    pass


def extract_resume_text(filename: str, content: bytes) -> str:
    """
    Extract text from PDF or TXT resume files.

    Args:
        filename: Uploaded resume filename.
        content: Uploaded file content.

    Returns:
        Extracted and cleaned resume text.
    """

    file_extension = Path(filename).suffix.lower()

    # Extract text from TXT files
    if file_extension == ".txt":

        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ResumeReadError(
                "Unable to read TXT file. Invalid text encoding."
            ) from error

    # Extract text from PDF files
    elif file_extension == ".pdf":

        try:
            with fitz.open(
                stream=content,
                filetype="pdf"
            ) as pdf:

                text = "\n".join(
                    page.get_text("text")
                    for page in pdf
                )

        except Exception as error:
            raise ResumeReadError(
                "Unable to read PDF. File may be corrupt."
            ) from error

        if not text.strip():
            raise ResumeReadError(
                "No text found in PDF. Scanned PDF requires OCR."
            )

    else:
        raise ResumeReadError(
            "Unsupported file type. Upload PDF or TXT."
        )

    # Clean extracted text
    cleaned_lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    cleaned_text = "\n".join(cleaned_lines)

    if not cleaned_text:
        raise ResumeReadError(
            "Resume file is empty."
        )

    return cleaned_text
