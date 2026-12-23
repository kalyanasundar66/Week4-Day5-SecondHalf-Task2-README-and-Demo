# AI Resume Analyzer

An AI-powered Resume Analyzer API built with **Python, FastAPI, Pydantic, and Google Gemini**. The application accepts PDF and TXT resumes, extracts structured candidate information, and compares candidate skills with a supplied job description.

The API returns candidate details, extracted skills, a job-match score, matched and missing skills, reasoning, token usage, and estimated API cost.

> **Important:** This is an educational decision-support prototype, not an automated hiring system. AI-generated results may be inaccurate or biased. A human must review all results before any recruitment decision.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Objectives](#2-project-objectives)
3. [Features](#3-features)
4. [Demo Video Overview](#4-demo-video-overview)
5. [Application Workflow](#5-application-workflow)
6. [Project Architecture](#6-project-architecture)
7. [Project Structure](#7-project-structure)
8. [Technology Stack](#8-technology-stack)
9. [Requirements](#9-requirements)
10. [Installation and Setup](#10-installation-and-setup)
11. [Environment Configuration](#11-environment-configuration)
12. [Running the Application](#12-running-the-application)
13. [API Endpoints](#13-api-endpoints)
14. [Using Swagger UI](#14-using-swagger-ui)
15. [Example API Request](#15-example-api-request)
16. [Response Details](#16-response-details)
17. [Input Validation and Error Handling](#17-input-validation-and-error-handling)
18. [Automated Testing](#18-automated-testing)
19. [Test Coverage](#19-test-coverage)
20. [Limitations](#20-limitations)
21. [Fairness and Responsible AI](#21-fairness-and-responsible-ai)
22. [Security and Privacy](#22-security-and-privacy)
23. [GitHub Repository and Pull Requests](#23-github-repository-and-pull-requests)
24. [Future Improvements](#24-future-improvements)
25. [Trainer Questions and Answers](#25-trainer-questions-and-answers)
26. [Conclusion](#26-conclusion)

---

## 1. Project Overview

The **AI Resume Analyzer** is a Python-based REST API that demonstrates how Large Language Models (LLMs) can assist with resume information extraction and job-description matching.

A user uploads a resume and provides a job description through the API. The application extracts resume text, sends relevant information for AI analysis, validates the structured result, and returns a JSON response.

The application is demonstrated through FastAPI's interactive Swagger UI.

## 2. Project Objectives

- Accept resume files in PDF and TXT formats.
- Extract candidate information from uploaded resumes.
- Identify candidate skills, experience, education, strengths, and gaps.
- Compare extracted candidate information with a job description.
- Generate a job-match score between 0 and 100.
- Identify matched and missing skills.
- Provide reasoning for the matching result.
- Report token usage and estimated API cost.
- Validate inputs and handle unsupported or invalid files.
- Test the application using automated tests.

## 3. Features

- PDF and TXT resume upload.
- Resume text extraction using PyMuPDF.
- AI-based structured information extraction using Google Gemini.
- Pydantic models for structured data validation.
- Job-description matching.
- Match score, matched skills, missing skills, and reasoning.
- File type and file size validation.
- Empty and invalid input handling.
- Retry handling for invalid LLM responses.
- Gemini API key loaded from environment variables.
- Configurable file-size and retry settings.
- Token usage and configurable estimated API cost.
- Candidate name excluded from the job-scoring prompt.
- FastAPI health-check endpoint.
- Interactive Swagger API documentation.
- Automated tests using Pytest.
- Test coverage measurement using pytest-cov.

---

## 4. Demo Video Overview

The project includes a main demonstration of approximately five minutes and a separate failure-case recording.

### Complete Demo Recording

[Watch the complete AI Resume Analyzer demo](videos/Video.mp4)

The main MP4 is stored using **Git Large File Storage (Git LFS)**. The file is approximately 125 MB.

| Section | Approx. duration | Demonstration |
|---|---:|---|
| Video 1 | 1:59 | Resume upload, AI analysis, structured response, match score, reasoning and token usage |
| Video 2 | 0:36 | Project folder structure and application modules |
| Video 3 | 0:35 | FastAPI health-check endpoint |
| Video 4 | 0:35 | Pydantic schemas and PDF/TXT extraction |
| Video 5 | 0:41 | Automated testing and code coverage |
| Video 6 | 0:36 | GitHub repository, README and merged PR |

### Failure-case demonstration

The API validates uploaded file types and rejects unsupported formats with **HTTP 415 Unsupported Media Type**.

The failure-case recording demonstrates this behavior using:

`examples/wrong_resume.docx`

[Watch the failure-case demonstration](videos/Failure_Case.mp4)

The demonstration shows the unsupported file upload and the API error response.

### Main demonstration details

The main recording demonstrates:

1. Opening FastAPI Swagger documentation.
2. Uploading a sample resume.
3. Providing a job description.
4. Executing the API request.
5. Viewing structured candidate information.
6. Reviewing extracted skills.
7. Reviewing the job-match score.
8. Viewing matched and missing skills.
9. Reviewing the reasoning.
10. Reviewing token usage and estimated API cost.

The API response depends on the submitted resume, job description, and Gemini model response.

---

## 5. Application Workflow

1. The user opens the API documentation.
2. The user uploads a PDF or TXT resume.
3. The user enters a job description.
4. FastAPI validates the uploaded file and input.
5. The text extractor extracts resume content.
6. The Gemini service performs AI-based extraction.
7. Pydantic validates the structured data.
8. The analyzer prepares the matching result.
9. The scoring prompt receives job-related resume information without the candidate name.
10. FastAPI returns a JSON response.

## 6. Project Architecture

```text
                  User
                    |
                    v
             Swagger UI / API
                    |
                    v
              FastAPI Routes
                    |
                    v
              Input Validation
                    |
                    v
              Text Extraction
                 /       \
                PDF       TXT
                 \         /
                  \       /
                     |
                     v
               Gemini Service
                     |
                     v
          Structured Information
                     |
                     v
            Pydantic Validation
                     |
                     v
          Job Description Matching
                     |
                     v
                Match Result
              /       |       \
     Matched Skills  Missing  Reasoning
                     Skills
                     |
                     v
              JSON API Response
```

### Main Components

| Component | Responsibility |
|---|---|
| FastAPI | Handles API requests and responses |
| API Routes | Exposes application endpoints |
| Text Extractor | Extracts text from PDF and TXT files |
| Gemini Service | Performs AI-based extraction and matching |
| Pydantic Models | Defines and validates structured data |
| Analyzer Service | Coordinates resume analysis and matching |
| Configuration | Loads application settings and environment variables |

## 7. Project Structure

```text
Week4-Day5-SecondHalf-Task2-README-and-Demo/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   └── config.py
│   ├── models/
│   │   └── schemas.py
│   ├── services/
│   │   ├── analyzer.py
│   │   └── llm_service.py
│   └── utils/
│       └── text_extractor.py
│
├── docs/
│   ├── DEMO_CHECKLIST.md
│   ├── DEMO_SCRIPT.md
│   ├── PR_CHECKLIST.md
│   └── TEST_RESULTS.md
│
├── examples/
│   ├── empty_resume.txt
│   ├── job_description.txt
│   ├── sample_resume.txt
│   └── wrong_resume.docx
│
├── scripts/
│   ├── demo_request.ps1
│   └── run_demo.ps1
│
├── tests/
│   ├── __init__.py
│   ├── test_analyzer.py
│   ├── test_api.py
│   ├── test_api_errors.py
│   ├── test_llm_service.py
│   └── test_text_extractor.py
│
├── videos/
│   ├── Video.mp4
│   └── Failure_Case.mp4
│
├── .env.example
├── .gitattributes
├── .gitignore
├── requirements.txt
└── README.md
```

The tree summarizes the main project folders and files. Some folders may contain additional files.

## 8. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | REST API development |
| Google Gemini | AI-based resume extraction and job matching |
| Pydantic | Data validation and structured schemas |
| PyMuPDF | PDF text extraction |
| Pytest | Automated testing |
| pytest-cov | Test coverage measurement |
| Uvicorn | ASGI server |
| Swagger UI | Interactive API documentation |

## 9. Requirements

- Python 3.11 or newer.
- Git.
- Google Gemini API key.
- Internet connection for Gemini API requests.

## 10. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/kalyanasundar66/Week4-Day5-SecondHalf-Task2-README-and-Demo.git
```

### Step 2: Open the project directory

```bash
cd Week4-Day5-SecondHalf-Task2-README-and-Demo
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure environment variables

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**macOS/Linux:**

```bash
cp .env.example .env
```

Open `.env` and add your own Gemini API key.

## 11. Environment Configuration

The `.env.example` file contains the application configuration:

```env
GEMINI_API_KEY=replace_with_your_own_key
GEMINI_MODEL=gemini-3.5-flash-lite
MAX_FILE_SIZE_MB=5
MAX_RETRIES=3
COST_PER_MILLION_INPUT_TOKENS=0
COST_PER_MILLION_OUTPUT_TOKENS=0
```

Replace the API key placeholder with your own key.

### Configuration settings

| Setting | Description | Default |
|---|---|---|
| `GEMINI_API_KEY` | Gemini API key | Required |
| `GEMINI_MODEL` | Gemini model name | gemini-3.5-flash-lite |
| `MAX_FILE_SIZE_MB` | Maximum accepted upload size in MB | 5 |
| `MAX_RETRIES` | Maximum LLM validation attempts | 3 |
| `COST_PER_MILLION_INPUT_TOKENS` | Input token pricing configuration | 0 |
| `COST_PER_MILLION_OUTPUT_TOKENS` | Output token pricing configuration | 0 |

The file-size and retry settings are loaded from environment variables with defaults. Invalid non-integer values will cause configuration loading to fail.

The cost values are configurable placeholders. Set them to applicable provider pricing before using estimated costs for financial reporting. If they remain zero, the displayed estimated cost may be zero. This does not mean that the API call is free.

### Security precautions

- Never commit `.env` to GitHub.
- Do not expose API keys in screenshots or demo recordings.
- Do not print API keys in application logs.
- Keep `.env.example` free of real credentials.

## 12. Running the Application

Start the FastAPI application:

```powershell
uvicorn app.main:app --reload
```

The local application runs at:

```text
http://127.0.0.1:8000
```

## 13. API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Application welcome endpoint |
| `/health` | GET | Health check |
| `/analyze` | POST | Analyze a resume against a job description |

## 14. Using Swagger UI

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

To analyze a resume:

1. Expand the `POST /analyze` endpoint.
2. Click **Try it out**.
3. Select a supported PDF or TXT resume file.
4. Enter the job description.
5. Click **Execute**.
6. Review the response body and status code.

## 15. Example API Request

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -F "file=@examples/sample_resume.txt" \
  -F "job_description=Python, SQL, REST APIs and Git required"
```

### Health check

```bash
curl http://127.0.0.1:8000/health
```

## 16. Response Details

The analysis response contains structured resume information and matching information:

- Candidate name.
- Skills.
- Years of experience.
- Education.
- Strengths and gaps.
- Match score.
- Matched skills.
- Missing skills.
- Matching reasoning.
- Token usage, when returned by the provider.
- Estimated API cost.
- Model information.

The following is an illustrative response structure, not a guarantee of the exact response fields returned by every execution:

```json
{
  "resume": {
    "candidate_name": "Alex Kumar",
    "skills": [
      "Python",
      "SQL",
      "Pandas",
      "Git",
      "REST APIs"
    ],
    "years_of_experience": 1,
    "education": [
      "Bachelor of Computer Applications"
    ],
    "strengths": [],
    "gaps": []
  },
  "match": {
    "score": 80,
    "matched_skills": [
      "Python",
      "SQL"
    ],
    "missing_skills": [
      "FastAPI"
    ],
    "reasoning": "Illustrative response based on job-related skills."
  },
  "token_usage": {
    "input_tokens": 0,
    "output_tokens": 0,
    "total_tokens": 0
  },
  "estimated_cost": 0.0,
  "model": "gemini-3.5-flash-lite"
}
```

`total_tokens` represents input plus output tokens. It should be returned by the API only when the implementation calculates and includes it.

Actual values depend on the uploaded resume, job description, model response, and provider usage metadata.

## 17. Input Validation and Error Handling

The API validates uploaded files and input data.

| Scenario | Expected response |
|---|---|
| Unsupported file type | 415 Unsupported Media Type |
| Empty resume file | 400 Bad Request |
| Empty job description | 400 Bad Request |
| File exceeds configured size | 413 Payload Too Large |
| Resume extraction failure | Clear client error |
| LLM service failure | Clear service error |

The application also uses validation and retry handling for invalid LLM output.

## 18. Automated Testing

The project includes automated tests for:

- Resume analyzer functionality.
- API endpoints.
- API input and error handling.
- LLM service behavior.
- PDF and TXT text extraction.

Run the test suite:

```powershell
python -m pytest -v
```

### Recorded test result

```text
16 passed
```

All 16 tests passed in the previously recorded local verification run. Run the test suite again after the latest code changes to confirm the current result.

## 19. Test Coverage

The project uses `pytest-cov` to measure test coverage.

Run the coverage report:

```powershell
python -m pytest --cov=app --cov-report=term-missing
```

### Previously recorded coverage result

```text
TOTAL    91%
```

The recorded demonstration showed an overall code coverage of **91%**.

Coverage by module in the recorded local report:

| Module | Coverage |
|---|---:|
| `app/api/routes.py` | 100% |
| `app/core/config.py` | 100% |
| `app/models/schemas.py` | 100% |
| `app/services/analyzer.py` | 100% |
| `app/services/llm_service.py` | 78% |
| `app/utils/text_extractor.py` | 88% |
| `app/main.py` | 88% |
| **Total** | **91%** |

Some branches remain uncovered. Code coverage measures executed code; it does not prove that the application is free of defects.

## 20. Limitations

1. LLM-generated extraction can omit, misinterpret, or incorrectly generate information.
2. Matching scores may be inconsistent and should not be treated as objective measurements.
3. Scanned PDFs require OCR, which is not supported by the current implementation.
4. Estimated cost depends on correctly configured provider pricing.
5. Token usage may be unavailable if the provider does not return usage metadata.
6. The application does not include a database or persistent candidate-management system.
7. Authentication and production monitoring are not implemented.
8. The application does not provide a complete human-review or appeal workflow.
9. A high match score does not guarantee job performance or suitability.

## 21. Fairness and Responsible AI

AI-based resume screening can introduce bias.

Potential sources include:

- Candidate names and personal information.
- Differences in resume formatting.
- Career gaps.
- Language and writing style.
- Unequal representation in training or evaluation data.

### Bias-reduction measures

- Exclude the candidate name from the job-scoring prompt.
- Evaluate candidates using job-related skills and evidence.
- Avoid using protected characteristics in decision-making.
- Test the application using varied resume formats and representative examples.
- Review extracted information against the original resume.
- Monitor outcomes for unfair differences between candidate groups where lawful.
- Keep a human decision-maker involved.
- Provide candidates with a way to request review or correction.

Excluding the candidate name is one bias-reduction measure, not a guarantee of fairness. Other information in a resume can still act as a proxy for personal characteristics.

Zero bias cannot be guaranteed. Never reject a candidate solely because of this application's match score.

## 22. Security and Privacy

Resumes may contain personal information.

- Use fictional or consented sample resumes for demonstrations.
- Keep API keys in environment variables.
- Do not commit secrets to GitHub.
- Avoid logging resume contents or sensitive information.
- Restrict API access before deployment.
- Establish appropriate data retention and deletion policies before processing real candidate information.

## 23. GitHub Repository and Pull Requests

**Repository:**

https://github.com/kalyanasundar66/Week4-Day5-SecondHalf-Task2-README-and-Demo

**Original merged Pull Request #1:**

https://github.com/kalyanasundar66/Week4-Day5-SecondHalf-Task2-README-and-Demo/pull/1

The original README documentation was submitted through Pull Request #1 and merged into the `main` branch.

Additional improvements are being prepared in a second pull request. The second pull request should be reviewed by a classmate or trainer before merging.

The demo recordings are stored in `videos/` using Git LFS for MP4 files.

## 24. Future Improvements

- Add OCR support for scanned PDF resumes.
- Add authentication and authorization.
- Add secure storage and candidate-management features.
- Improve structured extraction evaluation using a larger, reviewed golden dataset.
- Expand automated tests to cover remaining branches.
- Calibrate and evaluate matching scores against human-reviewed examples.
- Add monitoring and production deployment safeguards.
- Improve accessibility and candidate review workflows.

## 25. Trainer Questions and Answers

### Q1. Can it be wrong?

**Yes.** The application uses a Large Language Model, so it can misunderstand resume content, omit relevant skills, or generate inaccurate information.

The match score is an estimate based on the submitted resume and job description. It is not an objective measure of a candidate's ability.

A human reviewer must check the extracted information against the original resume before making any recruitment decision.

### Q2. How do you stop bias?

**We cannot guarantee that all bias is eliminated.** We reduce the risk by:

- Excluding the candidate name from the scoring prompt.
- Evaluating candidates using job-related skills and evidence.
- Avoiding protected characteristics in decision-making.
- Testing with varied resume formats and representative examples.
- Reviewing extracted information against the original resume.
- Monitoring outcomes for unfair differences where lawful.
- Keeping a human decision-maker involved.

The match score must never be the sole reason to reject a candidate.

## 26. Conclusion

The AI Resume Analyzer demonstrates an end-to-end API workflow for resume text extraction, structured information validation, and job-description matching.

The project combines Python, FastAPI, PyMuPDF, Pydantic, Google Gemini, and Pytest.

The project demonstration covers:

1. Resume upload and AI-based analysis through Swagger UI.
2. Structured candidate information and job matching.
3. Project structure and application modules.
4. API health-check functionality.
5. Pydantic schemas and PDF/TXT text extraction.
6. Automated testing and code coverage.
7. Unsupported file handling and error response.
8. GitHub repository documentation and pull requests.

This project provided practical experience in API development, LLM integration, data validation, error handling, automated testing, documentation, fairness considerations, and GitHub collaboration.

> **Final note:** This application is an educational prototype and decision-support tool. It is not a substitute for human judgment in recruitment.