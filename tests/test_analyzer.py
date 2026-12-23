
from unittest.mock import patch

from app.services.analyzer import analyze_resume
from app.models.schemas import ResumeData, MatchResult


def test_analyze_resume_success():
    """Test successful resume analysis with mocked services."""

    resume_data = ResumeData(
        candidate_name="Alex Kumar",
        skills=["Python", "SQL"],
        years_of_experience=1,
        education=["BCA"],
        strengths=["Problem solving"],
        gaps=[]
    )

    match_result = MatchResult(
        score=85,
        matched_skills=["Python", "SQL"],
        missing_skills=["FastAPI"],
        reasoning="Python and SQL match the job requirements."
    )

    extraction_usage = {
        "input_tokens": 100,
        "output_tokens": 50
    }

    matching_usage = {
        "input_tokens": 200,
        "output_tokens": 100
    }

    # Mock resume extraction
    with patch(
        "app.services.analyzer.extract_resume_information",
        return_value=(resume_data, extraction_usage)
    ) as mock_extract:

        # Mock job matching
        with patch(
            "app.services.analyzer.match_resume_with_job",
            return_value=(match_result, matching_usage)
        ) as mock_match:

            result = analyze_resume(
                "Python developer with SQL skills",
                "Python Developer"
            )

    # Verify extraction and matching calls
    mock_extract.assert_called_once()
    mock_match.assert_called_once()

    # Verify candidate information
    assert result["resume"].candidate_name == "Alex Kumar"

    # Verify matching score
    assert result["match"].score == 85

    # Verify token calculation
    assert result["token_usage"]["input_tokens"] == 300

    assert result["token_usage"]["output_tokens"] == 150

    assert result["token_usage"]["total_tokens"] == 450

    # Verify estimated cost is calculated
    assert result["estimated_cost"] >= 0

    # Verify model information
    assert result["model"] == "gemini-3.5-flash-lite"
