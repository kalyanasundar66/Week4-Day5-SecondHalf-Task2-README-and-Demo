
from unittest.mock import MagicMock, patch

from app.services.llm_service import (
    generate_structured_output
)

from app.models.schemas import ResumeData


def test_invalid_json_then_success():

    # First response contains invalid JSON
    invalid_response = MagicMock()
    invalid_response.text = "{invalid json"

    invalid_response.usage_metadata = MagicMock(
        prompt_token_count=50,
        candidates_token_count=20
    )

    # Second response contains valid JSON
    valid_response = MagicMock()

    valid_response.text = """
    {
        "candidate_name": "Alex Kumar",
        "skills": ["Python", "SQL"],
        "years_of_experience": 1,
        "education": ["BCA"],
        "strengths": [],
        "gaps": []
    }
    """

    valid_response.usage_metadata = MagicMock(
        prompt_token_count=60,
        candidates_token_count=30
    )

    # Mock Gemini client
    mock_client = MagicMock()

    mock_client.models.generate_content.side_effect = [
        invalid_response,
        valid_response
    ]

    with patch(
        "app.services.llm_service.get_gemini_client",
        return_value=mock_client
    ):

        result, usage = generate_structured_output(
            "Extract resume information",
            ResumeData
        )

    # Verify successful retry
    assert isinstance(result, ResumeData)

    assert result.candidate_name == "Alex Kumar"

    assert result.skills == ["Python", "SQL"]

    assert mock_client.models.generate_content.call_count == 2

    assert usage["input_tokens"] == 110

    assert usage["output_tokens"] == 50

    print("Invalid JSON retry test passed!")
