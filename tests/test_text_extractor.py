
import pymupdf as fitz
import pytest

from app.utils.text_extractor import (
    extract_resume_text,
    ResumeReadError
)


def test_extract_valid_txt():
    """Test extracting text from a TXT resume."""

    content = b"Python Developer with SQL experience"

    result = extract_resume_text(
        "resume.txt",
        content
    )

    assert "Python Developer" in result
    assert "SQL" in result


def test_extract_valid_pdf():
    """Test extracting text from a valid PDF."""

    document = fitz.open()

    page = document.new_page()

    page.insert_text(
        (50, 50),
        "Alex Kumar Python Developer"
    )

    pdf_bytes = document.tobytes()

    document.close()

    result = extract_resume_text(
        "resume.pdf",
        pdf_bytes
    )

    assert "Alex Kumar" in result
    assert "Python Developer" in result


def test_extract_empty_txt():
    """Test empty TXT file handling."""

    with pytest.raises(ResumeReadError):
        extract_resume_text(
            "empty.txt",
            b""
        )


def test_extract_corrupt_pdf():
    """Test corrupt PDF handling."""

    with pytest.raises(ResumeReadError):
        extract_resume_text(
            "corrupt.pdf",
            b"This is not a valid PDF"
        )


def test_extract_scanned_pdf():
    """Test PDF without extractable text."""

    document = fitz.open()

    document.new_page()

    pdf_bytes = document.tobytes()

    document.close()

    with pytest.raises(ResumeReadError):
        extract_resume_text(
            "scanned.pdf",
            pdf_bytes
        )
