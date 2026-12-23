
from app.services.llm_service import (
    extract_resume_information,
    match_resume_with_job
)

from app.core.config import (
    GEMINI_MODEL,
    COST_PER_MILLION_INPUT_TOKENS,
    COST_PER_MILLION_OUTPUT_TOKENS
)


def analyze_resume(resume_text: str, job_description: str):
    """
    Analyze a resume and compare it with a job description.

    Args:
        resume_text: Extracted resume text.
        job_description: Target job description.

    Returns:
        Complete resume analysis result.
    """

    # Step 1: Extract resume information
    resume_data, extraction_usage = (
        extract_resume_information(resume_text)
    )

    # Step 2: Match resume with job description
    match_result, matching_usage = (
        match_resume_with_job(
            resume_data,
            job_description
        )
    )

    # Step 3: Calculate total token usage
    total_input_tokens = (
        extraction_usage["input_tokens"]
        + matching_usage["input_tokens"]
    )

    total_output_tokens = (
        extraction_usage["output_tokens"]
        + matching_usage["output_tokens"]
    )

    token_usage = {
        "input_tokens": total_input_tokens,
        "output_tokens": total_output_tokens,
        "total_tokens": (
            total_input_tokens + total_output_tokens
        )
    }

    # Step 4: Calculate estimated API cost
    input_cost = (
        total_input_tokens
        * COST_PER_MILLION_INPUT_TOKENS
    ) / 1_000_000

    output_cost = (
        total_output_tokens
        * COST_PER_MILLION_OUTPUT_TOKENS
    ) / 1_000_000

    estimated_cost = input_cost + output_cost

    # Step 5: Prepare final analysis
    result = {
        "resume": resume_data,
        "match": match_result,
        "token_usage": token_usage,
        "estimated_cost": round(estimated_cost, 8),
        "model": GEMINI_MODEL
    }

    return result
