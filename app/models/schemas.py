
from typing import Optional

from pydantic import BaseModel, Field


class ResumeData(BaseModel):
    """Structured information extracted from a resume."""

    candidate_name: Optional[str] = None

    skills: list[str] = Field(default_factory=list)

    years_of_experience: Optional[float] = Field(
        default=None,
        ge=0,
        le=50
    )

    education: list[str] = Field(default_factory=list)

    strengths: list[str] = Field(default_factory=list)

    gaps: list[str] = Field(default_factory=list)


class MatchResult(BaseModel):
    """Resume matching result for a job description."""

    score: int = Field(ge=0, le=100)

    matched_skills: list[str] = Field(default_factory=list)

    missing_skills: list[str] = Field(default_factory=list)

    reasoning: str


class AnalyzeResponse(BaseModel):
    """Final API response."""

    resume: ResumeData

    match: MatchResult

    token_usage: dict[str, int]

    estimated_cost: float

    model: str
