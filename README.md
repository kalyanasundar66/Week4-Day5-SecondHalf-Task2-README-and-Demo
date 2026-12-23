
# AI Resume Analyzer

An AI-powered Resume Analyzer API built with **FastAPI, Python, Pydantic, and Google Gemini**. It extracts structured information from PDF and TXT resumes and compares candidate skills with a supplied job description.

The API returns structured resume information, a job-match score, matched and missing skills, reasoning, token usage, and an estimated API cost.

> **Important:** This is an educational decision-support prototype, not an automated hiring system. All results must be reviewed by a human.

---

## 1. Project Purpose

The purpose of this project is to demonstrate how Large Language Models (LLMs) can support resume analysis and job-description matching.

The application helps to:
- Extract candidate information from PDF and TXT resumes.
- Identify skills, experience, education, strengths, and gaps.
- Compare resume information against a job description.
- Generate a match score between 0 and 100.
- Identify matched and missing skills.
- Explain the matching result.
- Report token usage and estimated API cost.

## 2. Features

- PDF and TXT resume upload.
- Structured resume extraction using Gemini.
- Pydantic-based data validation.
- Job-description matching.
- Match score and reasoning.
- Matched and missing skills.
- File type and file size validation.
- Empty file and invalid input handling.
- Retry handling for invalid LLM responses.
- Gemini API key loaded through environment variables.
- Token usage and configurable estimated cost.
- FastAPI health endpoint.
- Interactive Swagger API documentation.

## 3. Architecture

The application follows a modular architecture.

```text
                User
                  |
                  v
           Resume Upload
                  |
                  v
             FastAPI API
                  |
                  v
          Input Validation
                  |
                  v
          Text Extraction
             /       \
            /         \
          PDF         TXT
            \         /
             \       /
                  |
                  v
          Gemini LLM Service
                  |
                  v
         Structured Extraction
                  |
                  v
          Pydantic Validation
                  |
                  v
        Job Description Matching
                  |
                  v
           Match Score
       Matched / Missing Skills
              Reasoning
                  |
                  v
            JSON Response
```

### Main components

| Component | Responsibility |
|---|---|
| FastAPI | Handles API requests and responses |
| Text Extractor | Extracts text from PDF and TXT files |
| Gemini Service | Performs AI extraction and matching |
| Pydantic | Validates structured output |
| Analyzer Service | Coordinates resume analysis |
| API Routes | Exposes application endpoints |

## 4. Project Structure

```text
README and Demo/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── models/
│   │   └── schemas.py
│   │
│   ├── services/
│   │   ├── analyzer.py
│   │   └── llm_service.py
│   │
│   └── utils/
│       └── text_extractor.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_api.py
│   ├── test_api_errors.py
│   ├── test_llm_service.py
│   └── test_text_extractor.py
│
├── examples/
│   ├── sample_resume.txt
│   └── job_description.txt
│
├── docs/
│   └── TEST_RESULTS.md
│
├── screenshots/
├── videos/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | API development |
| Google Gemini | Resume extraction and job matching |
| Pydantic | Data validation |
| PyMuPDF | PDF text extraction |
| Pytest | Automated testing |
| pytest-cov | Test coverage |
| Uvicorn | ASGI server |

## 6. Requirements

- Python 3.11 or newer.
- Git.
- A Google Gemini API key.
- Internet connection for Gemini API requests.

The test results in this project were verified using Python 3.14.10.

## 7. Installation and Setup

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

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure environment variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and add your own Gemini API key.

## 8. Environment Configuration

The `.env.example` file should contain the following configuration keys, matching the application's `app/core/config.py`:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite

MAX_RETRIES=3

COST_PER_MILLION_INPUT_TOKENS=0
COST_PER_MILLION_OUTPUT_TOKENS=0
```

Replace the API key placeholder with your own key.

The cost values are configurable placeholders. Set them to the applicable provider pricing before using the estimated cost for any financial reporting.

**Security precautions:**
- Never commit `.env` to GitHub.
- Do not expose API keys in screenshots or demo recordings.
- Do not print API keys in application logs.
- Keep `.env.example` free of real credentials.

