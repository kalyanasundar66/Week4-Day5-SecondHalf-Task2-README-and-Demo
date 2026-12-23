
from fastapi.testclient import TestClient

from app.main import app
from app.api import routes
from app.models.schemas import ResumeData, MatchResult


client = TestClient(app)


def mock_analyze_resume(resume_text, job_description):
    """Return a sample analysis without calling Gemini."""

    return {
        "resume": ResumeData(
            candidate_name="Alex Kumar",
            skills=["Python", "SQL", "Pandas"],
            years_of_experience=1,
            education=["BCA"],
            strengths=["Problem solving"],
            gaps=[]
        ),
        "match": MatchResult(
            score=85,
            matched_skills=["Python", "SQL"],
            missing_skills=["FastAPI"],
            reasoning="Python and SQL are supported by resume evidence."
        ),
        "token_usage": {
            "input_tokens": 100,
            "output_tokens": 50,
            "total_tokens": 150
        },
        "estimated_cost": 0.001,
        "model": "test-model"
    }


def test_health_endpoint():
    """Test API health endpoint."""

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_successful_resume_analysis(monkeypatch):
    """Test successful resume analysis using mocked LLM."""

    monkeypatch.setattr(
        routes,
        "analyze_resume",
        mock_analyze_resume
    )

    response = client.post(
        "/analyze",
        files={
            "file": (
                "resume.txt",
                b"Python developer with SQL skills",
                "text/plain"
            )
        },
        data={
            "job_description": "Python developer with SQL"
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["resume"]["candidate_name"] == "Alex Kumar"
    assert result["match"]["score"] == 85
    assert "Python" in result["resume"]["skills"]


def test_wrong_file_type():
    """Test unsupported file extension."""

    response = client.post(
        "/analyze",
        files={
            "file": (
                "resume.docx",
                b"Sample resume",
                "application/octet-stream"
            )
        },
        data={
            "job_description": "Python Developer"
        }
    )

    assert response.status_code == 415


def test_empty_resume_file():
    """Test empty resume upload."""

    response = client.post(
        "/analyze",
        files={
            "file": (
                "empty.txt",
                b"",
                "text/plain"
            )
        },
        data={
            "job_description": "Python Developer"
        }
    )

    assert response.status_code == 400


def test_empty_job_description():
    """Test empty job description."""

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
            "job_description": ""
        }
    )

    assert response.status_code == 400

    assert response.json()["detail"] == (
        "Job description cannot be empty."
    )
