
import json

from google import genai
from google.genai import types

from app.core.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    MAX_RETRIES
)

from app.models.schemas import ResumeData, MatchResult


class LLMServiceError(Exception):
    """Raised when the LLM service fails."""
    pass


def get_gemini_client():
    """Create Gemini API client."""

    if not GEMINI_API_KEY:
        raise LLMServiceError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    return genai.Client(api_key=GEMINI_API_KEY)


def generate_structured_output(prompt, response_model):
    """
    Generate structured JSON using Gemini.

    Validate the response and retry when validation fails.
    """

    client = get_gemini_client()

    total_input_tokens = 0
    total_output_tokens = 0
    last_error = None

    for attempt in range(1, MAX_RETRIES + 1):

        current_prompt = prompt

        if last_error:
            current_prompt += (
                "\n\nYour previous response was invalid."
                "\nFix this error: "
                + str(last_error)
                + "\nReturn valid JSON only."
            )

        try:
            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=current_prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0
                )
            )

            usage = response.usage_metadata

            if usage:
                total_input_tokens += (
                    usage.prompt_token_count or 0
                )

                total_output_tokens += (
                    usage.candidates_token_count or 0
                )

            if not response.text:
                raise ValueError("Empty response from Gemini.")

            # Validate JSON using Pydantic
            result = response_model.model_validate_json(
                response.text
            )

            token_usage = {
                "input_tokens": total_input_tokens,
                "output_tokens": total_output_tokens
            }

            return result, token_usage

        except Exception as error:

            last_error = error

            print(
                f"Attempt {attempt}/{MAX_RETRIES} failed: "
                f"{error}"
            )

    raise LLMServiceError(
        f"Unable to generate valid output after "
        f"{MAX_RETRIES} attempts: {last_error}"
    )


def extract_resume_information(resume_text):
    """Extract structured information from a resume."""

    prompt = f"""
You are an expert resume information extraction assistant.

TASK:
Extract information from the provided resume.

RULES:
1. Never invent information.
2. Extract only facts supported by the resume.
3. Use null for missing candidate name.
4. Use null for unknown experience.
5. Return empty arrays when information is missing.
6. Skills must contain only explicitly mentioned skills.
7. Return valid JSON only.

REQUIRED FIELDS:
- candidate_name
- skills
- years_of_experience
- education
- strengths
- gaps

RESUME:
{resume_text}
"""

    return generate_structured_output(
        prompt,
        ResumeData
    )


def match_resume_with_job(resume_data, job_description):
    """Compare extracted resume information with a job."""

    prompt = f"""
You are a fair and objective resume matching assistant.

TASK:
Compare the candidate's resume with the job description.

RULES:
1. Score must be between 0 and 100.
2. Identify matched skills.
3. Identify missing skills.
4. Explain the score using job-related evidence.
5. Do not consider protected characteristics.
6. Do not invent candidate experience.
7. Do not make hiring decisions.
8. Return valid JSON only.

RESUME:
{resume_data.model_dump_json(exclude={"candidate_name"})}

JOB DESCRIPTION:
{job_description}

REQUIRED JSON FIELDS:
- score
- matched_skills
- missing_skills
- reasoning
"""

    return generate_structured_output(
        prompt,
        MatchResult
    )