## 9. Running the Application

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

The application runs locally at:

```text
http://127.0.0.1:8000
```

### Available endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Application welcome endpoint |
| `/health` | GET | Health check |
| `/analyze` | POST | Analyze a resume |

### Swagger documentation

Open:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to upload a resume and enter a job description.

## 10. Example API Request

Example using curl:

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -F "file=@examples/sample_resume.txt" \
  -F "job_description=Python, SQL, REST APIs and Git required"
```

### Example health check

```bash
curl http://127.0.0.1:8000/health
```

### Example response structure

The following is an illustrative response showing the expected structure. Actual values depend on the uploaded resume, job description, and Gemini response.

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
    "reasoning": "Illustrative response. Actual reasoning depends on the model's assessment."
  },
  "token_usage": {
    "input_tokens": 0,
    "output_tokens": 0
  },
  "estimated_cost": 0.0,
  "model": "gemini-3.5-flash-lite"
}
```

## 11. Error Handling

The API validates uploaded files and input data.

Examples of failure cases include:

| Scenario | Expected response |
|---|---|
| Unsupported file type | 415 Unsupported Media Type |
| Empty resume file | 400 Bad Request |
| Empty job description | 400 Bad Request |
| File exceeds configured size | 413 Payload Too Large |
| Resume extraction failure | Clear client error |
| LLM service failure | Clear service error |

The API also handles invalid model output through validation and retry logic.

## 12. Testing and Evaluation

The project includes automated tests for:

- Successful resume analysis.
- API health endpoint.
- Valid resume upload.
- Unsupported file type.
- Empty resume and job description.
- File size validation.
- Resume extraction errors.
- LLM service errors.
- Unexpected server errors.
- Invalid JSON followed by a successful retry.
- PDF and TXT extraction.
- Corrupt and scanned PDF handling.

### Latest verified test results

```text
16 tests passed
0 tests failed
Execution time: 2.93 seconds
```

### Test coverage

```text
Name                          Coverage
--------------------------------------
app/api/routes.py              100%
app/core/config.py             100%
app/models/schemas.py          100%
app/services/analyzer.py       100%
app/services/llm_service.py     78%
app/utils/text_extractor.py     88%
app/main.py                     88%
--------------------------------------
TOTAL                           91%
```

The overall measured test coverage is **91%**.

Some error-handling and less frequently executed branches remain uncovered. Test coverage does not guarantee that every possible real-world input will be handled correctly.

Run the tests:

```bash
python -m pytest -v
```

Run the coverage report:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

## 13. Limitations

1. LLM-generated extraction can omit, misinterpret, or incorrectly generate information.
2. Matching scores may be inconsistent and should not be treated as objective measurements.
3. Scanned PDFs require OCR, which is not supported by the current implementation.
4. Estimated cost depends on correctly configured provider pricing.
5. Token usage may be unavailable if the provider does not return usage metadata.
6. The application does not include a database or persistent candidate-management system.
7. Authentication and production monitoring are not implemented.
8. The application does not provide a complete human-review or appeal workflow.
9. A high match score does not guarantee job performance or suitability.

## 14. Fairness and Responsible AI

AI-based resume screening can introduce bias.

Potential sources of bias include:
- Candidate names and personal information.
- Differences in resume formatting.
- Career gaps.
- Language and writing style.
- Disability-related information.
- Unequal representation in training data or evaluation examples.

### How to reduce bias

- Evaluate candidates using job-related skills and evidence.
- Avoid using protected characteristics in decision-making.
- Test the application using varied resume formats and representative examples.
- Review extracted information against the original resume.
- Monitor outcomes for unfair differences between candidate groups where lawful.
- Keep a human decision-maker involved.
- Provide candidates with a way to request review or correction.

**Zero bias cannot be guaranteed. Never reject a candidate solely because of this application's match score.**

## 15. Security and Privacy

Resumes may contain personal information.

For responsible use:
- Use fictional or consented sample resumes for demonstrations.
- Keep API keys in environment variables.
- Do not commit secrets to GitHub.
- Avoid logging resume contents or sensitive information.
- Restrict API access before deployment.
- Establish appropriate data retention and deletion policies before processing real candidate information.

