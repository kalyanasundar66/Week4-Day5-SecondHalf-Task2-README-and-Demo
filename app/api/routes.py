
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException
)

from app.core.config import MAX_FILE_SIZE_MB

from app.models.schemas import AnalyzeResponse

from app.services.analyzer import analyze_resume

from app.utils.text_extractor import (
    extract_resume_text,
    ResumeReadError
)

from app.services.llm_service import LLMServiceError


router = APIRouter()


@router.get("/health")
def health_check():
    """Check whether the API is running."""

    return {
        "status": "healthy",
        "message": "AI Resume Analyzer API is running"
    }


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_endpoint(
    file: UploadFile = File(...),
    job_description: str = Form(default="")
):
    """
    Upload a resume and compare it with a job description.
    """

    # Step 1: Validate file extension
    allowed_extensions = [".pdf", ".txt"]

    filename = file.filename or ""

    if not any(
        filename.lower().endswith(ext)
        for ext in allowed_extensions
    ):
        raise HTTPException(
            status_code=415,
            detail="Only PDF and TXT files are supported."
        )

    # Step 2: Read uploaded file
    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded resume file is empty."
        )

    # Step 3: Validate file size
    max_size = MAX_FILE_SIZE_MB * 1024 * 1024

    if len(content) > max_size:
        raise HTTPException(
            status_code=413,
            detail=f"File size exceeds {MAX_FILE_SIZE_MB} MB."
        )

    # Step 4: Validate job description
    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    try:
        # Step 5: Extract resume text
        resume_text = extract_resume_text(
            filename,
            content
        )

        # Step 6: Analyze resume
        result = analyze_resume(
            resume_text,
            job_description
        )

        return result

    except ResumeReadError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        ) from error

    except LLMServiceError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        ) from error

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Internal server error during analysis."
        ) from error
