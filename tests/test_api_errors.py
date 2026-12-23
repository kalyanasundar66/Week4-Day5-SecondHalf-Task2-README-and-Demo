
from fastapi.testclient import TestClient

from app.main import app
from app.api import routes

from app.services.llm_service import LLMServiceError
from app.utils.text_extractor import ResumeReadError


client = TestClient(app)


def test_file_size_exceeded(monkeypatch):
    """Test oversized resume upload."""

    monkeypatch.setattr(
        routes,
        "MAX_FILE_SIZE_MB",
        0
    )

    response = client.post(
        "/analyze",
        files={
            "file": (
                "resume.txt",
                b"Python developer resume",
                "text/plain"
            )
        },
        data={
            "job_description": "Python Developer"
        }
    )

    assert response.status_code == 413


def test_resume_read_error(monkeypatch):
    """Test resume extraction failure."""

    def mock_extraction(filename, content):
        raise ResumeReadError("Unable to read resume")

    monkeypatch.setattr(
        routes,
        "extract_resume_text",
        mock_extraction
    )

    response = client.post(
        "/analyze",
        files={
            "file": (
                "resume.txt",
                b"Sample resume",
                "text/plain"
            )
        },
        data={
            "job_description": "Python Developer"
        }
    )

    assert response.status_code == 422


def test_llm_service_error(monkeypatch):
    """Test Gemini service failure."""

    def mock_analysis(resume_text, job_description):
        raise LLMServiceError("Gemini unavailable")

    monkeypatch.setattr(
        routes,
        "analyze_resume",
        mock_analysis
    )

    response = client.post(
        "/analyze",
        files={
            "file": (
                "resume.txt",
                b"Python developer",
                "text/plain"
            )
        },
        data={
            "job_description": "Python Developer"
        }
    )

    assert response.status_code == 502


def test_unexpected_server_error(monkeypatch):
    """Test unexpected internal server error."""

    def mock_analysis(resume_text, job_description):
        raise RuntimeError("Unexpected test error")

    monkeypatch.setattr(
        routes,
        "analyze_resume",
        mock_analysis
    )

    response = client.post(
        "/analyze",
        files={
            "file": (
                "resume.txt",
                b"Python developer",
                "text/plain"
            )
        },
        data={
            "job_description": "Python Developer"
        }
    )

    assert response.status_code == 500

    assert response.json()["detail"] == (
        "Internal server error during analysis."
    )