## 16. Five-Minute Demo Plan

### 0:00–0:30 — Introduction

Explain the project purpose:

"This project is an AI Resume Analyzer API. It extracts structured candidate information from PDF and TXT resumes and compares the extracted skills with a job description."

### 0:30–1:00 — Architecture

Briefly explain:
- FastAPI receives the resume.
- PyMuPDF extracts PDF text.
- Gemini performs extraction and matching.
- Pydantic validates structured output.
- FastAPI returns the JSON response.

### 1:00–2:30 — Successful Resume Analysis

1. Start the application.
2. Open `http://127.0.0.1:8000/docs`.
3. Expand the `/analyze` POST endpoint.
4. Click **Try it out**.
5. Upload `examples/sample_resume.txt`.
6. Enter the job description from `examples/job_description.txt`.
7. Click **Execute**.

Show the returned:
- Candidate name.
- Skills.
- Years of experience.
- Education.
- Match score.
- Matched skills.
- Missing skills.
- Reasoning.
- Token usage and estimated cost.

### 2:30–3:30 — Explain the Result

Explain how the extracted skills are compared with the job description.

Emphasize that the match score is model-generated and is not a guaranteed measure of candidate suitability.

### 3:30–4:15 — Demonstrate a Failure Case

Upload an unsupported `.docx` file.

Show the API's 415 response and explain that unsupported file types are rejected.

Alternatively, submit an empty resume file and show the validation error.

### 4:15–5:00 — Limitations and Responsible AI

Explain:
- LLM output can be wrong.
- Scores are not objective hiring decisions.
- Bias cannot be eliminated completely.
- Human review is required.

Finish by answering the two questions below.

## 17. Questions and Answers

### Q1. Can it be wrong?

**Answer:**

Yes. An LLM can miss skills, misinterpret resume content, or generate incorrect information. The matching score and reasoning can also be inaccurate or inconsistent.

To reduce the risk, the extracted information must be checked against the original resume, and a human must review the result before any hiring decision.

### Q2. How do you stop bias?

**Answer:**

We cannot guarantee zero bias. We can reduce the risk by focusing on job-related skills, avoiding protected characteristics, testing with varied resumes, monitoring unfair outcomes, and keeping a human decision-maker involved.

The AI score should never be the only reason to reject a candidate.

## 18. Pull Request and Submission

After reviewing and testing the project:

1. Commit the completed README and project files.
2. Push the branch to GitHub.
3. Open a Pull Request.
4. Review the changes.
5. Merge the Pull Request after review.
6. Share the repository link and merged Pull Request link with the trainer.
7. Present the five-minute demonstration.

### Submission links
- **GitHub repository:**

https://github.com/kalyanasundar66/Week4-Day5-SecondHalf-Task2-README-and-Demo

- **Merged Pull Request:** Add the actual merged PR URL after completing the GitHub review and merge.

## 19. Bonus Challenge — Demo Video

Record a short screen demonstration showing:

1. Starting the API.
2. Opening Swagger documentation.
3. Uploading a sample resume.
4. Displaying structured extraction results.
5. Explaining the match score and reasoning.
6. Demonstrating one failure case.
7. Explaining limitations and fairness.

Save the recording in the `videos/` folder if you choose to include it in the repository.

Do not show API keys or real candidate personal information in the recording.

---

**Project status:** Application tests and coverage have been verified locally. GitHub Pull Request creation, merge, and trainer presentation must be completed separately.


## 20. Local Verification Status

The following checks were completed locally:

| Check | Result |
|---|---|
| Automated tests | 16 passed |
| Test coverage | 91% |
| API health endpoint | Verified |
| Resume upload and analysis | Verified |
| Invalid file type handling | Verified |
| Empty resume handling | Verified |
| LLM invalid JSON retry | Verified |
| PyMuPDF import warning | Resolved |

**Verification environment:** Windows PowerShell, Python 3.14.10, pytest 9.2.0.

These results represent local testing. They do not guarantee production readiness or eliminate the need for human review of AI-generated results.